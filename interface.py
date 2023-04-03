import pygame
from pygame.locals import *

imgs = []
animations = []

"""
animation : tuple -> (type, etape, duree)
    type : int entre 0 et 2
        0 : none 
        1 : explosion
        2 : descente
    etape : int représentant l'étape actuelle
    duree : int représentant le nombre d'étape au total
"""


def init():
    clock = pygame.time.Clock()
    pygame.init()

    # screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    screen = pygame.display.set_mode((0, 0), 0)
    pygame.display.set_caption("Candy Crush")
    icon = pygame.image.load("assets/icon.png").convert_alpha()
    pygame.display.set_icon(icon)
    pygame.mouse.set_visible(True)

    pygame.draw.rect(
        screen,
        (200, 200, 200),
        (0, 0, screen.get_width(), screen.get_height()), width=0)

    dimension = pygame.display.get_window_size()

    title_screen = pygame.image.load("assets/titleScreen2.jpg").convert_alpha()
    title_screen = pygame.transform.scale(
        title_screen,
        dimension
    )

    for i in range(6):
        imgs.append(pygame.image.load("assets/" + str(i + 1) + ".png").convert_alpha())

    pygame.font.init()
    font = pygame.font.SysFont("sans.ttf", 30)

    return screen, clock, font, title_screen


def music():
    pygame.mixer.music.load("sounds/music.mp3")
    pygame.mixer.music.play(-1)


def start(screen):
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return False

            elif event.type == pygame.MOUSEBUTTONUP or event.type == pygame.KEYUP:
                return True

        start_screen = pygame.image.load("assets/titleScreen.jpg").convert_alpha()
        start_screen = pygame.transform.scale(
            start_screen,
            pygame.display.get_window_size()
        )

        screen.blit(start_screen, (0, 0))
        pygame.display.update()


def affichage(screen, clock, font, canvas, grille, dimensions, dragged_point, ori_x, ori_y):
    l = len(grille)
    m = min(dimensions.width, dimensions.height)
    x, y = (dimensions.width - m) / 2, (dimensions.height - m) / 2
    w = m / l
    for i in range(l):
        for j in range(l):
            if i == ori_y and j == ori_x:
                canvas.blit(pygame.transform.scale(imgs[grille[i][j] - 1], (w, w)),
                            pygame.Rect(dragged_point[0] - w / 2, dragged_point[1] - w / 2, w, w))
            else:
                canvas.blit(pygame.transform.scale(imgs[grille[i][j] - 1], (w, w)),
                            pygame.Rect(x + w * j, y + w * i, w, w))

    screen.blit(canvas, (0, 0))

    text = font.render(str(clock.get_fps()), True, (255, 255, 255))
    screen.blit(text, (0, 0))

    pygame.display.update()


def stop():
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
