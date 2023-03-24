#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# groupe 4
# def couleurs
# def direction
# remplissage sans nouvelle combinaison et debut du jeu
# verifier bordure
# fix les fonctions donnée au début

import matplotlib.pyplot as plt
import random

MAX_COULEURS = 4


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


def creer_grille(taille):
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
            liste2D[i].append(random.randint(0, 3))
    return liste2D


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
    type_bonbon = grille[y][x]
    for i in range(x - 1, x + 2):
        for j in range(y - 1, y + 2):
            if i != x and j != y and grille[j][i] == type_bonbon:
                voisins.append((i, j))
    return voisins


def detecte_coordonnees_combinaison(grille, x, y):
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
    combinaison = []
    if x != 0 and x != len(grille) - 1 and y != 0 and x != len(grille) - 1:
        voisins = detecte_voisins(grille, x, y)
        if (x - 1, y) in voisins and (x + 1, y) in voisins:
            combinaison.append((x - 1, y))
            combinaison.append((x + 1, y))
        elif (x, y - 1) in voisins and (x, y + 1) in voisins:
            combinaison.append((x, y - 1))
            combinaison.append((x, y + 1))
    return combinaison


def detecte_toutes_combinaisons(grille):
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
    coord_combinaisons = []
    liste_combinaisons = []
    for x in range(len(grille)):
        for y in range(len(grille)):
            if (x, y) not in coord_combinaisons:
                combi_detectee = detecte_coordonnees_combinaison(grille, x, y)
                if len(combi_detectee) != 0:
                    coord_combinaisons += combi_detectee
                    liste_combinaisons.append(combi_detectee)
    return liste_combinaisons


def test_detecte_coordonnes_combinaise():
    """
    Test la fonction detecte_coordonnees_combinaison(grille, i, j).
    Pour chaque cas de test, affiche True si le test passe, False sinon

    Returns
    -------
    affichage : Renvoie une liste de coordonnées
    """
    return


def remplissage(grille, x, y):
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


def descente(grille, x, y):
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
    for i in range(y - 1, -1):
        if grille[i][x] == 0:
            ybas = i
    grille[ybas][x], grille[y][x] = grille[y][x], 0


def effacer_pion(grille, x, y):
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
        for j in range(len(grille[0])):
            if i != len(grille) - 1:
                fin = not (
                        grille[i][j] == grille[i + 1][j]
                        and detecte_diagonale(grille, [(i, j), (i + 1, j)])
                )
            if j != len(grille[0]) - 1 and fin:
                fin = not (
                        grille[i][j] == grille[i][j + 1]
                        and detecte_diagonale(grille, [(i, j), (i, j + 1)])
                )
    return fin


def detecte_diagonale(grille, pions):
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
        renvoie True si un combinaison est toujours possible False sinon.
    """
    detecte = False
    i = 0
    x_align = True if pions[0][0] == pions[1][0] else False
    order = 1 if ((pions[0][0] > pions[1][0]) if x_align else (pions[0][1] > pions[1][1])) else -1
    while i < 2 and i != -1:
        voisins = detecte_voisins(grille, pions[i][1], pions[i][0])
        xp = pions[i][0]
        yp = pions[i][1]
        if x_align:
            if ((xp + 1, yp + (order * (-1 if i else 1))) in voisins
                    or (xp - 1, yp + (order * (-1 if i else 1))) in voisins
                    or (xp + 2 * (
                            order * (-1 if i else 1) >= 0 and xp + 2 * (order * (-1 if i else 1) < len(grille)) and (
                            grille[yp][xp + 2 * (order * (-1 if i else 1))] == grille[yp][xp])))):
                detecte = True
                i = -1
        else:
            if ((pions[i][0] + 1, pions[i][1] + (order * (-1 if i else 1))) in voisins
                    or (pions[i][0] - 1, pions[i][1] + (order * (-1 if i else 1))) in voisins
                    or (yp + 2 * (
                            order * (-1 if i else 1) >= 0 and yp + 2 * (order * (-1 if i else 1) < len(grille)) and (
                            grille[yp + 2 * (order * (-1 if i else 1))][xp] == grille[yp][xp])))):
                detecte = True
                i = -1
    return detecte


def incrementer_score(score, nb_pion_detruit):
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
    return score + 100 * (nb_pion_detruit - 2)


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


# TODO
if "__main__" == __name__:
    score = int()
    grille = creer_grille(int(input("taille de la grille : ")))
    while not arret_du_jeu(grille): # TODO : fix la fonction arret du jeu (boucle infini)
        affichage_terminal(grille)
        x1 = int(input("Quelle bonbon voulez-vous échanger ?\nCoordonnée en x : "))
        y1 = int(input("\nCoordonnée en y : "))
        x2 = int(input("\navec quel bonbon ?\nCoordonnée en x : "))
        y2 = int(input("Coordonnée en y : "))
        echange(grille, x1, y1, x2, y2)
        voisins = detecte_coordonnees_combinaison(grille, x1,
                                                  y1)  # TODO : trier les voisins du plus haut vers le plus bas
        if len(voisins) >= 2:
            for i in range(len(voisins)):
                effacer_pion(grille, voisins[i][0], voisins[i][1])
                if voisins[i][1] != 0:
                    descente(grille, voisins[i][0], voisins[i - 1][1])
                remplissage(grille, voisins[i][0], 0)
    print(f"la partie est terminée vous avez {score} points !")
