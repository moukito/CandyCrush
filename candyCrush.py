#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# groupe 4

# TODO : formatage + suppression de variable inutiles
# TODO : commenter et (re)faire les docstrings 

import matplotlib.pyplot as plt
import random

# import interface graphique
import interface
import pygame

MAX_COULEURS = 6


def affichage_grille(grille, nb_type_bonbons):
    """
    Affiche la grille de jeu "grille" contenant au
    maximum "nb_type_bonbons" couleurs de bonbons différentes.

    Parameters
    ----------
    grille : list
        Correspond à une liste 2D crée avec la fonction creer_grille
    nb_type_bonbons : int
        Correspond au nombre de bonbons de couleurs différentes

    Returns
    -------
    affichage : Renvoie notre liste de base.
    """
    plt.imshow(grille, vmin=0, vmax=nb_type_bonbons - 1, cmap="jet")
    plt.pause(0.1)
    plt.draw()
    plt.pause(0.1)


def creer_random(taille):
    """
    Permet de creer notre toute première liste 2D

    Parameters
    ----------
    taille : int
        Correspond au nombre de colonnes et de lignes de la liste 2D.

    Returns
    -------
    affichage : liste
    """
    liste2D = []
    for i in range(taille):
        liste2D.append(list())
        for j in range(taille):
            liste2D[i].append(random.randint(1, 4))
    return liste2D


def creer_grille(taille):
    grille = creer_random(taille)
    enleve_combinaisons(grille)
    while arret_du_jeu(grille):
        grille = creer_random(taille)
        enleve_combinaisons(grille)
    return grille


def echange(grille, x1, y1, x2, y2):
    """
    Permet d'échanger deux bonbons dans la grille

    Parameters
    ----------
    grille : list
        Correspond à notre liste 2D.
    x1, x2 : int
        Correspond à la coordonnée le long d'une ligne de chaque bonbon
    y1, y2 : int
        Correspond à la coordonnée le long d'une colonne de chaque bonbon

    Returns
    -------
    affichage : Grille avec les différentes modifications

    """
    grille[y1][x1], grille[y2][x2] = grille[y2][x2], grille[y1][x1]


def detecte_voisins(grille, x, y):
    """
    Detecte les bonbons du même type dans les cases autours d'un bonbon

    Parameters
    ----------
    grille : list
        Correspond à notre liste 2D.
    x : int
        Correspond à la coordonnée le long d'une ligne
    y : int
        Correspond à la coordonnée le long d'une colonne

    Returns
    -------
    voisins : list of tuple
        Correspond à la liste des coordonnées (sous formes de tuples) des voisins du même type

    """
    voisins = []

    if x >= 0 and y >= 0 and x < len(grille) and y < len(grille):
        type_bonbon = grille[y][x]
        for i in range(x - 1, x + 2):
            for j in range(y - 1, y + 2):
                if not (i == x and j == y) and i < len(grille) and j < len(grille) and i >= 0 and j >= 0 and grille[j][
                    i] == type_bonbon:
                    voisins.append((i, j))
    return voisins


def detecte_adjacents(grille, x, y):
    voisins = []

    if x >= 0 and x < len(grille) and y >= 0 and y < len(grille):
        cases = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        for case in cases:
            if case[0] >= 0 and case[0] < len(grille) and case[1] >= 0 and case[1] < len(grille) and grille[case[1]][
                case[0]] == grille[y][x]:
                voisins.append(case)

    return voisins


def detecte_adjacents_type(grille, x, y, type):
    voisins = []

    if x >= 0 and x < len(grille) and y >= 0 and y < len(grille):
        cases = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        for case in cases:
            if case[0] >= 0 and case[0] < len(grille) and case[1] >= 0 and case[1] < len(grille) and grille[case[1]][
                case[0]] == type:
                voisins.append(case)

    return voisins

def detecte_coordonnees_combinaison(grille, x, y, step):
    """
    Renvoie une liste contenant les coordonnées de tous les bonbons
    appartenant à la combinaison du bonbon (x, y).

    Parameters
    ----------
    grille : list
        Correspond à notre liste2D de base.
    x : int
        Correspond à la coordonnée le long d'une ligne du bonbon qu'on veut étudier.
    y : int
        Correspond à la coordonnée le long d'une colonne du bonbon qu'on veut étudier.
    Returns
    -------
    affichage : Renvoie une liste de coordonnées
    """
    nb = 0
    combinaison = []
    t = []
    voisins = detecte_adjacents(grille, x, y)
    if (x - 1, y) in voisins and (x + 1, y) in voisins or (x, y - 1) in voisins and (x, y + 1) in voisins:
        combinaison += voisins
        nb += len(combinaison) + 1
        t += voisins
        while len(combinaison) != 0:
            case = combinaison.pop()
            if grille[case[0]][case[1]] != 0:
                type = grille[case[0]][case[1]]
                effacer_pion(grille, case[0], case[1], step)
                t.append((case[0], case[1]))
                combinaison += detecte_adjacents_type(grille, case[0], case[1], type)
                nb += 1
    return nb

