import pygame
from pygame.locals import *


class InterfaceGraphique:
    def __init__(self):
        # self._clock = pygame.time.Clock()

        pygame.init()

        self._screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        pygame.display.set_caption("Victime-Brocoli")
        self._icone = pygame.image.load("assets/icon.png").convert_alpha()
        pygame.display.set_icon(self._icone)
        pygame.mouse.set_visible(True)

        pygame.draw.rect(
            self._screen,
            (0, 0, 0),
            (0, 0, self._screen.get_width(), self._screen.get_height()), width=0)

        # self._dimension = pygame.display.get_window_size()

        # self._title_screen = pygame.image.load("assets/titleScreen.jpg").convert_alpha()
        # self._title_screen = pygame.transform.scale(
        #     self._title_screen,
        #     self._dimension
        # )

        # self._rectangle = pygame.Rect(0, 0, self._dimension[0], self._dimension[1])

        # self._screen.blit(self._title_screen, self._rectangle)

        while True:
            pass


if __name__ == "__main__":
    InterfaceGraphique()
