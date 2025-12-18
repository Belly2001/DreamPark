from datetime import datetime

class Voiture:
    """
    Représente une voiture entrant ou sortant du parking.

    Une voiture est identifiée par son immatriculation et possède des
    caractéristiques physiques (hauteur, longueur) permettant de vérifier
    la compatibilité avec les places disponibles.

    Attributs
    ---------
    immatriculation : str
        Numéro d'immatriculation unique du véhicule.
    hauteur : float | int
        Hauteur de la voiture, utilisée pour le contrôle des places adaptées.
    longueur : float | int
        Longueur de la voiture, utilisée pour le contrôle des places adaptées.
    estDansParking : bool
        Indique si la voiture est actuellement présente dans le parking.
    """

    def __init__(self, immatriculation, hauteur, longueur):
        """
        Initialise une nouvelle voiture.

        Parameters
        ----------
        immatriculation : str
            Immatriculation du véhicule.
        hauteur : float | int
            Hauteur du véhicule.
        longueur : float | int
            Longueur du véhicule.
        """
        self.immatriculation = immatriculation
        self.hauteur = hauteur
        self.longueur = longueur
        self.estDansParking = False   # Valeur par défaut : la voiture n’est pas encore garée

    # ----- Getters -----

    def getImmatriculation(self):
        """Retourne l'immatriculation de la voiture."""
        return self.immatriculation
    
    def getHauteur(self):
        """Retourne la hauteur de la voiture."""
        return self.hauteur
    
    def getLongueur(self):
        """Retourne la longueur de la voiture."""
        return self.longueur
    
    def getEstDansParking(self):
        """Indique si la voiture est actuellement dans le parking."""
        return self.estDansParking

    def __repr__(self):
        """Représentation textuelle du véhicule (utile pour le débogage)."""
        return (
            f"<Voiture immatriculation={self.immatriculation}, "
            f"hauteur={self.hauteur}, longueur={self.longueur}, "
            f"estDansParking={self.estDansParking}>"
        )
