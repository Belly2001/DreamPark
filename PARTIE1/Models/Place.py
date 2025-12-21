class Place:
    def __init__(self, numero, longueur, hauteur):
        self.numero = numero
        self.longueurMax = longueur
        self.hauteurMax = hauteur
        self.estLibre = True
        self.placement = None

    def estOccupee(self):
        return not self.estLibre

    def peutAccueillir(self, voiture):
        return voiture.longueur <= self.longueurMax and voiture.hauteur <= self.hauteurMax

    def addPlacement(self, placement):
        if not self.estLibre:
            raise Exception("Place déjà occupée")
        self.placement = placement
        self.estLibre = False

    def liberer(self):
        self.placement = None
        self.estLibre = True