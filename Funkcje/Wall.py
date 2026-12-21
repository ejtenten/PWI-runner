import pygame


class Wall:
    """Nieruchomy prostokąt używany jako ściana, podłoga lub platforma."""

    def __init__(
        self, x: int, y: int, width: int, height: int, color: str = "#334566"
    ) -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def draw(self, ekran: pygame.Surface) -> None:
        pygame.draw.rect(ekran, self.color, self.rect)