def detecte_toutes_combinaisons(grille, step):
    """
    Detecte l'ensemble des combinaisons présentes sur la grille

    Parameters
    ----------
    grille : list
        Correspond à notre liste2D de base.

    Returns
    -------
    liste_combinaisons : list of list of tuple
        Correspond à la liste des listes de coordonnées des combinaisons 
    """
    tot = 0
    for x in range(len(grille)):
        for y in range(len(grille)):
            if grille[y][x] != 0:
                tot += detecte_coordonnees_combinaison(grille, x, y, step)
    return tot


def test_detecte_coordonnes_combinaison():
    """
    Test la fonction detecte_coordonnees_combinaison(grille, i, j).
    Pour chaque cas de test, affiche True si le test passe, False sinon

    Returns
    -------
    affichage : Renvoie une liste de coordonnées
    """
    return


def remplissage(grille, x, y, step):
    """
    Permet de remplir les cases vides avec de nouveau pions avec les coordonnées (x,y) de la case vide.

    Parameters
    ----------
    grille : list
        Grille de jeu.
    x : int
        Coordonnée en x(abscisse) du pion à remplir.
    y : int
        Coordonnée en y(ordonné) du pion à remplir.

    Returns
    -------
    None.
    """
    grille[y][x] = random.randint(1, MAX_COULEURS)
    interface.apparition(x, y, step)


def descente(grille, x, y, step):
    """
    Permet de faire descendre un pion au plus bas possible en fonction de ses coordonnées (x,y).

    Parameters
    ----------
    grille : list
        Grille de jeu.
    x : int
        Coordonnée en x(abscisse) du pion à descendre.
    y : int
        Coordonnée en y(ordonné) du pion à descendre.

    Returns
    -------
    None.
    """
    ybas = y
    for i in range(y, len(grille)):
        if grille[i][x] == 0:
            ybas = i
    if ybas != y:
        grille[ybas][x], grille[y][x] = grille[y][x], 0
    interface.descente(x, y, x, ybas, step)

def effacer_pion(grille, x, y, step):
    """
    Permet d'effacer un pion de coordonnée (x,y).

    Parameters
    ----------
    grille : list
        Grille de jeu.
    x : int
        Coordonnée en x(abscisse) du pion à effacer.
    y : int
        Coordonnée en y(ordonné) du pion à effacer.

    Returns
    -------
    None.
    """
    interface.disparition(x, y, grille[y][x], step)
    grille[y][x] = 0


def arret_du_jeu(grille):
    """
    Vérifie si au moins une combinaison est encore possible.

    Parameters
    ----------
    grille : list
        Grille de jeu.

    Returns
    -------
    fin : bool
        Renvoie True si aucune combinaison est possible.
    """
    fin = True

    for i in range(len(grille)):
        for j in range(len(grille)):
            if fin:
                fin = not (detecte_diagonale(grille, i, j))
    return fin


def detecte_diagonale(grille, x, y):
    """
    Permet de vérifier qu'une combinaison est toujours possible autour d'un couple de pions.

    Parameters
    ----------
    grille : list
        Grille de jeu.

    pions : list of tuple
        liste de deux pions dont on veut verifier si la combinaison est encore possible.

    Returns
    -------
    booleen : bool
        renvoie True si une combinaison est toujours possible False sinon.
    """

    detecte = False
    voisins = detecte_voisins(grille, x, y)
    if len(voisins) > 1:
        for voisin in voisins:
            if (voisin[0] + 2, voisin[1]) in voisins or (voisin[0], voisin[1] + 2) in voisins:
                detecte = True
        if not (detecte):
            for voisin in voisins:
                if (voisin[0] + 2, voisin[1] - 1) in voisins or (voisin[0] + 2, voisin[1] + 1) in voisins or (
                        voisin[0] - 1, voisin[1] + 2) in voisins or (voisin[0] + 1, voisin[1] + 2) in voisins:
                    detecte = True
    return detecte


def enleve_combinaisons(grille):
    step = 0
    nb = detecte_toutes_combinaisons(grille, step)
    tot = nb
    
    for j in range(len(grille)-1, -1, -1):
        for i in range(len(grille)):
            #pass
            descente(grille, i, j, step)

    for i in range(len(grille)):
        for j in range(len(grille)):
            if grille[j][i] == 0:
                remplissage(grille, i, j, step)

    while nb != 0:
        step += 1
        for j in range(len(grille)-1, -1, -1):
            for i in range(len(grille)):
                #pass
                descente(grille, i, j, step)

        for i in range(len(grille)):
            for j in range(len(grille)):
                if grille[j][i] == 0:
                    remplissage(grille, i, j, step)
        
        nb = detecte_toutes_combinaisons(grille, step)
        tot += nb
    return incrementer_score(tot)


