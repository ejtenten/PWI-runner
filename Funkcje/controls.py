import pygame


class SterowanieOkna:
    def __init__(self, rozmiar: tuple[int, int]) -> None:
        self.widok = pygame.Surface(rozmiar)
        self._pelny_ekran = False
        self._ustaw_tryb()

    def obsluz_zdarzenie(self, zdarzenie: pygame.event.Event) -> bool:
        """Zwróć False, gdy użytkownik zamyka okno lub naciska Esc."""
        if zdarzenie.type == pygame.QUIT:
            return False
        if zdarzenie.type == pygame.KEYDOWN:
            if zdarzenie.key == pygame.K_ESCAPE:
                return False
            if zdarzenie.key in (pygame.K_F4, pygame.K_F11):
                self._pelny_ekran = not self._pelny_ekran
                self._ustaw_tryb()
        if zdarzenie.type == pygame.WINDOWDISPLAYCHANGED:
            self.odswiezanie = pygame.display.get_current_refresh_rate() or 60
        return True

    def wyswietl(self) -> None:
        kadr = self.widok
        if self._przeskalowany_kadr is not None:
            kadr = pygame.transform.scale(kadr, self._obszar.size, self._przeskalowany_kadr)
        if self._obszar.size != self._ekran.get_size():
            self._ekran.fill("black")
        self._ekran.blit(kadr, self._obszar)
        pygame.display.flip()

    def _ustaw_tryb(self) -> None:
        if self._pelny_ekran:
            self._ekran = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            self._ekran = pygame.display.set_mode(self.widok.get_size())
        self.odswiezanie = pygame.display.get_current_refresh_rate() or 60

        ekran = self._ekran.get_rect()
        obszar = self.widok.get_rect()
        skala = min(ekran.width // obszar.width, ekran.height // obszar.height)
        if skala >= 1:
            obszar.size = obszar.width * skala, obszar.height * skala
        else:
            obszar = obszar.fit(ekran)
        obszar.center = ekran.center
        self._obszar = obszar
        self._przeskalowany_kadr = (
            pygame.Surface(obszar.size, 0, self.widok)
            if obszar.size != self.widok.get_size()
            else None
        )
