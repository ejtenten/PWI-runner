import os

import pygame

from Funkcje.controls import ROZMIAR_OKNA, SterowanieOkna
from Menu import Menu


MAX_DT = 0.05  # Ogranicza krok fizyki po przycięciu gry.


def main(scena_startowa=Menu) -> None:
    # SDL używa fizycznych pikseli monitora przy skalowaniu DPI w Windowsie.
    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        okno = SterowanieOkna(ROZMIAR_OKNA)
        pygame.display.set_caption("PWI Runner")
        zegar = pygame.time.Clock()
        scena = scena_startowa()

        while True:
            dt = min(zegar.tick(okno.odswiezanie) / 1000, MAX_DT)
            for zdarzenie in pygame.event.get():
                if not okno.obsluz_zdarzenie(zdarzenie):
                    return
                if scena.nastepna_scena is None:
                    scena.obsluz_zdarzenie(zdarzenie)

            if scena.nastepna_scena is None:
                scena.update(dt)

            kolejna = scena.nastepna_scena
            if kolejna is not None:
                # Po wznowieniu poziom nie może ponownie otworzyć tej samej pauzy.
                scena.nastepna_scena = None
                scena = kolejna

            scena.draw(okno.widok)
            okno.wyswietl()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
