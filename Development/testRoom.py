import sys
import os
from pathlib import Path

import pygame

# Pozwala uruchomić pokój bezpośrednio z pliku, także z IDE.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from Development.blob import Blob
from Funkcje.controls import ROZMIAR_OKNA, SterowanieOkna
from Funkcje.poziom import Poziom
from Funkcje.Wall import Wall


WYSOKOSC_PODLOGI = 64
SZEROKOSC_SCIAN = 24


class TestRoom(Poziom):
    def __init__(self) -> None:
        szerokosc, wysokosc = ROZMIAR_OKNA
        gora_podlogi = wysokosc - WYSOKOSC_PODLOGI
        super().__init__(spawn=(100, gora_podlogi))
        self.bloczki = [
            Wall(0, gora_podlogi, szerokosc, WYSOKOSC_PODLOGI),
            Wall(0, 0, SZEROKOSC_SCIAN, gora_podlogi),
            Wall(szerokosc - SZEROKOSC_SCIAN, 0, SZEROKOSC_SCIAN, gora_podlogi),
            Wall(szerokosc // 2, gora_podlogi - 64, 40, 64),
        ]
        prawa_sciana = szerokosc - SZEROKOSC_SCIAN
        self.wrogowie = [Blob(prawa_sciana - 20 - Blob.WIDTH // 2, gora_podlogi)]

        font = pygame.font.Font(None, 30)
        self.tytul = font.render("Pokój testowy", True, "#f2f4f8")
        self.ruch = font.render("Ruch: A/D lub strzałki    Skok: W, góra lub Spacja", True, "#b8c5dc")
        self.skroty = font.render("F4 / F11: pełny ekran    Esc: wyjście", True, "#b8c5dc")

    def obsluz_zdarzenie(self, zdarzenie: pygame.event.Event) -> None:
        if zdarzenie.type == pygame.KEYDOWN and zdarzenie.key == pygame.K_ESCAPE:
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            return
        super().obsluz_zdarzenie(zdarzenie)

    def draw(self, ekran: pygame.Surface) -> None:
        super().draw(ekran)
        ekran.blit(self.tytul, (32, 24))
        ekran.blit(self.ruch, (32, 55))
        ekran.blit(self.skroty, (32, 80))


def uruchom_test() -> None:
    """Uruchom sam pokój w IDE, także gdy menu jest jeszcze puste."""
    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        okno = SterowanieOkna(ROZMIAR_OKNA)
        pygame.display.set_caption("PWI Runner - TestRoom")
        zegar = pygame.time.Clock()
        pokoj = TestRoom()
        while True:
            dt = min(zegar.tick(okno.odswiezanie) / 1000, 0.05)
            for zdarzenie in pygame.event.get():
                if not okno.obsluz_zdarzenie(zdarzenie):
                    return
                pokoj.obsluz_zdarzenie(zdarzenie)
            pokoj.update(dt)
            pokoj.draw(okno.widok)
            okno.wyswietl()
    finally:
        pygame.quit()


if __name__ == "__main__":
    uruchom_test()
