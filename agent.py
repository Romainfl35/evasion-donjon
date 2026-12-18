"""JALON 2 : un agent qui connaît toute la carte et joue tout seul (toujours un Guerrier)."""
import math
import time

from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, POTION, SORTIE
from jeu import entrer_case
from noeud import Noeud


class Agent:
    def __init__(self, heros: Guerrier, labyrinthe: Labyrinthe) -> None:
        self._heros: Guerrier = heros
        self._labyrinthe: Labyrinthe = labyrinthe

    def construire_arbre(self) -> Noeud:
        """Construit l'arbre des chemins, niveau par niveau, à partir du départ (la racine).
        Chaque case n'apparaît qu'UNE fois dans l'arbre (voir le pseudo-code dans le sujet).
        Étape 6 : les cases dont le symbole est dans `eviter` sont traitées comme des murs."""
        racine = Noeud(self._labyrinthe.get_depart())
        deja_dans_arbre: list[tuple[int, int]] = [racine.get_position()]
        file: list[Noeud] = [racine]          # la file du TD9-10 : enfiler = append, défiler = pop(0)
        while len(file) > 0:
            noeud = file.pop(0)                # défiler
            position = noeud.get_position()
            for voisin in self._labyrinthe.voisins(position):
                if voisin not in deja_dans_arbre:
                    deja_dans_arbre.append(voisin)
                    enfant = Noeud(voisin, noeud)
                    noeud.ajouter_enfant(enfant)
                    file.append(enfant)        # enfiler
        return racine

    def chercher_sortie(self, racine: Noeud) -> Noeud | None:
        """Parcours en largeur de l'arbre, comme affichage_largeur() au TD9-10, mais au lieu d'afficher
        chaque nœud, on s'arrête au premier nœud qui est sur la SORTIE et on le retourne.
        None si la sortie n'est pas dans l'arbre."""
        file: list[Noeud] = [racine]
        while len(file) > 0:
            noeud = file.pop(0)
            position = noeud.get_position()
            if self._labyrinthe.get_case(position[0], position[1]) == SORTIE:
                return noeud
            for enfant in noeud.get_enfants():
                file.append(enfant)
        return None

    def plus_court_chemin(self, a_eviter: list[tuple[int, int]] = [[-1, -1]]) -> list[tuple[int, int]]:
        """Construit l'arbre, cherche le nœud de la sortie, puis remonte de parent en parent
        jusqu'à la racine. Retourne la liste des positions, du départ à la sortie ([] si pas de chemin)."""
        noeud = self.chercher_sortie(self.construire_arbre())
        if noeud is None:
            return []
        chemin: list[tuple[int, int]] = []
        while (noeud is not None) and (noeud.get_position() not in a_eviter):
            chemin.insert(0, noeud.get_position())
            noeud = noeud.get_parent()
        return chemin


    def chemin_sur(self, chemin: list[tuple[int, int]]) -> None:
        for position in chemin:
            if not self._heros.est_vivant():
                self._heros._pv = self._heros.get_pv_max()
                chemin = self.plus_court_chemin(a_eviter=[chemin])
            elif self._labyrinthe.get_case(position[0], position[1]) == SORTIE:
                return chemin
            else:
                entrer_case(self._heros, self._labyrinthe, position)


    def suivre(self, chemin: list[tuple[int, int]], pause: float = 0.2) -> None:
        """Joue le chemin pour de vrai, case par case, avec entrer_case() (les mêmes règles que le joueur),
        en affichant toute la carte à chaque pas (time.sleep(pause) pour avoir le temps de voir).
        S'arrête si le héros meurt ou atteint la sortie."""
        for position in chemin:
            if not self._heros.est_vivant():
                print("GAME OVER.")
                return
            elif self._labyrinthe.get_case(position[0], position[1]) == SORTIE:
                print("VICTOIRE !")
                return
            else:
                self._labyrinthe.afficher(position)
                print(self._heros)
                time.sleep(pause)
                entrer_case(self._heros, self._labyrinthe, position)

    # ---------------- Étape 6 : le chemin sûr ----------------

    def pertes_au_pire(self, symbole: str) -> int:
        """PV perdus par le guerrier contre ce monstre si le monstre frappe toujours au maximum.
        Le guerrier frappe en premier : il lui faut tours = math.ceil(pv_du_monstre / force) coups,
        donc le monstre riposte (tours - 1) fois, de (degats_max - armure) à chaque fois (jamais négatif).
        Exemple : contre un Dragon -> 35."""
        monstre = creer_monstre(symbole)
        nombre_de_tours = math.ceil(monstre.get_pv() / self._heros.get_force())
        degats_par_tour = monstre.get_degats_max() - self._heros.get_armure()
        perte_au_pire = (nombre_de_tours -1) * degats_par_tour
        return perte_au_pire
        
    def pv_au_pire(self, chemin: list[tuple[int, int]]) -> int:
        """PV restants à la sortie si on suit ce chemin « au pire » :
        un monstre enlève ses pertes au pire, une potion rend 15 PV (sans dépasser le maximum).
        Retourne 0 si le guerrier meurt en route."""
        pv = self._heros.get_pv()
        for position in chemin:
            case = self._labyrinthe.get_case(position[0], position[1])
            if case == "G" or case == "K" or case == "D":
                pv -= self.pertes_au_pire(case)
            elif case == POTION:
                pv = min(pv + 15, self._heros.get_pv_max())
            if pv <= 0:
                pv = 0
        return pv
