# Entretien.py
from Service import Service

class Entretien(Service):
    """
    Cette classe représente un service d’entretien.

    Rôle fonctionnel :
    - spécialiser Service en ajoutant la notion de type d’entretien
      (ex : nettoyage, vidange, contrôle, etc.).
    """

    def __init__(self, date_demande, date_service=None, rapport=None, type_entretien=None):
        """Initialise un entretien (spécialisation d’un service)."""
        pass

    def effectuerEntretien(self):
        """
        Marque l’entretien comme effectué (fonctionnellement : mise à jour du rapport/statut).
        """
        pass

    def gettypeEntretien(self):
        """Retourne le type d’entretien."""
        pass

    def settypeEntretien(self, type_entretien):
        """Modifie le type d’entretien."""
        pass

    def __repr__(self):
        """Représentation textuelle de l’entretien."""
        pass
