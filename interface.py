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
    for i in range(6):
        imgs.append(pygame.image.load("assets/" + str(i + 1) + ".png").convert_alpha())

def affichage(canvas, grille, dimensions, dragged_point, ori_x, ori_y):
    l = len(grille)
    m = min(dimensions.width, dimensions.height)
    x, y = (dimensions.width - m) / 2, (dimensions.height - m) / 2
    w = m / l
    for i in range(l):
        for j in range(l):
            if i == ori_y and j == ori_x:
                canvas.blit(pygame.transform.scale(imgs[grille[i][j] - 1], (w, w)), pygame.Rect(dragged_point[0] - w / 2, dragged_point[1] - w / 2, w, w))
            else:
                canvas.blit(pygame.transform.scale(imgs[grille[i][j] - 1], (w, w)), pygame.Rect(x + w * j, y + w * i, w, w))
    pygame.display.update()
