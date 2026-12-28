import os
import sys

from Funkcje.controls import ROZMIAR_OKNA, SterowanieOkna

from pathlib import Path

import pygame

import random
from Funkcje.player import _load_animations  # dopasuj ścieżkę, jeśli plik jest w innym folderze


if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from Funkcje.controls import SterowanieOkna

"""Potrzebne by kursor dobrze trafiał + niezależnie od rozdzielczości"""
def przelicz_pozycje_myszy(pozycja: tuple[int, int]) -> tuple[int, int]:
    ekran = pygame.display.get_surface()
    if ekran is None:
        return pozycja

    okno_w, okno_h = ekran.get_size()
    gra_w, gra_h = ROZMIAR_OKNA

    skala = min(okno_w / gra_w, okno_h / gra_h)
    przeskalowane_w = gra_w * skala
    przeskalowane_h = gra_h * skala

    offset_x = (okno_w - przeskalowane_w) / 2
    offset_y = (okno_h - przeskalowane_h) / 2

    x = int((pozycja[0] - offset_x) / skala)
    y = int((pozycja[1] - offset_y) / skala)
    return (x, y)

class Przycisk:
    def __init__(self, x, y, szerokosc, wysokosc, tekst) -> None:
        self.rect = pygame.Rect(x, y, szerokosc, wysokosc)
        self.tekst = tekst 

    def rysuj(self, ekran: pygame.Surface, font: pygame.font.Font, aktywny: bool = False) -> None:
        if aktywny:
            kolor_tla = "#4c8aa2"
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
        self.animacje(ekran)
        pozycja_myszy =  przelicz_pozycje_myszy(pygame.mouse.get_pos())
        for przycisk in self.przyciski:
            przycisk.rysuj(ekran, self.font, przycisk.rect.collidepoint(pozycja_myszy))

    def animacje(self, ekran: pygame.Surface) -> None:
        teraz = pygame.time.get_ticks()

        if not hasattr(self, "_czas_losowania"):
            self._animacje_bohatera = _load_animations()
            self._czas_losowania = 0
            self._pozycja_bohatera = (0, 0)
            self._stan_bohatera = "idle"
            self._odwroc_bohatera = False

        if teraz - self._czas_losowania >= 2000:
            self._czas_losowania = teraz
            self._stan_bohatera = random.choice(["idle", "run"])
            self._odwroc_bohatera = random.choice([True, False])

            pierwsza_klatka = self._animacje_bohatera[self._stan_bohatera][0][0]
            szer, wys = pierwsza_klatka.get_size()

            x = random.choice([random.randint(0, 200 - szer), random.randint(500, 704 - szer)])
            y = random.randint(0, 396 - wys)
            self._pozycja_bohatera = (x, y)

        klatki = self._animacje_bohatera[self._stan_bohatera]
        calkowity_czas = sum(czas for _, czas in klatki)
        uplynelo = (teraz / 1000) % calkowity_czas if calkowity_czas > 0 else 0

        aktualna_klatka = klatki[-1][0]
        for klatka, czas_klatki in klatki:
            if uplynelo < czas_klatki:
                aktualna_klatka = klatka
                break
            uplynelo -= czas_klatki

        if self._odwroc_bohatera:
            aktualna_klatka = pygame.transform.flip(aktualna_klatka, True, False)

        ekran.blit(aktualna_klatka, self._pozycja_bohatera)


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