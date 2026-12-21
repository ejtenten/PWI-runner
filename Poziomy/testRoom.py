import os
import sys
from pathlib import Path

import pygame

# Pozwala uruchomić pokój bezpośrednio z pliku, także z IDE.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from Funkcje.controls import SterowanieOkna
from Funkcje.player import Player
from Funkcje.Wall import Wall


ROZMIAR_OKNA = (800, 450)
WYSOKOSC_PODLOGI = 64
SZEROKOSC_SCIAN = 24


def main() -> None:
    # SDL używa fizycznych pikseli monitora przy skalowaniu DPI w Windowsie.
    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        okno = SterowanieOkna(ROZMIAR_OKNA)
        pygame.display.set_caption("PWI Runner - Pokój testowy")
        zegar = pygame.time.Clock()

        szerokosc, wysokosc = ROZMIAR_OKNA
        gora_podlogi = wysokosc - WYSOKOSC_PODLOGI
        gracz = Player((100, gora_podlogi))
        bloczki = [
            Wall(0, gora_podlogi, szerokosc, WYSOKOSC_PODLOGI),
            Wall(0, 0, SZEROKOSC_SCIAN, gora_podlogi),
            Wall(szerokosc - SZEROKOSC_SCIAN, 0, SZEROKOSC_SCIAN, gora_podlogi),
            Wall(szerokosc // 2, gora_podlogi - 64, 40, 64),
        ]
        przeszkody = [bloczek.rect for bloczek in bloczki]

        font = pygame.font.Font(None, 30)
        tytul = font.render("Pokój testowy", True, "#f2f4f8")
        instrukcja = font.render("Ruch: A/D lub ←/→    Skok: W, ↑ lub Spacja", True, "#b8c5dc")
        skroty_okna = font.render("F4 / F11: pełny ekran    Esc: wyjście", True, "#b8c5dc")

        while True:
            dt = min(zegar.tick(okno.odswiezanie) / 1000, 0.05)
            skok_wcisniety = False
            for zdarzenie in pygame.event.get():
                if not okno.obsluz_zdarzenie(zdarzenie):
                    return
                if zdarzenie.type == pygame.KEYDOWN and zdarzenie.key in Player.JUMP_KEYS:
                    skok_wcisniety = True

            gracz.update(dt, pygame.key.get_pressed(), przeszkody, jump_pressed=skok_wcisniety)

            ekran = okno.widok
            ekran.fill("#192235")
            for bloczek in bloczki:
                bloczek.draw(ekran)
            ekran.blit(tytul, (24, 24))
            ekran.blit(instrukcja, (24, 55))
            ekran.blit(skroty_okna, (24, 80))
            gracz.draw(ekran)
            okno.wyswietl()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
