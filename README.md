# L'Évasion du Donjon

Projet de Romain FLEURIEL(A) et Colette GBETOKPE(B) - TD13-16 Structures de données & Algorithmique, EIGSI

## Le jeu

L'objectif du jeu est de permettre à un héros au choix de trouver et d'atteindre la sortie d'un labyrinthe dans lequel se trouve différent type de mondtre qu'il doit affronter ainsi que des potions qu'il peut boire pour restaurer ses points de vie ou ses point de mana si c'est un mage.

## Installation

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Lancer le jeu

    python main.py

## Commandes

z (nord), q (ouest), s (sud), d (est), x (quitter)

## Organisation du code

agent.py -> sert au mode 3 et 4 pour trouver le chemin le plus court et/ou le plus sur vers la sortie
archer.py -> définis les particularité de la classe archer (nombre de flèche, dextérité, etc)
guerrier.py -> définis les particularité de la classe guerrier (armure)
magicien.py -> définis les particularité de la classe magicien (mana, boule de feu, etc)
jeu.py -> determine les principales actions en jeu (le combat et les déplacements)
labyrinthe.py -> principalement des fonctions qui donne des donnés sur le labyrinthe (ou est le départ, qu'est ce qu'il y a dans chaque case) mais aussi des fonction pour afficher le labyrinthe dans le terminal et savoir on l'on peut se déplacer
main.py -> permet de choisir comment on joue (quel héros, quel mode, quel labyrinthe, etc)
monstre.py -> détermine les caractéristique des différent monstre (pv, dégats, etc)
noeud.py -> indispensable a la création des chemins, chaque case (excepté la case départ) à un parent et un enfant
personnage.py -> classe mère de laquelle hérite magicien archer et guerrier, elle définit les attribut commun à ces classes (pv, nom, etc)

## Répartition du travail
 50/50