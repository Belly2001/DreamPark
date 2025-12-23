# PanneauAffichage.py
class PanneauAffichage:
    """
    Cette classe représente un panneau d’information du parking.

    Rôle fonctionnel :
    - afficher le nombre de places disponibles,
    - afficher les tarifs,
    - afficher des messages au client.
    """

    def __init__(self, idPanneau, nom=None):
        """Initialise un panneau avec un identifiant et un nom optionnel."""
        pass

    def getIdPanneau(self):
        """Retourne l’identifiant du panneau."""
        pass

    def getNom(self):
        """Retourne le nom du panneau (ou None)."""
        pass

    def afficherPlacesDisponibles(self, parking):
        """
        Affiche le nombre de places libres à partir des informations du parking.

        Retour
        ------
        str : message d’affichage.
        """
        pass

    def afficherTarifs(self, parking):
        """
        Affiche les tarifs en vigueur du parking.

        Retour
        ------
        str : message d’affichage.
        """
        pass

    def afficherMessage(self, message):
        """
        Affiche un message libre.

        Retour
        ------
        str : message formaté.
        """
        pass

    def __repr__(self):
        """Représentation textuelle du panneau."""
        pass
