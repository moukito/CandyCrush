#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# groupe 4

# imports pour l'interface graphique
import interface
import pygame
import matplotlib.pyplot as plt

# autres imports
import random


def test_detecte_coordonnees_combinaison():
    """
    Test la fonction detecte_coordonnees_combinaison(grille, i, j).
    Pour chaque cas de test, affiche True si le test passe,
    False sinon
    """

    print("\nTests : ")

    # Test 1 : Cas simple horizontal : 3 bonbons alignés horizontalement 
    grille = [
        [1, 1, 1],
        [5, 2, 3],
        [6, 5, 4],
    ]
    x = 1
    y = 0
    print("Test 1 :", detecte_coordonnees_combinaison(
        grille, x, y, 0) == [(2, 0), (0, 0), (1, 0)])

    # Test 2 : Cas simple vertical : 3 bonbons alignés verticalement
    grille = [
        [5, 1, 2],
        [5, 1, 3],
        [6, 1, 4],
    ]
    x = 1
    y = 1
    print("Test 2 :", detecte_coordonnees_combinaison(
        grille, x, y, 0) == [(1, 2), (1, 0), (1, 1)])

    # Test 3 : Cas vertical : 4 bonbons alignés verticalement
    grille = [
        [5, 1, 2, 5],
        [5, 1, 3, 1],
        [6, 1, 4, 3],
        [6, 1, 4, 2],
    ]
    x = 1
    y = 1
    print("Test 3 :", detecte_coordonnees_combinaison(
        grille, x, y, 0) == [(1, 2), (1, 0), (1, 1), (1, 3)])

    # Test 4 : Cas horizontal : 4 bonbons alignés horizontalement
    grille = [
        [1, 1, 1, 1],
        [5, 2, 3, 6],
        [6, 5, 4, 5],
        [6, 5, 4, 5],
    ]
    x = 1
    y = 0
    print("Test 4 :", detecte_coordonnees_combinaison(
        grille, x, y, 0) == [(2, 0), (0, 0), (1, 0), (3, 0)])

    # Test 5 : Cas complexe 1 : il y a une chaine qui fait le tour de la grille, 
    #   chaque bonbon n'a au plus que 2 bonbons adjacents 
    grille = [
        [1, 1, 1, 3],
        [1, 2, 1, 1],
        [1, 5, 4, 5],
        [1, 1, 1, 1],
    ]
    x = 1
    y = 0
    print("Test 5 :", detecte_coordonnees_combinaison(grille, x, y, 0) == [
          (2, 0), (0, 0), (1, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (3, 3), (2, 1), (3, 1)])

    # Test 6 : Cas complexe 2 : il y a une chaine en forme d'escalier avec des 
    #   bonbons ayant plus de 2 bonbons adjacents
    grille = [
        [1, 5, 3, 1],
        [5, 2, 1, 1],
        [2, 1, 1, 5],
        [1, 1, 1, 5],
    ]
    x = 1
    y = 3
    print("Test 6 :", detecte_coordonnees_combinaison(grille, x, y, 0) == [
          (2, 3), (0, 3), (1, 2), (1, 3), (2, 2), (2, 3), (2, 1), (3, 1), (3, 0)])

    # Test 7 : Cas où il n'y a rien : le bonbon visé n'est pas dans une combinaison
    grille = [
        [1, 5, 3, 1],
        [5, 2, 1, 1],
        [2, 1, 1, 5],
        [1, 1, 1, 5],
    ]
    x = 1
    y = 0
    print("Test 7 :", detecte_coordonnees_combinaison(grille, x, y, 0) == [])

    # Test 8 : Cas où il n'y a rien : il n'y a pas du tout de combinaison
    grille = [
        [1, 5, 3, 1],
        [5, 2, 1, 4],
        [2, 1, 2, 5],
        [1, 5, 1, 5],
    ]
    x = 1
    y = 0
    print("Test 8 :", detecte_coordonnees_combinaison(grille, x, y, 0) == [])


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
    Permet de creer notre toute première liste 2D avec des nombres aléatoires

    Parameters
    ----------
    taille : int
        Correspond au nombre de colonnes et de lignes de la liste 2D.

    Returns
    -------
    liste2D : liste
        La grille aléatoire 
    """

    liste2D = []
    for i in range(taille):
        liste2D.append(list())
        for j in range(taille):
            liste2D[i].append(random.randint(1, 4))
    return liste2D


def creer_grille(taille):
    """
    Permet de creer une grille sans combinaisons de taille 'taille'

    Parameters
    ----------
    taille : int
        Correspond au nombre de colonnes et de lignes de la liste 2D.

    Returns
    -------
    grille : liste
        La grille sans combinaisons
    """

    grille = creer_random(taille)
    enleve_combinaisons(grille)
    while arret_du_jeu(grille):
        grille = creer_random(taille)
        enleve_combinaisons(grille)
    return grille


def echange(grille, x1, y1, x2, y2):
    """
    Permet d'échanger deux bonbons dans la grille si c'est possible

    Parameters
    ----------
    grille : list
        Correspond à notre liste 2D.
    x1, x2 : int
        Correspond à la coordonnée le long d'une ligne de chaque bonbon
    y1, y2 : int
        Correspond à la coordonnée le long d'une colonne de chaque bonbon
    """

    # on echange
    grille[y1][x1], grille[y2][x2] = grille[y2][x2], grille[y1][x1]

    # on vérifie qu'une combinaison est possible
    echange = False
    # dans un sens
    voisins = detecte_adjacents(grille, x2, y2, grille[y2][x2])
    voisins.append((x2, y2))
    for voisin in voisins:
        if detecte_combinaison_centree(detecte_adjacents(grille, voisin[0], voisin[1], grille[voisin[1]][voisin[0]]), voisin[0], voisin[1]):
            echange = True
    # et dans l'autre
    voisins = detecte_adjacents(grille, x1, y1, grille[y1][x1])
    voisins.append((x1, y1))
    for voisin in voisins:
        if detecte_combinaison_centree(detecte_adjacents(grille, voisin[0], voisin[1], grille[voisin[1]][voisin[0]]), voisin[0], voisin[1]):
            echange = True

    # si il n'y a pas de combinaison, on retourne à l'état initial
    if not echange:
        grille[y1][x1], grille[y2][x2] = grille[y2][x2], grille[y1][x1]


def detecte_voisins(grille, x, y):
    """
    Detecte les bonbons du même type dans les cases autours d'un bonbon (même en diagonale)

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

    # on regarde si les coordonnees sont en dehors de la grille
    if x >= 0 and y >= 0 and x < len(grille) and y < len(grille):
        type_bonbon = grille[y][x]

        # on regarde autours du bonbon si il y a d'autres bonbons du même type
        for i in range(x - 1, x + 2):
            for j in range(y - 1, y + 2):
                if not (i == x and j == y) and i < len(grille) and j < len(grille) and i >= 0 and j >= 0 and grille[j][
                        i] == type_bonbon:
                    voisins.append((i, j))
    return voisins


def detecte_adjacents(grille, x, y, type):
    """
    Detecte les bonbons du même type dans les cases autours d'un bonbon de type 'type' (pas en diagonale)

    Parameters
    ----------
    grille : list
        Correspond à notre liste 2D.
    x : int
        Correspond à la coordonnée le long d'une ligne
    y : int
        Correspond à la coordonnée le long d'une colonne
    type : int
        Correspond au type du bonbon à détecter (1 à 6)

    Returns
    -------
    voisins : list of tuple
        Correspond à la liste des coordonnées (sous formes de tuples) des voisins du même type
    """

    voisins = []

    # on regarde si les coordonnees sont en dehors de la grille
    if x >= 0 and x < len(grille) and y >= 0 and y < len(grille):
        # on regarde à côté du bonbon si il y a d'autres bonbons du même type
        cases = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        for case in cases:
            if case[0] >= 0 and case[0] < len(grille) and case[1] >= 0 and case[1] < len(grille) and grille[case[1]][
                    case[0]] == type:
                voisins.append(case)

    return voisins


def detecte_combinaison_centree(voisins, x, y):
    """
    Detecte si une combinaison a lieu autours du bonbon de coordonnées (x, y)

    Parameters
    ----------
    voisins : list
        Correspond au voisins adjacents au bonbon
    x : int
        Correspond à la coordonnée le long d'une ligne
    y : int
        Correspond à la coordonnée le long d'une colonne

    Returns
    -------
    bool : 
        Si il y a une combinaison
    """

    return (x - 1, y) in voisins and (x + 1, y) in voisins or (x, y - 1) in voisins and (x, y + 1) in voisins


# etape SEULEMENT UTILISEE POUR L'INTERFACE
def detecte_coordonnees_combinaison(grille, x, y, etape):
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
    etape : int
        Correspond au nombre de fois qu'on a déjà enlevé des combinaisons (utilisé par l'interface)

    Returns
    -------
    bonbons_combinaison: list
        La liste des cases faisant partie d'une combinaison
    """

    combinaison = []
    bonbons_combinaison = []
    voisins = detecte_adjacents(grille, x, y, grille[y][x])
    # check si il y a une combinaison autours du bonbon
    if detecte_combinaison_centree(voisins, x, y):
        effacer_pion(grille, x, y, etape)
        combinaison += voisins
        bonbons_combinaison += voisins
        bonbons_combinaison += [(x, y)]

        # on regarde chaque voisin, on ajoute tous les bonbons adjacents du même type pour chaque voisin et on enlève le bonbon
        while len(combinaison) != 0:
            case = combinaison.pop()
            if grille[case[1]][case[0]] != 0:
                type = grille[case[1]][case[0]]
                effacer_pion(grille, case[0], case[1], etape)
                combinaison += detecte_adjacents(grille,
                                                 case[0], case[1], type)
                bonbons_combinaison += detecte_adjacents(
                    grille, case[0], case[1], type)
    return bonbons_combinaison


def detecte_toutes_combinaisons(grille, etape):
    """
    Detecte l'ensemble des combinaisons présentes sur la grille

    Parameters
    ----------
    grille : list
        Correspond à notre liste2D de base.
    etape : int
        Correspond au nombre de fois qu'on a déjà enlevé des combinaisons (utilisé par l'interface)

    Returns
    -------
    total : list
        La liste des cases au total faisant partie d'une combinaison
    """

    total = []
    # pour chaque bonbon de la grille, on regarde si il y a une combinaison
    for x in range(len(grille)):
        for y in range(len(grille)):
            if grille[y][x] != 0:
                total += detecte_coordonnees_combinaison(grille, x, y, etape)
    return total


def remplissage(grille, x, y, etape):
    """
    Permet de remplir les cases vides avec de nouveau pions avec les coordonnées (x,y) de la case vide.

    Parameters
    ----------
    grille : list
        Grille de jeu.
    x : int
        Coordonnée en x (abscisse) du pion à remplir.
    y : int
        Coordonnée en y (ordonné) du pion à remplir.
    etape : int
        Correspond au nombre de fois qu'on a déjà enlevé des combinaisons (utilisé par l'interface)
    """

    grille[y][x] = random.randint(1, 6)
    interface.apparition(x, y, grille[y][x], etape)


def descente(grille, x, y, etape):
    """
    Permet de faire descendre un pion au plus bas possible en fonction de ses coordonnées (x,y).

    Parameters
    ----------
    grille : list
        Grille de jeu.
    x : int
        Coordonnée en x (abscisse) du pion à descendre.
    y : int
        Coordonnée en y (ordonné) du pion à descendre.
    etape : int
        Correspond au nombre de fois qu'on a déjà enlevé des combinaisons (utilisé par l'interface)
    """

    t = grille[y][x]
    ybas = y
    # on regarde si il y a un espace en-dessous du bonbon
    for i in range(y, len(grille)):
        if grille[i][x] == 0:
            ybas = i

    # on descend si il y avait des espaces
    if ybas != y:
        grille[ybas][x], grille[y][x] = grille[y][x], 0
    interface.descente(x, y, x, ybas, t, etape)


def effacer_pion(grille, x, y, etape):
    """
    Permet d'effacer un pion de coordonnée (x,y).

    Parameters
    ----------
    grille : list
        Grille de jeu.
    x : int
        Coordonnée en x (abscisse) du pion à effacer.
    y : int
        Coordonnée en y (ordonné) du pion à effacer.
    etape : int
        Correspond au nombre de fois qu'on a déjà enlevé des combinaisons (utilisé par l'interface)
    """

    interface.disparition(x, y, grille[y][x], etape)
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

    # on regarde pour chaque bonbon si une combinaison est possible
    for i in range(len(grille)):
        for j in range(len(grille)):
            if fin:
                fin = not detecte_diagonale(grille, i, j)
    return fin


def detecte_diagonale(grille, x, y):
    """
    Permet de vérifier si une combinaison est possible

    Parameters
    ----------
    grille : list
        Grille de jeu.
    x : int
        Coordonnée en x (abscisse) du pion à remplir.
    y : int
        Coordonnée en y (ordonné) du pion à remplir.

    Returns
    -------
    detecte : bool
        renvoie True si une combinaison est toujours possible False sinon.
    """

    detecte = False
    voisins = detecte_voisins(grille, x, y)

    # combinaison impossible si il y a qu'un seul voisin ou aucun voisin
    if len(voisins) > 1:
        # cas 1 : (1 : bonbon du même type, 0 : bonbon autre)
        # 1 0 0      0 0 0
        # 0 1 0 (ou) 1 1 0 (ou) ...
        # 0 1 0      0 0 1
        for voisin in voisins:
            if (voisin[0] + 2, voisin[1]) in voisins or (voisin[0], voisin[1] + 2) in voisins:
                detecte = True

        # cas 2 : (1 : bonbon du même type, 0 : bonbon autre)
        # 1 0 0      0 0 0
        # 0 1 0 (ou) 0 1 0 (ou) ...
        # 1 0 0      1 0 1
        if not (detecte):
            for voisin in voisins:
                if (voisin[0] + 2, voisin[1] - 1) in voisins or (voisin[0] + 2, voisin[1] + 1) in voisins or (
                        voisin[0] - 1, voisin[1] + 2) in voisins or (voisin[0] + 1, voisin[1] + 2) in voisins:
                    detecte = True
    return detecte


def enleve_combinaisons(grille):
    """
    Permet d'enlever toutes les combinaisons de la grille.

    Parameters
    ----------
    grille : list
        Grille de jeu.

    Returns
    -------
    int
        Le score correspondant aux combinaisons enlevées
    """

    # on enleve les combinaisons, on descend les bonbons et on remplit les espaces vides jusqu'à ce qu'il n'y ait plus de combinaisons

    etape = 0
    bonbons_combinaison = detecte_toutes_combinaisons(grille, etape)
    total = bonbons_combinaison

    for j in range(len(grille)-1, -1, -1):
        for i in range(len(grille)):
            descente(grille, i, j, etape)

    for i in range(len(grille)):
        for j in range(len(grille)):
            if grille[j][i] == 0:
                remplissage(grille, i, j, etape)

    while len(bonbons_combinaison) != 0:
        etape += 1
        for j in range(len(grille)-1, -1, -1):
            for i in range(len(grille)):
                descente(grille, i, j, etape)

        for i in range(len(grille)):
            for j in range(len(grille)):
                if grille[j][i] == 0:
                    remplissage(grille, i, j, etape)

        bonbons_combinaison = detecte_toutes_combinaisons(grille, etape)
        total += bonbons_combinaison
    return incrementer_score(len(total))


def incrementer_score(nb_pion_detruit):
    """
    Permet d'incrémenter le score du montant de points gagné en fonction du combo.

    Parameters
    ----------
    nb_pion_detruit : int
        Correspond au nombre de pions détruit lors du dernier échange.

    Returns
    -------
    score : int
        Valeur incrementée du score du joueur.
    """

    # on ajoute 100 à chaque pion en plus de la combinaison de 3
    score = 0
    if nb_pion_detruit != 0:
        score = 100 * (nb_pion_detruit - 2)
    return score


def affichage_terminal(grille):
    for i in grille:
        print(*i, end="\n")


if "__main__" == __name__:
    # PYGAME INIT NE PAS EVALUER
    pygame.init()
    clock = pygame.time.Clock()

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

    rectangle = pygame.Rect(0, 0, dimension[0], dimension[1])

    run = True
    dragging = False
    ori_x, ori_y = -1, -1
    pos = (-1, -1)

    screen, clock, font, title_screen = interface.init()

    interface.music()

    run = interface.start(screen)

    interface.reset()
    ### FIN PYGAME INIT

    test_detecte_coordonnees_combinaison()

    # on crée le score et la grille
    score = int()
    grille = creer_grille(10)

    # tant qu'il y a des combinaisons possibles et que l'interface est pas fermée
    while not arret_du_jeu(grille) and run:
        clock.tick(0)

        for event in pygame.event.get():
            # interface fermée
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                run = False

            # (pour le drag and drop des bonbons)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and not interface.anim:
                    pos = mouse_x, mouse_y = event.pos
                    dimensions = screen.get_rect()
                    m = min(dimensions.width, dimensions.height)
                    min_x, min_y = (dimensions.width - m) / \
                        2, (dimensions.height - m) / 2
                    if mouse_x >= min_x and mouse_x <= min_x + m and mouse_y >= min_y and mouse_y <= min_y + m:
                        w = m / len(grille)
                        ori_x, ori_y = (
                            mouse_x - min_x) // w, (mouse_y - min_y) // w
                        dragging = True

            # (pour le drag and drop des bonbons) + echange des bonbons
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    mouse_x, mouse_y = event.pos
                    dimensions = screen.get_rect()
                    m = min(dimensions.width, dimensions.height)
                    min_x, min_y = (dimensions.width - m) / \
                        2, (dimensions.height - m) / 2
                    w = m / len(grille)
                    new_x, new_y = (
                        mouse_x - min_x) // w, (mouse_y - min_y) // w

                    # si on drop le bonbons dans une case adjacentes à celle de départ
                    if new_x == ori_x and abs(new_y - ori_y) == 1 or new_y == ori_y and abs(new_x - ori_x) == 1:
                        echange(grille, int(ori_x), int(
                            ori_y), int(new_x), int(new_y))
                        score += enleve_combinaisons(grille)

                    dragging = False
                    ori_x, ori_y = -1, -1
                    pos = (-1, -1)

            # (pour le drag and drop des bonbons)
            elif event.type == pygame.MOUSEMOTION:
                if dragging:
                    pos = event.pos

        if run:
            interface.affichage(screen, score, clock, font, title_screen.copy(
            ), grille, screen.get_rect(), pos, ori_x, ori_y)
            pygame.display.update()

    interface.afficher_score(screen, score)
