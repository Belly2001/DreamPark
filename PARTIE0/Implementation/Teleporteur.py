# Teleporteur.py
class Teleporteur:
    """
    Cette classe représente le service technique de déplacement des véhicules.

    Dans DreamPark, le téléporteur simule :
    - le fait de garer physiquement un véhicule sur une place,
    - ou de le retirer pour le rendre au client.
    """

    def __init__(self, idTeleporteur="TP-001"):
        """Initialise un téléporteur avec un identifiant."""
        pass

    def getIdTeleporteur(self):
        """Retourne l’identifiant du téléporteur."""
        pass

    def teleporterVersPlace(self, voiture, place):
        """
        Assigne logiquement un véhicule à une place.

        Retour
        ------
        str : message d’action (simulation).
        """
        pass

    def retirerDeLaPlace(self, place):
        """
        Retire logiquement un véhicule d’une place.

        Retour
        ------
        str : message d’action (simulation).
        """
        pass

    def __repr__(self):
        """Représentation textuelle du téléporteur."""
        pass
