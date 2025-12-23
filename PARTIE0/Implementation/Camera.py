# Camera.py
class Camera:
    """
    Cette classe représente une caméra installée à un accès du parking.

    Rôle fonctionnel :
    - lire l’immatriculation,
    - éventuellement mesurer des dimensions du véhicule (longueur/hauteur).
    """

    def __init__(self, idCamera, zone=None):
        """Initialise une caméra avec identifiant et zone optionnelle."""
        pass

    def getIdCamera(self):
        """Retourne l’identifiant de la caméra."""
        pass

    def getZone(self):
        """Retourne la zone surveillée (ou None)."""
        pass

    def capturerPlaque(self, voiture):
        """
        Lit la plaque du véhicule.

        Retour
        ------
        str : immatriculation lue.
        """
        pass

    def capturerMesuresVehicule(self, voiture):
        """
        Récupère des mesures simples du véhicule.

        Retour
        ------
        dict : informations de dimensions (selon votre modèle).
        """
        pass

    def __repr__(self):
        """Représentation textuelle de la caméra."""
        pass
