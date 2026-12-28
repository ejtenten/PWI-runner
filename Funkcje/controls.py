import pygame

from Funkcje import text

#Kamil, dodalem skale zeby okno bylo wieksze
SKALA = 1
ROZMIAR_OKNA = (704 * SKALA, 396 * SKALA)  # Widoczny fragment świata w proporcjach 16:9.
SKALA_SPRITE = 2  # Piksele świata na piksel grafiki.
SKALA_OKNA = 3  # Piksele ekranu na piksel grafiki w trybie okienkowym.


def _rozmiar_kadru(widok, ekran, limit=None):
    """Zachowaj całkowitą liczbę pikseli ekranu na każdy piksel grafiki."""
    szerokosc, wysokosc = widok
    skala = min(
        ekran[0] * SKALA_SPRITE // szerokosc,
        ekran[1] * SKALA_SPRITE // wysokosc,
    )
    if limit is not None:
        skala = min(skala, limit)
    if skala < 1:
        return pygame.Rect((0, 0), widok).fit(pygame.Rect((0, 0), ekran)).size
    return szerokosc * skala // SKALA_SPRITE, wysokosc * skala // SKALA_SPRITE


class SterowanieOkna:
    def __init__(self, rozmiar: tuple[int, int]) -> None:
        self.widok = pygame.Surface(rozmiar)
        self._pelny_ekran = False
        self._ustaw_tryb()

    def obsluz_zdarzenie(self, zdarzenie: pygame.event.Event) -> bool:
        """Zwróć False, gdy użytkownik zamyka okno."""
        if zdarzenie.type == pygame.QUIT:
            return False
        if zdarzenie.type == pygame.KEYDOWN and zdarzenie.key in (pygame.K_F4, pygame.K_F11):
            self._pelny_ekran = not self._pelny_ekran
            self._ustaw_tryb()
        elif zdarzenie.type == pygame.WINDOWDISPLAYCHANGED:
            self.odswiezanie = pygame.display.get_current_refresh_rate() or 60
        return True

    def wyswietl(self) -> None:
        kadr = self.widok
        if self._przeskalowany_kadr is not None:
            kadr = pygame.transform.scale(kadr, self._obszar.size, self._przeskalowany_kadr)
        if self._obszar.size != self._ekran.get_size():
            self._ekran.fill("black")
        self._ekran.blit(kadr, self._obszar)
        text.rysuj(self._ekran, self._obszar, self.widok.get_width())
        pygame.display.flip()

    def _ustaw_tryb(self) -> None:
        widok = self.widok.get_size()
        if self._pelny_ekran:
            self._ekran = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            rozmiar = _rozmiar_kadru(widok, self._ekran.get_size())
        else:
            pulpit = pygame.display.get_desktop_sizes()[0]
            rozmiar = _rozmiar_kadru(widok, pulpit, SKALA_OKNA)
            self._ekran = pygame.display.set_mode(rozmiar)
        self.odswiezanie = pygame.display.get_current_refresh_rate() or 60

        self._obszar = pygame.Rect((0, 0), rozmiar)
        self._obszar.center = self._ekran.get_rect().center
        self._przeskalowany_kadr = (
            pygame.Surface(rozmiar, 0, self.widok) if rozmiar != widok else None
        )
