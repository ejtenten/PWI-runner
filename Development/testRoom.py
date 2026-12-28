import random

import pygame

from Development.blob import Blob
from Funkcje import pamiec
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
        self.font = pygame.font.Font(None, 30)
        self.sterowanie = self.font.render("WSAD, strzałki, spacja", True, "#f2f4f8")
        self.cel = self.font.render("Skocz na przeciwnika!", True, "#b8c5dc")
        self.podpis = pygame.font.Font(None, 24).render("-ejten c:", True, "#f2f4f8")
        pamiec.dane.setdefault("waluta_testroom", 0)

    def pokonaj_wroga(self, wrog) -> None:
        super().pokonaj_wroga(wrog)
        pamiec.dane["waluta_testroom"] += random.randint(5, 10)
        pamiec.zapisz()

    def draw(self, ekran: pygame.Surface) -> None:
        super().draw(ekran)
        szerokosc, wysokosc = ekran.get_size()
        waluta = self.font.render(f"Waluta: {pamiec.dane['waluta_testroom']}", True, "#f2f4f8")
        ekran.blit(self.sterowanie, (36, 20))
        ekran.blit(self.cel, (36, 46))
        ekran.blit(waluta, waluta.get_rect(topright=(szerokosc - 36, 20)))
        ekran.blit(self.podpis, self.podpis.get_rect(bottomleft=(12, wysokosc - 10)))
