from collections.abc import Mapping, Sequence
from functools import cache
from pathlib import Path

import pygame

from Funkcje.controls import SKALA_SPRITE


SPRITES = Path(__file__).resolve().parents[1] / "Assets" / "Sprites" / "Player"
Frame = tuple[pygame.Surface, float]


@cache
def _load_animations() -> dict[str, tuple[Frame, ...]]:
    animations = {
        "idle": pygame.image.load_animation(SPRITES / "V2_idle.gif"),
        "run": pygame.image.load_animation(SPRITES / "V2_walk.gif"),
        "jump": [(pygame.image.load(SPRITES / "V2_jump1.png"), 1000)],
        "fall": [(pygame.image.load(SPRITES / "V2_jump2.png"), 1000)],
    }
    return {
        state: tuple(
            (pygame.transform.scale_by(frame, SKALA_SPRITE), duration / 1000)
            for frame, duration in frames
        )
        for state, frames in animations.items()
    }


class Player:
    SPEED = 280
    JUMP_SPEED = 570
    GRAVITY = 1500
    JUMP_KEYS = (pygame.K_UP, pygame.K_w, pygame.K_SPACE)
    JUMP_BUFFER_TIME = 0.12
    COYOTE_TIME = 0.08

    def __init__(
        self,
        spawn: tuple[int, int],
        animations: Mapping[str, Sequence[Frame]] | None = None,
        size: tuple[int, int] = (40, 62),
    ) -> None:
        """Punkt spawn wyznacza pozycję stóp. Klatki mają postać (obraz w prawo, sekundy)."""
        self.rect = pygame.Rect((0, 0), size)
        self.rect.midbottom = spawn
        self._position = pygame.Vector2(self.rect.topleft)
        self._vertical_speed = 0.0
        self._jump_held = False
        self._jump_buffer = 0.0
        self._coyote_time = 0.0
        self.on_ground = False
        self._facing_right = True

        self._frames = _load_animations() | {
            state: tuple(frames) for state, frames in (animations or {}).items() if frames
        }
        self._left_frames = {
            state: tuple(
                (pygame.transform.flip(frame, True, False), duration)
                for frame, duration in frames
            )
            for state, frames in self._frames.items()
        }
        self._animation_durations = {
            state: sum(duration for _, duration in frames)
            for state, frames in self._frames.items()
        }
        self._state = "idle"
        self._animation_time = 0.0

    def update(
        self,
        dt: float,
        keys: Sequence[bool],
        solids: Sequence[pygame.Rect] = (),
        *,
        jump_pressed: bool = False,
    ) -> None:
        """Podaj dt w sekundach i jump_pressed=True przy KEYDOWN klawisza skoku."""
        self._jump_buffer = max(0.0, self._jump_buffer - dt)
        self._coyote_time = max(0.0, self._coyote_time - dt)
        direction = self._read_controls(keys, jump_pressed)
        if self._wants_jump() and self._can_jump(solids):
            self._start_jump()

        previous_x = self._position.x
        self._move_horizontal(direction * self.SPEED * dt, solids)
        self._vertical_speed += self.GRAVITY * dt
        self._move_vertical(self._vertical_speed * dt, solids)
        if self.on_ground:
            self._coyote_time = self.COYOTE_TIME
            if self._wants_jump():
                self._start_jump()

        self.rect.topleft = round(self._position.x), round(self._position.y)
        self._update_animation(dt, moving=self._position.x != previous_x)

    def draw(self, surface: pygame.Surface) -> None:
        frame = self._current_frame()
        surface.blit(frame, frame.get_rect(midbottom=self.rect.midbottom))

    def bounce(self, top: int) -> None:
        """Odbij gracza od głowy przeciwnika."""
        self.rect.bottom = top
        self._position.y = self.rect.y
        self._start_jump()
        self._vertical_speed *= 0.65
        self._update_animation(0, moving=False)

    def _read_controls(self, keys: Sequence[bool], jump_pressed: bool) -> int:
        left = keys[pygame.K_LEFT] or keys[pygame.K_a]
        right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
        direction = int(right) - int(left)
        if direction:
            self._facing_right = direction > 0

        jump_held = any(keys[key] for key in self.JUMP_KEYS)
        if jump_pressed or (jump_held and not self._jump_held):
            self._jump_buffer = self.JUMP_BUFFER_TIME
        self._jump_held = jump_held
        return direction

    def _wants_jump(self) -> bool:
        return self._jump_held or self._jump_buffer > 0

    def _can_jump(self, solids: Sequence[pygame.Rect]) -> bool:
        # Przez chwilę po zejściu z krawędzi nadal można skoczyć.
        if self._coyote_time > 0:
            return True
        return self._vertical_speed >= 0 and self._has_support(solids)

    def _start_jump(self) -> None:
        self._vertical_speed = -self.JUMP_SPEED
        self._jump_buffer = 0.0
        self._coyote_time = 0.0
        self.on_ground = False

    def _update_animation(self, dt: float, moving: bool) -> None:
        if self.on_ground:
            state = "run" if moving else "idle"
        else:
            state = "jump" if self._vertical_speed < 0 else "fall"

        if state != self._state:
            self._state = state
            self._animation_time = 0.0
        else:
            self._animation_time += dt

    def _current_frame(self) -> pygame.Surface:
        animations = self._frames if self._facing_right else self._left_frames
        frames = animations[self._state]
        elapsed = self._animation_time
        duration_total = self._animation_durations[self._state]
        if self._state in ("idle", "run") and duration_total > 0:
            elapsed %= duration_total

        for frame, duration in frames:
            if elapsed < duration:
                return frame
            elapsed -= duration
        return frames[-1][0]

    def _has_support(self, solids: Sequence[pygame.Rect]) -> bool:
        x, y = self._position
        return any(
            y + self.rect.height == solid.top
            and x < solid.right
            and x + self.rect.width > solid.left
            for solid in solids
        )

    def _move_horizontal(self, distance: float, solids: Sequence[pygame.Rect]) -> None:
        x, y = self._position
        target_x = x + distance
        width, height = self.rect.size

        for solid in solids:
            if y >= solid.bottom or y + height <= solid.top:
                continue
            if distance > 0 and x + width <= solid.left <= target_x + width:
                target_x = solid.left - width
            elif distance < 0 and target_x <= solid.right <= x:
                target_x = solid.right

        self._position.x = target_x

    def _move_vertical(self, distance: float, solids: Sequence[pygame.Rect]) -> None:
        x, y = self._position
        target_y = y + distance
        width, height = self.rect.size
        self.on_ground = False

        for solid in solids:
            if x >= solid.right or x + width <= solid.left:
                continue
            if distance > 0 and y + height <= solid.top <= target_y + height:
                target_y = solid.top - height
                self._vertical_speed = 0.0
                self.on_ground = True
            elif distance < 0 and target_y <= solid.bottom <= y:
                target_y = solid.bottom
                self._vertical_speed = 0.0

        self._position.y = target_y
