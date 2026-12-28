import pygame

from Funkcje.player import Player
from Funkcje.Wall import Wall


class Poziom:
    """Wspólna obsługa gracza, kolizji i rysowania mapy."""

    def __init__(self, spawn: tuple[int, int]) -> None:
        self.gracz = Player(spawn)
        self.bloczki: list[Wall] = []
        self.wrogowie = []
        self.nastepna_scena = None
        self._skok_wcisniety = False

    def obsluz_zdarzenie(self, zdarzenie: pygame.event.Event) -> None:
        if zdarzenie.type != pygame.KEYDOWN:
            return
        if zdarzenie.key == pygame.K_ESCAPE:
            from Poziomy.Menu import Pauza

            self._skok_wcisniety = False
            self.nastepna_scena = Pauza(self)
        elif zdarzenie.key in Player.JUMP_KEYS:
            self._skok_wcisniety = True

    def update(self, dt: float) -> None:
        przeszkody = [bloczek.rect for bloczek in self.bloczki]
        poprzedni_dol = self.gracz.rect.bottom
        self.gracz.update(
            dt, pygame.key.get_pressed(), przeszkody, jump_pressed=self._skok_wcisniety
        )
        self._skok_wcisniety = False
        self._aktualizuj_wrogow(dt, przeszkody, poprzedni_dol)

    def _aktualizuj_wrogow(
        self, dt: float, przeszkody: list[pygame.Rect], poprzedni_dol: int
    ) -> None:
        gracz = self.gracz.rect
        for wrog in self.wrogowie:
            wrog.update(dt, przeszkody)
            if wrog.dying:
                continue
            od_gory = poprzedni_dol <= wrog.rect.top < gracz.bottom
            if od_gory and gracz.colliderect(wrog.rect):
                wrog.stomp()
                self.gracz.bounce(wrog.rect.top)

        self.wrogowie = [wrog for wrog in self.wrogowie if not wrog.finished]

    def draw(self, ekran: pygame.Surface) -> None:
        ekran.fill("#192235")
        for bloczek in self.bloczki:
            bloczek.draw(ekran)
        for wrog in self.wrogowie:
            wrog.draw(ekran)
        self.gracz.draw(ekran)
