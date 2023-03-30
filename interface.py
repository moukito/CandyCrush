import pygame
from pygame.locals import *

def affichage(canvas, grille, dimensions):
    l = len(grille)
    m = min(dimensions.width, dimensions.height)
    x, y = (dimensions.width - m) / 2, (dimensions.height - m) / 2
    w = m / l
    for i in range(l):
        for j in range(l):
            img = pygame.image.load("assets/" + str(grille[i][j]) + ".png").convert_alpha()
            canvas.blit(pygame.transform.scale(img, (w, w)), pygame.Rect(x + w * j, y + w * i, w, w))
    pygame.display.update()
