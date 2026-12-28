import os
import sys

from Funkcje.controls import ROZMIAR_OKNA, SterowanieOkna
from Poziomy.Menu import Przycisk 
from pathlib import Path
from Poziomy.Menu import przelicz_pozycje_myszy
import pygame

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from Funkcje.controls import SterowanieOkna

class WyborPoziomu:
    def __init__(self) -> None:
        self.nastepna_scena = None

        self.font_tytul = pygame.font.SysFont(None, 48)
        self.font = pygame.font.SysFont(None, 32) 
        
        self.tytul = self.font_tytul.render("Wybór poziomu", True, "#f2f4f8")

        #x_srodek = (ROZMIAR_OKNA[0] - ) // 2
        y_srodek = (ROZMIAR_OKNA[1]) // 2 - 50
        self.poziom_1 = Przycisk(56, y_srodek , 160, 46, "Poziom 1")
        self.poziom_2 = Przycisk(56 * 2 + 160, y_srodek, 160, 46, "Poziom 2")
        self.poziom_3 = Przycisk(56 * 3 + 160 * 2, y_srodek, 160, 46, "Poziom 3")
        self.poziom_testowy = Przycisk(56 * 2 + 160, y_srodek + 60, 160, 45, "TESTROOM")
        self.przycisk_wroc = Przycisk(ROZMIAR_OKNA[0] - 160 - 20, ROZMIAR_OKNA[1] - 40 - 20, 160, 46, "Wróć")
        self.przyciski = [
            self.poziom_1,
            self.poziom_2,
            self.poziom_3,
            self.poziom_testowy,
            self.przycisk_wroc
        ]


    def obsluz_zdarzenie(self, zdarzenie: pygame.event.Event) -> None:
            if zdarzenie.type == pygame.MOUSEBUTTONDOWN and zdarzenie.button == 1:
                if self.poziom_testowy.czy_klikniety(zdarzenie.pos):
                    from Development.testRoom import TestRoom 
                    self.nastepna_scena = TestRoom()
                elif self.poziom_1.czy_klikniety(zdarzenie.pos):
                    from Poziomy.poziom1 import poziom1
                    self.nastepna_scena = poziom1() 
                elif self.poziom_2.czy_klikniety(zdarzenie.pos):
                    from Poziomy.poziom2 import poziom2 
                    self.nastepna_scena = poziom2()
                elif self.poziom_3.czy_klikniety(zdarzenie.pos):
                    from Poziomy.poziom3 import poziom3
                    self.nastepna_scena = poziom3()
                elif self.przycisk_wroc.czy_klikniety(zdarzenie.pos):
                    from Poziomy.Menu import Menu
                    self.nastepna_scena = Menu()

    def update(self, dt: float) -> None:
            pass

    def draw(self, ekran: pygame.Surface) -> None:
        ekran.fill("#192235")
        ekran.blit(self.tytul, self.tytul.get_rect(center=(ROZMIAR_OKNA[0] // 2, 85)))
    
        pozycja_myszy =  przelicz_pozycje_myszy(pygame.mouse.get_pos())
        for przycisk in self.przyciski:
            przycisk.rysuj(ekran, self.font, przycisk.rect.collidepoint(pozycja_myszy))
    
def main() -> None:
    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        okno = SterowanieOkna(ROZMIAR_OKNA)
        pygame.display.set_caption("PWI Runner - Wybór poziomu")
        zegar = pygame.time.Clock()
        wyborpoziomu = WyborPoziomu()

        while True:
            """zegar.tick(okno.odswiezanie)
            pozycja_myszy= pygame.mouse.get_pos()

            for zdarzenie in pygame.event.get():
                if not okno.obsluz_zdarzenie(zdarzenie):
                    return 

                if zdarzenie.type == pygame.MOUSEBUTTONDOWN and zdarzenie.button == 1:
                    if przycisk_graj.czy_klikniety(zdarzenie.pos):
                        print("Kliknięto Graj!")
"""

            dt = min(zegar.tick(okno.odswiezanie) / 1000, 0.05)
            for zdarzenie in pygame.event.get():
                if not okno.obsluz_zdarzenie(zdarzenie):
                    return
                wyborpoziomu.obsluz_zdarzenie(zdarzenie)

            wyborpoziomu.update(dt)
            wyborpoziomu.draw(okno.widok)
            okno.wyswietl()
    finally:
        pygame.quit()

if __name__ == "__main__":
    main()