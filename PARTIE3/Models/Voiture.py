class Voiture:
    """
    Représente un véhicule entrant ou sortant du parking DreamPark.
    """

    def __init__(self, immatriculation, hauteur, longueur):
        self.immatriculation = immatriculation
        self.hauteur = hauteur
        self.longueur = longueur
        self.estDansParking = False

    # ----- Getters -----

    def getImmatriculation(self):
        return self.immatriculation

    def getHauteur(self):
        return self.hauteur

    def getLongueur(self):
        return self.longueur

    def getEstDansParking(self):
        return self.estDansParking

    # ----- Méthodes métier -----

    def entrerParking(self):
        self.estDansParking = True

    def sortirParking(self):
        self.estDansParking = False

    def __repr__(self):
        etat = "dans le parking" if self.estDansParking else "hors du parking"
        return (
            f"Voiture(immatriculation={self.immatriculation}, "
            f"hauteur={self.hauteur}, longueur={self.longueur}, etat={etat})"
        )
