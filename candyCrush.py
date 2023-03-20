#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# groupe 4
# def couleurs
# def direction
# remplissage sans nouvelle combinaison et debut du jeu
# verifier bordure

import matplotlib.pyplot as plt
import random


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


def echange(grille, x, y, direction):
    """
    Permet d'échanger deux bonbons dans la grille

    Parameters
    ----------
    grille : list
        Correspond à notre liste 2D.
    x : int
        Correspond à la coordonnée le long d'une ligne
    y : int
        Correspond à la coordonnée le long d'une colonne
    direction : str
        Correspond à une direction (haut,bas,gauche,droite) pour lequel on souhaite faire un echange.

    Returns
    -------
    affichage : Grille avec les différentes modifications

    """
    return


def detecte_coordonnees_combinaison(grille, x, y):
    """
    Renvoie une liste contenant les coordonnées de tous les bonbons
    appartenant à la combinaison du bonbon (i, j).

    Parameters
    ----------
    grille : list
        Correspond à notre liste2D de base.
    i : int
        Correspond à la coordonnée le long d'une ligne du bonbon qu'on veut étudier.
    j : int
        Correspond à la coordonnée le long d'une colonne du bonbon qu'on veut étudier.
    Returns
    -------
    affichage : Renvoie une liste de coordonnées
    """
    return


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

    pions : list
        liste de deux pions dont on veut verifier si la combinaison est encore possible.

    Returns
    -------
    booleen : bool
        renvoie True si un combinaison est toujours possible False sinon.
    """
    return booleen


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


def main():
    grille = creer_grille(int(input("taille de la grille")))
    affichage_terminal(grille)
    input("Quelle bonbon voulez-vous échanger ?")


grille = creer_grille(5)
while True:
    affichage_grille(grille, 4)
