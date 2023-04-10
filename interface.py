import pygame
import time
from pygame.locals import *

do_anim = False  # Pas mal de bugs encore, à activer à ses risques et périls
imgs = []
animations = []
anim = False
started = False
coord_anim = []
duree_anim = 0.5
type_anim = []

"""
animation : tuple -> (type, etape, duree, duree_s, debut, x, y, type, started)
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

    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    pygame.display.set_caption("Candy Crush")
    icon = pygame.image.load("assets/icon.png").convert_alpha()
    pygame.display.set_icon(icon)
    pygame.mouse.set_visible(True)

    pygame.draw.rect(
        screen,
        (200, 200, 200),
        (0, 0, screen.get_width(), screen.get_height()), width=0)

    dimension = pygame.display.get_window_size()

    title_screen = pygame.image.load("assets/background.jpg").convert_alpha()
    title_screen = pygame.transform.scale(
        title_screen,
        dimension
    )

    for i in range(6):
        imgs.append(pygame.image.load(
            "assets/" + str(i + 1) + ".png").convert_alpha())

    return screen, clock, font, title_screen


def disparition(x, y, t, step):
    global anim

    if do_anim:
        anim = True

        if len(animations) - 1 < step:
            animations.append([])
            coord_anim.append([])
            type_anim.append([])

        animations[step].append(
            [0, 0, 50, duree_anim, time.time(), x, y, t, False])
        coord_anim[step].append((x, y))
        type_anim[step].append(0)


def apparition(x, y, t, step):
    global anim

    if do_anim:
        anim = True

        if len(animations) - 1 < step:
            animations.append([])
            coord_anim.append([])
            type_anim.append([])

        animations[step].append(
            [1, 0, 50, duree_anim, time.time(), x, y, t, False])
        coord_anim[step].append((x, y))
        type_anim[step].append(1)


def descente(xa, ya, xb, yb, t, step):
    global anim

    if do_anim:
        anim = True

        if len(animations) - 1 < step:
            animations.append([])
            coord_anim.append([])
            type_anim.append([])

        animations[step].append(
            [2, 0, 100, duree_anim, time.time(), xa, ya, t, False, yb])
        coord_anim[step].append((xa, ya))
        type_anim[step].append(2)


def music():
    pygame.mixer.music.load("sounds/music.mp3")
    pygame.mixer.music.set_volume(0.2)
    pygame.mixer.music.play(-1)


def start(screen):
    run = True
    retour = True

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                retour = False
                run = False

            elif event.type == pygame.MOUSEBUTTONUP or event.type == pygame.KEYUP:
                run = False

        start_screen = pygame.image.load(
            "assets/titleScreen.jpg").convert_alpha()
        start_screen = pygame.transform.scale(
            start_screen,
            pygame.display.get_window_size()
        )

        screen.blit(start_screen, (0, 0))
        pygame.display.update()

    return retour


def afficher_score(screen, score):
    run = True

    font = pygame.font.SysFont("sans.ttf", 100)
    score_txt = font.render(f"Score final : {score}", True, (0, 0, 0))

    start_screen = pygame.image.load("assets/background.jpg").convert_alpha()
    start_screen = pygame.transform.scale(
        start_screen,
        pygame.display.get_window_size()
    )

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                run = False

        screen.blit(start_screen, (0, 0))
        screen.blit(score_txt, ((pygame.display.get_window_size()[0] - score_txt.get_size()[
                    0]) / 2, (pygame.display.get_window_size()[1] - score_txt.get_size()[1]) / 2))

        pygame.display.update()

    stop()


def reset():
    global started, anim

    started = True
    anim = False
    animations.clear()
    type_anim.clear()
    coord_anim.clear()


def affichage(screen, score, clock, font, canvas, grille, dimensions, dragged_point, ori_x, ori_y):
    global anim

    l = len(grille)
    m = min(dimensions.width, dimensions.height)
    x, y = (dimensions.width - m) / 2, (dimensions.height - m) / 2
    w = m / l
    for i in range(l):
        for j in range(l):
            if started and anim and (j, i) in coord_anim[0]:
                k = 0
                while len(animations) > 0 and k < len(animations[0]):
                    animation = animations[0][k]
                    if animation[5] == j and animation[6] == i:
                        done = True

                        if animation[0] == 0:
                            canvas.blit(pygame.transform.scale(imgs[animation[7] - 1], (w - animation[1]/animation[2] * w, w - animation[1]/animation[2] * w)), pygame.Rect(
                                x + w * j + animation[1]/animation[2] * w / 2, y + w * i + animation[1]/animation[2] * w / 2, w - animation[1]/animation[2] * w / 2, w - animation[1]/animation[2] * w / 2))
                            pass
                        elif animation[0] == 2:
                            if 0 in type_anim[0]:
                                animations[0].append(animations[0].pop(0))
                                coord_anim[0].append(coord_anim[0].pop(0))
                                type_anim[0].append(type_anim[0].pop(0))
                                done = False
                            else:
                                canvas.blit(pygame.transform.scale(imgs[animation[7] - 1], (w, w)), pygame.Rect(x + w * j, y + w * (
                                    animation[6] + (animation[9] - animation[6]) * animation[1] / animation[2]), w, w))
                                if animation[8] == False:
                                    animation[8] = True
                                    animation[4] = time.time()
                        elif animation[0] == 1:
                            if 0 in type_anim[0] or 2 in type_anim[0]:
                                animations[0].append(animations[0].pop(0))
                                coord_anim[0].append(coord_anim[0].pop(0))
                                type_anim[0].append(type_anim[0].pop(0))
                                done = False
                            else:
                                canvas.blit(pygame.transform.scale(imgs[animation[7] - 1], (animation[1]/animation[2] * w, animation[1]/animation[2] * w)), pygame.Rect(
                                    x + w * j + w / 2 - animation[1]/animation[2] * w / 2, y + i * w + w / 2 - animation[1]/animation[2] * w / 2, animation[1]/animation[2] * w, animation[1]/animation[2] * w))
                                if animation[8] == False:
                                    animation[8] = True
                                    animation[4] = time.time()

                        if done:
                            animation[1] = round(
                                (time.time() - animation[4]) * animation[2] / animation[3])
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
                            break
                    k += 1
            elif i == ori_y and j == ori_x:
                canvas.blit(pygame.transform.scale(imgs[grille[i][j] - 1], (w, w)), pygame.Rect(
                    dragged_point[0] - w / 2, dragged_point[1] - w / 2, w, w))
            elif grille[i][j] != 0:
                canvas.blit(pygame.transform.scale(imgs[grille[i][j] - 1], (w, w)),
                            pygame.Rect(x + w * j, y + w * i, w, w))
    screen.blit(canvas, (0, 0))

    # text = font.render(str(clock.get_fps()), True, (255, 255, 255))
    # screen.blit(text, (0, 0))
    score_txt = font.render(f"Score : {score}", True, (255, 255, 255))
    screen.blit(score_txt, (20, 20))

    pygame.display.update()


def stop():
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
