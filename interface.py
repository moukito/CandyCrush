import pygame
import time
from pygame.locals import *

imgs = []
animations = []
anim = False
coord_anim = []
duree_anim = 2
type_anim = []

"""
animation : tuple -> (type, etape, duree, duree_s, debut, x, y)
    type : int entre 0 et 2
        0 : disparition 
        1 : apparition
        2 : descente (ajout des coordonnées d'un point au tuple)
    etape : int représentant l'étape actuelle
    duree : int représentant le nombre d'étape au total
    duree_s : int représentant la durée totale de l'animation
"""


def init():
    clock = pygame.time.Clock()
    pygame.init()
    pygame.font.init()

    font = pygame.font.SysFont("sans.ttf", 30)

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

    return screen, clock, font, title_screen

def disparition(x, y, t, step):
    global anim
    anim = True

    if len(animations) - 1 < step:
        animations.append([])
        coord_anim.append([])
        type_anim.append([])

    animations[step].append([0, 0, 50, duree_anim, time.time(), x, y, t])
    coord_anim[step].append((x, y))
    type_anim[step].append(0)

def apparition(x, y, step):
    global anim
    anim = True

    if len(animations) - 1 < step:
        animations.append([])
        coord_anim.append([])
        type_anim.append([])

    animations[step].append([1, 0, 50, duree_anim, time.time(), x, y])
    coord_anim[step].append((x, y))
    type_anim[step].append(1)

def descente(xa, ya, xb, yb, step):
    global anim
    anim = True

    if len(animations) - 1 < step:
        animations.append([])
        coord_anim.append([])
        type_anim.append([])

    animations[step].append([2, 0, 100, duree_anim, time.time(), xa, ya, xb, yb])
    coord_anim[step].append((xa, ya))
    type_anim[step].append(2)

def affichage(canvas, grille, dimensions, dragged_point, ori_x, ori_y):
    global anim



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
            if anim and (j, i) in coord_anim[0]:
                k = 0
                while len(animations) > 0 and k < len(animations[0]):
                    animation = animations[0][k]
                    if animation[5] == j and animation[6] == i:
                        notdone = False
                        
                        if animation[0] == 0:
                            canvas.blit(pygame.transform.scale(imgs[animation[7] - 1], (w - animation[1]/animation[2] * w, w - animation[1]/animation[2] * w)), pygame.Rect(x + w * j + animation[1]/animation[2] * w / 2, y + w * i + animation[1]/animation[2] * w / 2, w - animation[1]/animation[2] * w / 2, w - animation[1]/animation[2] * w / 2))
                        elif animation[0] == 1:
                            if 0 in type_anim[0]:
                                animations[0].append(animations[0].pop(0))
                                coord_anim[0].append(coord_anim[0].pop(0))
                                type_anim[0].append(type_anim[0].pop(0))
                                notdone = True
                            else:
                                canvas.blit(pygame.transform.scale(imgs[grille[i][j] - 1], (animation[1]/animation[2] * w, animation[1]/animation[2] * w)), pygame.Rect(x + w * j + w / 2 - animation[1]/animation[2] * w / 2, y + i * w + w / 2 - animation[1]/animation[2] * w / 2, animation[1]/animation[2] * w, animation[1]/animation[2] * w))
                        elif animation[0] == 2:
                            if 0 in type_anim[0] or 1 in type_anim[0]:
                                animations[0].append(animations[0].pop(0))
                                coord_anim[0].append(coord_anim[0].pop(0))
                                type_anim[0].append(type_anim[0].pop(0))
                            else:
                                canvas.blit(pygame.transform.scale(imgs[grille[i][j] - 1], (w, w)), pygame.Rect(x + w * j, y + w * (animation[6] + (animation[8] - animation[6]) * animation[1] / animation[2]), w, w))

                        animation[1] = round((time.time() - animation[4]) * animation[2] / animation[3])
                        if animation[1] >= animation[2]:
                            animations[0].pop(k)
                            coord_anim[0].pop(k)
                            type_anim[0].pop(k)
                            if len(animations[0]) == 0:
                                animations.pop(0)
                                coord_anim.pop(0)
                                type_anim.pop(0)
                            if len(animations) == 0:
                                anim = False
                    k += 1
            elif i == ori_y and j == ori_x:
                canvas.blit(pygame.transform.scale(imgs[grille[i][j] - 1], (w, w)), pygame.Rect(dragged_point[0] - w / 2, dragged_point[1] - w / 2, w, w))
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
