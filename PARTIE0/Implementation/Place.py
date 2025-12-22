from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Placement import Placement

class Place:
    """
    Cette classe représente une place de stationnement dans le parking DreamPark.
    Chaque place est caractérisée par un numéro unique, un niveau (étage), des
    dimensions maximales (hauteur et longueur), et un état (libre ou occupée).
    Elle peut être associée à un placement lorsqu’une voiture occupe la place.
    """

    def __init__(self, numero, niveau, longueur, hauteur):
        """
        Constructeur de la place.

        Cette méthode initialise une place en définissant :
        - son numéro unique,
        - son niveau dans le parking,
        - les dimensions maximales que peut accepter un véhicule,
        - son état initial (libre),
        - l’absence de placement associé.

        Elle sert à configurer les caractéristiques statiques de la place
        et à la rendre prête à être occupée.
        """
        pass

    # ----- Getters -----

    def getNumero(self):
        """
        Retourne le numéro de la place.

        Cette information est essentielle pour identifier une place de manière
        unique dans le parking et pour y accéder lors des opérations.
        """
        pass

    def getNiveau(self):
        """
        Retourne le niveau où se situe la place.

        Le niveau permet de répartir les places sur plusieurs étages et facilite
        leur organisation et leur affichage.
        """
        pass

    def getLongueur(self):
        """
        Retourne la longueur maximale acceptée pour cette place.

        Cette valeur est utilisée pour vérifier si un véhicule peut être garé
        en fonction de ses dimensions.
        """
        pass

    def getHauteur(self):
        """
        Retourne la hauteur maximale autorisée pour cette place.

        Comme pour la longueur, ce paramètre permet de s’assurer que le véhicule
        peut être stationné sans contrainte physique.
        """
        pass

    def getEstlibre(self):
        """
        Indique si la place est actuellement libre.

        Cette méthode permet de déterminer si un véhicule peut être garé
        sur cette place ou non.
        """
        pass

    def getPlacement(self):
        """
        Retourne le placement associé à la place.

        Si la place est libre, cette méthode retourne None.
        Si elle est occupée, elle renvoie le placement associé,
        ce qui permet de connaître la voiture stationnée.
        """
        pass

    # ----- Méthodes -----

    def addPlacement(self, p):
        """
        Associe un placement à la place.

        Cette méthode permet de marquer la place comme occupée en lui assignant
        un objet Placement. Elle vérifie uniquement que la place est libre avant
        l’affectation.

        Le rôle principal de cette méthode est :
        - d’enregistrer qu’une voiture occupe la place,
        - de mettre à jour l’état de disponibilité.

        La validité du placement (compatibilité dimensionnelle, choix de place)
        est gérée par le composant supérieur, généralement la classe Parking.
        """
        pass

    def __repr__(self):
        """
        Retourne une représentation textuelle simplifiée de la place.

        Cette méthode est utile pour le débogage ou l’affichage technique.
        Elle affiche :
        - le numéro,
        - le niveau,
        - les dimensions maximales,
        - l’état (libre ou occupée).

        Cela permet de vérifier rapidement l’état interne d’une place.
        """
        pass
