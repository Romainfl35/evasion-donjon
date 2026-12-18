import os

from colorama import Fore, Style, just_fix_windows_console

just_fix_windows_console()   # pour que les couleurs marchent dans le terminal Windows

# Les symboles de la carte
MUR = "#"
VIDE = "."
DEPART = "H"
SORTIE = "S"
POTION = "P"

# touche -> (nom de la direction, déplacement en ligne, déplacement en colonne)
DIRECTIONS: dict[str, tuple[str, int, int]] = {
    "z": ("nord", -1, 0),
    "s": ("sud", 1, 0),
    "q": ("ouest", 0, -1),
    "d": ("est", 0, 1),
}


class Labyrinthe:
    """Une grille de caractères lue dans un fichier texte (voir le dossier niveaux/).
    Une position est un tuple (ligne, colonne) ; la case en haut à gauche est (0, 0)."""

    def __init__(self, chemin_fichier: str) -> None:
        # chemin pris depuis le dossier de ce fichier : marche même si Python est lancé ailleurs
        chemin_fichier = os.path.join(os.path.dirname(os.path.abspath(__file__)), chemin_fichier)
        self._grille: list[list[str]] = []
        with open(chemin_fichier, encoding="utf-8") as fichier:
            for ligne in fichier:
                if ligne.strip() != "":                          # on ignore les lignes vides
                    self._grille.append(list(ligne.rstrip("\n")))  # une ligne = une liste de caractères
        self._depart: tuple[int, int] = (0, 0)
        # À COMPLÉTER : chercher la case DEPART ("H") dans la grille, mémoriser sa position
        # dans self._depart, et la remplacer par un couloir (VIDE)
        for i in range(len(self._grille)):
            for j in range(len(self._grille[i])):
                if self._grille[i][j] == DEPART:
                    self._depart = (i, j)
                    self._grille[i][j] = "."

    def get_depart(self) -> tuple[int, int]:
        return self._depart

    def get_case(self, l: int, c: int) -> str:
        if l >= len(self._grille) or l < 0 or c < 0 or c >= len(self._grille[0]) or l < 0 or c < 0:
            return "#"
        else :
            return self._grille[l][c]

    def vider_case(self, l: int, c: int) -> None:
        if self.get_case(l, c) != "#":
            self._grille[l][c] = "."

    def decrire(self, position: tuple[int, int]) -> None:
        """Vue du héros, qui ne voit que immédiatement autour de sa case. Exemple d'affichage :
        Les passages possibles sont : nord, sud."""
        directions_possibles = []
        if self.get_case(position[0]-1, position[1]) != "#":
            directions_possibles.append("nord")
        if self.get_case(position[0]+1, position[1]) != "#":
            directions_possibles.append("sud")
        if self.get_case(position[0], position[1]-1) != "#":
            directions_possibles.append("ouest")
        if self.get_case(position[0], position[1]+1) != "#":
            directions_possibles.append("est")

    def afficher(self, position_heros: tuple[int, int]) -> None:
        """Vue du héros, en mode lumière : affichage de toute la carte, en couleur (héros @ en vert, monstres en rouge...)."""
        # À COMPLÉTER. Exemple d'utilisation de colorama :
        #     print(Fore.RED + "G" + Style.RESET_ALL)       # G en rouge, puis retour à la normale
        # Astuce : construire chaque ligne dans une chaîne de caractères (str), puis l'afficher avec print.
        for i in range(len(self._grille)):
            for j in range(len(self._grille[i])):
                if (i, j) == position_heros:
                    print(Fore.GREEN + "@" + Style.RESET_ALL, end="")
                elif self._grille[i][j] == "G" or self._grille[i][j] == "K" or self._grille[i][j] == "D":
                    print(Fore.RED + self._grille[i][j] + Style.RESET_ALL, end="")
                elif self._grille[i][j] == POTION:
                    print(Fore.BLUE + self._grille[i][j] + Style.RESET_ALL, end="")
                else:
                    print(self._grille[i][j], end="")
            print()

    # ---------------- Jalon 2 ----------------

    def voisins(self, position: tuple[int, int]) -> list[tuple[int, int]]:
        """Les cases voisines (nord, sud, ouest, est) qui ne sont pas des murs."""
        # À COMPLÉTER au jalon 2
        
        voisins: list[tuple[int, int]] = []
        ligne = position[0]
        colonne = position[1]

        if self.get_case(ligne - 1, colonne) != MUR:
            voisins.append((ligne - 1, colonne))
        if self.get_case(ligne + 1, colonne) != MUR:
            voisins.append((ligne + 1, colonne))
        if self.get_case(ligne, colonne - 1) != MUR:
            voisins.append((ligne, colonne - 1))
        if self.get_case(ligne, colonne + 1) != MUR:
            voisins.append((ligne, colonne + 1))

        return voisins

        pass


with open("niveaux/niveau1.txt", encoding="utf-8") as fichier:
    for ligne in fichier:
        liste_car = list(ligne.rstrip("\n")) # chaque ligne devient une liste de caractères
        print(liste_car)

print(Fore.RED + "G" + Style.RESET_ALL) # G en rouge, puis retour à la normale