# TODO : Prendre en compte la liste des combinaisons au lieu du nombre de pions détruits
def incrementer_score(nb_pion_detruit):
    """
    Permet d'incrémenter le score du montant de points gagné en fonction du combo.

    Parameters
    ----------
    nb_pion_detruit : int
        Correspond au nombre de pions détruit lors du dernier échange.

    score : int
        Valeur actuelle du score du joueur

    Returns
    -------
    score : int
        Valeur finale du score du joueur.
    """
    score = 0
    if nb_pion_detruit != 0:
        score = 100 * (nb_pion_detruit - 2)
    return score


# =============================================================================
# def test_detecte_coordonnees_combinaison():
#     """
#     Test la fonction detecte_coordonnees_combinaison(grille, i, j).
#     Pour chaque cas de test, affiche True si le test passe,
#     False sinon
#     """
#
#     # Test1: Description du cas testé
#     grille =  # Donner une liste
#     x =  # Donner un entier
#     y =  # Donner un entier
#     print(detecte_coordonnees_combinaison(grille, x, y) ==  # Résultat attendu
#
#     # Test2: Description du cas testé
#     grille=# Donner une liste
#     x=# Donner un entier
#     y=# Donner un entier
#     print(detecte_coordonnees_combinaison(grille, x, y) ==  # Résultat attendu
#     # ...
# =============================================================================


def affichage_terminal(grille):
    for i in grille:
        print(*i, end="\n")


"""if "__main__" == __name__:
    score = int()
    grille = creer_grille(int(input("taille de la grille : ")))

    while not arret_du_jeu(grille):
        print()
        affichage_terminal(grille)
        x1 = int(input("\nQuel bonbon voulez-vous échanger ?\nCoordonnée en x : "))
        y1 = int(input("Coordonnée en y : "))
        x2 = int(input("\nAvec quel bonbon ?\nCoordonnée en x : "))
        y2 = int(input("Coordonnée en y : "))
        echange(grille, x1, y1, x2, y2)

        score += enleve_combinaisons(grille)
    
    print(f"\nLa partie est terminée, vous avez {score} points !")"""

if "__main__" == __name__:
    score = int()
    grille = creer_grille(10)

    pygame.init()
    clock = pygame.time.Clock()


    #screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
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

    rectangle = pygame.Rect(0, 0, dimension[0], dimension[1])

    run = True
    draging = False 
    ori_x, ori_y = -1, -1
    pos = (-1, -1)

    screen, clock, font, title_screen = interface.init()

    interface.music()

    run = interface.start(screen)

    print("reset")
    while not arret_du_jeu(grille) and run:
        clock.tick(0)
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                run = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = mouse_x, mouse_y = event.pos
                    dimensions = screen.get_rect()
                    m = min(dimensions.width, dimensions.height)
                    min_x, min_y = (dimensions.width - m) / 2, (dimensions.height - m) / 2
                    if mouse_x >= min_x and mouse_x <= min_x + m and mouse_y >= min_y and mouse_y <= min_y + m:
                        w = m / len(grille)
                        ori_x, ori_y = (mouse_x - min_x) // w, (mouse_y - min_y) // w
                        dragging = True

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    mouse_x, mouse_y = event.pos
                    dimensions = screen.get_rect()
                    m = min(dimensions.width, dimensions.height)
                    min_x, min_y = (dimensions.width - m) / 2, (dimensions.height - m) / 2
                    w = m / len(grille)
                    new_x, new_y = (mouse_x - min_x) // w, (mouse_y - min_y) // w
                    if new_x == ori_x and abs(new_y - ori_y) == 1 or new_y == ori_y and abs(new_x - ori_x) == 1:
                        echange(grille, int(ori_x), int(ori_y), int(new_x), int(new_y))
                        score += enleve_combinaisons(grille)

                    dragging = False
                    ori_x, ori_y = -1, -1
                    pos = (-1, -1)

            elif event.type == pygame.MOUSEMOTION:
                if dragging:
                    pos = event.pos

        if run:
            interface.affichage(screen, clock, font, title_screen.copy(), grille, screen.get_rect(), pos, ori_x, ori_y)

            text = font.render(str(clock.get_fps()), True, (255, 255, 255))
            screen.blit(text, (0, 0))
            score_txt = font.render(f"Score : {score}", True, (255, 255, 255))
            screen.blit(score_txt, (10, 100))
            
            pygame.display.update()

    interface.stop()