"""Les règles du jeu, communes au joueur humain (jalon 1) et à l'agent (jalon 2)."""
import time

from personnage import Personnage
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, MUR, POTION


def combat(heros: Personnage, monstre: Personnage) -> bool:
    """Combat automatique au tour par tour : le héros frappe, puis le monstre riposte
    s'il est encore vivant, jusqu'à ce que l'un des deux meure. On affiche chaque coup.
    Retourne True si le héros a gagné.
    Pour un Guerrier, affichez le calcul de l'armure, par exemple :
        Gobelin inflige 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> Conan (39/40 PV)
    (isinstance(heros, Guerrier) dit si le héros est un Guerrier ; get_armure() donne son armure)."""
    print(f"*** {heros} affronte {monstre} ! ***")
    while(heros.est_vivant() and monstre.est_vivant()):
        print(f"{heros.nom} attaque")
        monstre.subir_degats(heros.attaquer())
        print(f"{monstre.nom} attaque")
        if isinstance(heros, Guerrier):
            print(f"{monstre.nom} inflige {monstre.attaquer()} dégâts - {heros.get_armure()} bloqués par l'armure = {monstre.attaquer() - heros.get_armure()} PV perdus -> {heros.nom} ({heros.pv}/{heros.pv_max} PV)")
            heros.subir_degats(monstre.attaquer()-heros.get_armure())
        heros.subir_degats(monstre.attaquer())
        if not heros.est_vivant():
            print(f"{heros.nom} est mort !")
            return False    
        if not monstre.est_vivant():
            print(f"{monstre.nom} est mort !")
            return True



def entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int]) -> bool:
    """Le héros veut entrer dans la case `position`. Applique les règles et retourne True
    s'il est entré dans la case :
    - mur : afficher « Aïe, un mur ! », il n'entre pas ;
    - monstre (symbole dans BESTIAIRE => créer le montre) : combat ; s'il gagne, la case est vidée et il entre ;
    - potion : il la boit, la case est vidée, il entre ;
    - sinon (couloir, sortie) : il entre."""
    case = labyrinthe.get_case(position[0], position[1])
    if case == "#":
        print("Aïe, un mur !")
        return False
    elif case == "G" or case == "K" or case == "D":
        monstre = creer_monstre(case)
        if combat(heros, monstre):
            labyrinthe.vider_case(position[0], position[1])
            return True
        else:
            return False
    elif case == POTION:
        heros.boire_potion()
        labyrinthe.vider_case(position[0], position[1])
        return True
    else:
        return True
