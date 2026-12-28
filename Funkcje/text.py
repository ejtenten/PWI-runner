from functools import lru_cache

import pygame


_napisy = []


def wstaw(
    x: int, y: int, kolor: str, rozmiar: int, tresc: str, *, kotwica: str = "topleft"
) -> None:
    """Dodaj napis na bieżącą klatkę. Pozycję i rozmiar podaj w pikselach gry."""
    _napisy.append((x, y, kolor, rozmiar, tresc, kotwica))


@lru_cache(maxsize=16)
def _czcionka(rozmiar: int) -> pygame.font.Font:
    return pygame.font.SysFont("segoeuisemibold,arial,dejavusans", rozmiar)


@lru_cache(maxsize=64)
def _napis(tresc: str, kolor: str, rozmiar: int) -> pygame.Surface:
    return _czcionka(rozmiar).render(tresc, True, kolor)


def rysuj(ekran: pygame.Surface, obszar: pygame.Rect, szerokosc_gry: int) -> None:
    """Rysuj po skalowaniu świata, żeby litery zachowały ostre krawędzie."""
    kadr = ekran.subsurface(obszar)
    skala = obszar.width / szerokosc_gry
    for x, y, kolor, rozmiar, tresc, kotwica in _napisy:
        napis = _napis(tresc, kolor, max(1, round(rozmiar * skala)))
        pozycja = (round(x * skala), round(y * skala))
        kadr.blit(napis, napis.get_rect(**{kotwica: pozycja}))
    _napisy.clear()
