# Service.py
class Service:
    """
    Cette classe représente un service associé à un véhicule.

    Exemples :
    - entretien,
    - maintenance,
    - livraison.

    Rôle fonctionnel :
    - mémoriser les informations minimales d’un service demandé/réalisé :
      date de demande, date de réalisation (optionnelle), rapport.
    """

    def __init__(self, date_demande, date_service=None, rapport=None):
        """Initialise un service avec ses informations de base."""
        pass

    def get_date_demande(self):
        """Retourne la date de demande du service."""
        pass

    def get_date_service(self):
        """Retourne la date de réalisation (ou prévue) du service."""
        pass

    def get_rapport(self):
        """Retourne le rapport associé."""
        pass

    def set_date_demande(self, date_demande):
        """Modifie la date de demande."""
        pass

    def set_date_service(self, date_service):
        """Modifie la date de réalisation."""
        pass

    def set_rapport(self, rapport):
        """Modifie le rapport associé."""
        pass

    def __repr__(self):
        """Représentation textuelle du service."""
        pass
