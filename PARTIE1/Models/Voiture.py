class Voiture:
    def __init__(self, immatriculation, longueur, hauteur):
        self.immatriculation = immatriculation
        self.longueur = longueur
        self.hauteur = hauteur
        self.estDansParking = False

    def entrerParking(self):
        self.estDansParking = True

    def sortirParking(self):
        self.estDansParking = False