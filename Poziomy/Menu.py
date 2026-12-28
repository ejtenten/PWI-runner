import os
import sys

from Funkcje.controls import ROZMIAR_OKNA, SterowanieOkna

from pathlib import Path

import pygame

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from Funkcje.controls import SterowanieOkna

"""Potrzebne by kursor dobrze trafiał"""
def przelicz_pozycje_myszy(pozycja: tuple[int, int]) -> tuple[int, int]:
    okno_w, okno_h = pygame.display.get_window_size()
    skala_x = ROZMIAR_OKNA[0] / okno_w
    skala_y = ROZMIAR_OKNA[1] / okno_h
    return int(pozycja[0] * skala_x), int(pozycja[1] * skala_y)

class Przycisk:
    def __init__(self, x, y, szerokosc, wysokosc, tekst) -> None:
        self.rect = pygame.Rect(x, y, szerokosc, wysokosc)
        self.tekst = tekst 

    def rysuj(self, ekran: pygame.Surface, font: pygame.font.Font, aktywny: bool = False) -> None:
        if aktywny:
            kolor_tla = "#ff0000"
            kolor_ramki = "#f2f4f8"
        else:
           kolor_tla = "#1949B3"
           kolor_ramki = "#616161" 

        pygame.draw.rect(ekran, kolor_tla, self.rect, border_radius=8)
        pygame.draw.rect(ekran, kolor_ramki, self.rect, width=2, border_radius=8);

        napis = font.render(self.tekst, True, "#f2f4f8")
        napis_rect = napis.get_rect(center=self.rect.center)
        ekran.blit(napis, napis_rect)

    def czy_klikniety(self, pozycja_myszy: tuple[int, int]) -> bool:
        return self.rect.collidepoint(przelicz_pozycje_myszy(pozycja_myszy))


class Menu():
    def __init__(self) -> None:
        #szerokosc, wysokosc = ROZMIAR_OKNA
        self.nastepna_scena = None
        
        self.font_tytul = pygame.font.Font(None, 48)
        self.font = pygame.font.Font(None, 32)
        self.tytul = self.font_tytul.render("Menu", True, "#f2f4f8")

        x_srodek = (ROZMIAR_OKNA[0] - 240) // 2
        y_srodek = (ROZMIAR_OKNA[1]) // 2 - 50
        self.przycisk_graj = Przycisk(x_srodek, y_srodek, 240, 46, "Graj")
        self.przycisk_sklep = Przycisk(x_srodek, y_srodek + 60, 240, 46, "Sklep")
        self.przycisk_ustawienia = Przycisk(x_srodek, y_srodek + 120, 240, 46, "Ustawienia")
        self.przycisk_wyjdz = Przycisk(x_srodek, y_srodek + 180, 240, 46, "Wyjdz")
        self.przyciski = [
            self.przycisk_graj,
            self.przycisk_sklep,
            self.przycisk_ustawienia,
            self.przycisk_wyjdz,
        ]

    def obsluz_zdarzenie(self, zdarzenie: pygame.event.Event) -> None:
        if zdarzenie.type == pygame.MOUSEBUTTONDOWN and zdarzenie.button == 1:
            if self.przycisk_graj.czy_klikniety(zdarzenie.pos):
                #from Development.testRoom import TestRoom 
                #self.nastepna_scena = TestRoom()
                from Poziomy.WyborPoziomu import WyborPoziomu
                self.nastepna_scena = WyborPoziomu()
            elif self.przycisk_sklep.czy_klikniety(zdarzenie.pos):
                from Poziomy.sklep import sklep
                self.nastepna_scena = sklep()
            elif self.przycisk_ustawienia.czy_klikniety(zdarzenie.pos):
                print("Kliknięto Ustawienia!")
            elif self.przycisk_wyjdz.czy_klikniety(zdarzenie.pos):
                pygame.event.post(pygame.event.Event(pygame.QUIT))
            

    def update(self, dt: float) -> None:
        pass

    def draw(self, ekran: pygame.Surface) -> None:
        ekran.fill("#192235")
        ekran.blit(self.tytul, self.tytul.get_rect(center=(ROZMIAR_OKNA[0] // 2, 85)))

        pozycja_myszy =  przelicz_pozycje_myszy(pygame.mouse.get_pos())
        for przycisk in self.przyciski:
            przycisk.rysuj(ekran, self.font, przycisk.rect.collidepoint(pozycja_myszy))

"""
class Pauza:
    def __init__(self, poziom) -> None:
        self.poziom = poziom
        self.nastepna_scena = None
        self.font = pygame.font.Font(None, 36)
        self.tekst = self.font.render("Pauza (Esc - wznów)", True, "#f2f4f8")

    def obsluz_zdarzenie(self, zdarzenie: pygame.event.Event) -> None:
        if zdarzenie.type == pygame.KEYDOWN and zdarzenie.key in (pygame.K_ESCAPE, pygame.K_RETURN):
            self.nastepna_scena = self.poziom

    def update(self, dt: float) -> None:
        pass

    def draw(self, ekran: pygame.Surface) -> None:
        self.poziom.draw(ekran)
        ekran.blit(self.tekst, self.tekst.get_rect(center=(ROZMIAR_OKNA[0] // 2, ROZMIAR_OKNA[1] // 2)))
"""

def main() -> None:
    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        okno = SterowanieOkna(ROZMIAR_OKNA)
        pygame.display.set_caption("PWI Runner - Menu")
        zegar = pygame.time.Clock()
        menu = Menu()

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
                menu.obsluz_zdarzenie(zdarzenie)

            menu.update(dt)
            menu.draw(okno.widok)
            okno.wyswietl()
    finally:
        pygame.quit()

if __name__ == "__main__":
    main()