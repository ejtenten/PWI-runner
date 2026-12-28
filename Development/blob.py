import random
from functools import cache
from pathlib import Path

import pygame

from Funkcje.controls import SKALA_SPRITE


SPRITES = Path(__file__).resolve().parent / "Sprites" / "Blob"


@cache
def _animation(name: str, direction: int) -> list[tuple[pygame.Surface, float]]:
    frames = []
    for image, ms in pygame.image.load_animation(SPRITES / name):
        if direction == -1:
            image = pygame.transform.flip(image, True, False)
        frames.append((pygame.transform.scale_by(image, SKALA_SPRITE), ms / 1000))
    return frames


class Blob:
    SPEED = 60
    WIDTH = 52
    HEIGHT = 20

    def __init__(self, x: int, y: int) -> None:
        """Punkt (x, y) wyznacza środek podstawy bloba na podłożu."""
        self.direction = random.choice((-1, 1))
        self.rect = pygame.Rect(0, 0, self.WIDTH, self.HEIGHT)
        self.rect.midbottom = (x, y)
        self._distance = 0.0
        self._frame = 0
        self._elapsed = 0.0
        self.dying = False
        self.finished = False

    def _patrol(self, dt: float, solids: list[pygame.Rect]) -> None:
        self._distance += self.SPEED * dt
        while self._distance >= 1:
            self._distance -= 1
            # Sprawdź każdy piksel przed sobą, żeby nie przeskoczyć małej szczeliny.
            x = self.rect.right if self.direction == 1 else self.rect.left - 1
            front = pygame.Rect(x, self.rect.top, 1, self.rect.height)
            wall = front.collidelist(solids) != -1
            floor = any(s.collidepoint(x, self.rect.bottom) for s in solids)
            if wall or not floor:
                self.direction *= -1
            else:
                self.rect.x += self.direction

    def stomp(self) -> None:
        self.dying = True
        self._frame = 0
        self._elapsed = 0.0

    def _frames(self) -> list[tuple[pygame.Surface, float]]:
        name = "Blob_death.gif" if self.dying else "Blob_walk.gif"
        return _animation(name, self.direction)

    def update(self, dt: float, solids: list[pygame.Rect]) -> None:
        if not self.dying:
            self._patrol(dt, solids)
        self._animate(dt)

    def _animate(self, dt: float) -> None:
        frames = self._frames()
        self._elapsed += dt
        while self._elapsed >= frames[self._frame][1]:
            self._elapsed -= frames[self._frame][1]
            self._frame = (self._frame + 1) % len(frames)
            if self.dying and self._frame == 0:
                self.finished = True
                return

    def draw(self, ekran: pygame.Surface) -> None:
        image, _ = self._frames()[self._frame]
        ekran.blit(image, image.get_rect(midbottom=self.rect.midbottom))
