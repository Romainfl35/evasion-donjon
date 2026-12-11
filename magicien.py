from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana_max: int) -> None:
        self.nom = nom
        self.pv = pv
        self.mana_max = mana_max
        self.mana = self.mana_max
        

    def get_mana(self) -> int:
        self.mana = self.mana_max
        pass

    def attaquer(self) -> int:
        if self.mana >= 5:
            print("Boule de feu")
            self.mana -= 5
            return 12
        else:
            print("Coup de bâton")
            return 2
        

    def boire_potion(self) -> None:
        self.mana = self.mana_max

    def __str__(self) -> str:
        return(f"{self.nom} à {self.pv} et [{self.mana}/{self.mana_max}]")
