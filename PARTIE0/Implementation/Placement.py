from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Place import Place
    from Voiture import Voiture

class Placement:
    """
    Cette classe représente l’occupation d’une place par une voiture dans
    le parking DreamPark. Un placement associe trois éléments :
    - une voiture,
    - une place,
    - une période durant laquelle la voiture est garée.

    Un placement permet donc de suivre :
    - si la voiture est encore dans le parking,
    - la durée d’occupation,
    - la relation entre une voiture et sa place.
    """

    def __init__(self, voiture, place, dateDebut):
        """
        Constructeur de la classe Placement.

        Cette méthode initialise un placement en enregistrant :
        - la voiture concernée,
        - la place occupée,
        - la date et l’heure d’entrée dans le parking.

        Le placement est initialement actif, ce qui signifie que la voiture
        est encore stationnée dans le parking. La date de fin n’est pas encore
        définie à ce stade.
        """
        pass

    # ----- Getters -----

    def getVoiture(self):
        """
        Retourne la voiture associée au placement.

        Cette méthode est utile pour connaître quel véhicule est garé
        sur une place donnée, par exemple pour la désoccupation ou la facturation.
        """
        pass

    def getPlace(self):
        """
        Retourne la place où la voiture est garée.

        Cela permet de récupérer les informations de localisation ou les
        dimensions de la place si nécessaire.
        """
        pass

    def getDateDebut(self):
        """
        Retourne la date et l’heure du début du placement.

        Cette information permet notamment de calculer la durée totale
        de stationnement pour une facturation ultérieure.
        """
        pass

    def getDateFin(self):
        """
        Retourne la date et l’heure de fin du placement.

        Si la méthode renvoie None, cela signifie que la voiture
        est encore garée et que le placement n’est pas terminé.
        """
        pass

    def getEstEnCours(self):
        """
        Indique si le placement est toujours actif.

        Un placement actif correspond à une voiture encore présente
        dans le parking. La valeur devient False lors du départ du véhicule.
        """
        pass

    # ----- Méthodes -----

    def partirPlace(self, dF):
        """
        Termine le placement en ajoutant une date de sortie.

        Cette méthode met à jour :
        - la date de fin d’occupation,
        - le statut du placement (désormais terminé).

        Elle ne libère pas directement la place : cette responsabilité
        est généralement assurée par la classe Parking, qui coordonne
        l’ensemble des opérations.
        """
        pass

    def __repr__(self):
        """
        Fournit une représentation textuelle du placement.

        Cette représentation inclut :
        - la voiture concernée,
        - la place occupée,
        - les dates d’entrée et sortie,
        - l’état (en cours ou terminé).

        Elle est principalement utilisée pour le débogage ou le suivi
        interne de l’état du parking.
        """
        pass
