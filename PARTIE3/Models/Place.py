class Place:
    """
    Représente une place de stationnement dans le parking DreamPark.
    """

    def __init__(self, numero, niveau, longueur, hauteur):
        self.numero = numero
        self.niveau = niveau
        self.longueurMax = longueur
        self.hauteurMax = hauteur
        self.estLibre = True
        self.placement = None

    # ----- Getters -----

    def getNumero(self):
        return self.numero

    def getNiveau(self):
        return self.niveau

    def getLongueurMax(self):
        return self.longueurMax

    def getHauteurMax(self):
        return self.hauteurMax

    def getEstlibre(self):
        return self.estLibre

    def getPlacement(self):
        return self.placement

    # ----- Méthodes métier -----

    def addPlacement(self, placement):
        if not self.estLibre:
            raise Exception("La place est déjà occupée")
        self.placement = placement
        self.estLibre = False

    def liberer(self):
        self.placement = None
        self.estLibre = True

    def estOccupee(self):
        return not self.estLibre

    def __repr__(self):
        etat = "libre" if self.estLibre else "occupée"
        return (
            f"Place(numero={self.numero}, niveau={self.niveau}, "
            f"longueurMax={self.longueurMax}, hauteurMax={self.hauteurMax}, "
            f"etat={etat})"
        )
