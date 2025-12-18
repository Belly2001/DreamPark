from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Placement import Placement

class Place:
    """
    Représente une place de stationnement dans le parking DreamPark.

    Une place possède des dimensions physiques (hauteur, longueur) ainsi qu’un
    numéro d’identification et un niveau. Elle peut être libre ou occupée par un
    placement actif (association voiture-place).

    Attributs
    ---------
    numero : int
        Numéro unique identifiant la place.
    niveau : int
        Niveau du parking où se situe la place.
    longueur : float
        Longueur maximale acceptée pour un véhicule.
    hauteur : float
        Hauteur maximale acceptée pour un véhicule.
    estLibre : bool
        Indique si la place est disponible.
    placement : Placement | None
        Le placement actuellement associé à cette place (None si libre).
    """

    def __init__(self, numero, niveau, longueur, hauteur):
        """
        Initialise une nouvelle place dans le parking.

        Parameters
        ----------
        numero : int
            Numéro unique de la place.
        niveau : int
            Niveau où se trouve la place.
        longueur : float
            Longueur maximale du véhicule accepté.
        hauteur : float
            Hauteur maximale du véhicule accepté.
        """
        self.numero = numero
        self.niveau = niveau
        self.longueur = longueur
        self.hauteur = hauteur
        self.estLibre = True
        self.placement = None

    # ----- Getters -----

    def getNumero(self):
        """Retourne le numéro de la place."""
        return self.numero

    def getNiveau(self):
        """Retourne le niveau du parking où se situe la place."""
        return self.niveau

    def getLongueur(self):
        """Retourne la longueur maximale autorisée pour cette place."""
        return self.longueur

    def getHauteur(self):
        """Retourne la hauteur maximale autorisée pour cette place."""
        return self.hauteur

    def getEstlibre(self):
        """Indique si la place est actuellement libre."""
        return self.estLibre

    def getPlacement(self):
        """Retourne le placement associé à cette place (ou None si elle est libre)."""
        return self.placement

    # ----- Méthodes -----

    def addPlacement(self, p):
        """
        Associe un placement à cette place.

        Parameters
        ----------
        p : Placement
            Le placement à enregistrer sur cette place.

        Returns
        -------
        bool
            True si le placement a été ajouté,
            False si la place est déjà occupée.

        Notes
        -----
        Cette méthode ne fait qu’affecter le placement. La logique de vérification
        (dimensions du véhicule, compatibilité…) peut être gérée par un composant
        supérieur (ex : gestionnaire Parking).
        """
        if not self.estLibre:
            print("Erreur : la place est déjà occupée")
            return False

        self.placement = p
        self.estLibre = False
        return True

    def __repr__(self):
        """Représentation textuelle simplifiée de la place (utile au débogage)."""
        statut = "libre" if self.estLibre else "occupée"
        return (
            f"<Place numero={self.numero}, niveau={self.niveau}, "
            f"longueur={self.longueur}, hauteur={self.hauteur}, "
            f"statut={statut}>"
        )
