import random

import pygame

from Development.blob import Blob
from Funkcje import pamiec, text
from Funkcje.controls import ROZMIAR_OKNA
from Funkcje.poziom import Poziom
from Funkcje.Wall import Wall


WYSOKOSC_PODLOGI = 64
SZEROKOSC_SCIAN = 24


class TestRoom(Poziom):
    def __init__(self) -> None:
        szerokosc, wysokosc = ROZMIAR_OKNA
        gora_podlogi = wysokosc - WYSOKOSC_PODLOGI
        prawa_sciana = szerokosc - SZEROKOSC_SCIAN
        super().__init__(spawn=(100, gora_podlogi))

        self.bloczki = [
            Wall(0, gora_podlogi, szerokosc, WYSOKOSC_PODLOGI),
            Wall(0, 0, SZEROKOSC_SCIAN, gora_podlogi),
            Wall(prawa_sciana, 0, SZEROKOSC_SCIAN, gora_podlogi),
            Wall(szerokosc // 2, gora_podlogi - 64, 40, 64),
        ]
        self.wrogowie = [Blob(prawa_sciana - 20 - Blob.WIDTH // 2, gora_podlogi)]
        pamiec.dane.setdefault("waluta_testroom", 0)

    def pokonaj_wroga(self, wrog) -> None:
        super().pokonaj_wroga(wrog)
        pamiec.dane["waluta_testroom"] += random.randint(5, 10)
        pamiec.zapisz()

    def draw(self, ekran: pygame.Surface) -> None:
        super().draw(ekran)
        szerokosc, wysokosc = ekran.get_size()
        waluta = pamiec.dane["waluta_testroom"]
        text.wstaw(36, 20, "#f2f4f8", 20, "WSAD, strzałki, spacja")
        text.wstaw(36, 46, "#b8c5dc", 20, "Skocz na przeciwnika!")
        text.wstaw(szerokosc - 36, 20, "#f2f4f8", 20, f"Waluta: {waluta}", kotwica="topright")
        text.wstaw(12, wysokosc - 10, "#f2f4f8", 16, "-ejten c:", kotwica="bottomleft")
