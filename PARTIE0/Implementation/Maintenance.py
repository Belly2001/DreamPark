# Maintenance.py
from Service import Service

class Maintenance(Service):
    """
    Cette classe représente un service de maintenance.

    Rôle fonctionnel :
    - spécialiser Service en ajoutant le type de maintenance
      (réparation, révision, contrôle, etc.).
    """

    def __init__(self, date_demande, date_service=None, rapport=None, type_maintenance=None):
        """Initialise une maintenance (spécialisation d’un service)."""
        pass

    def effectuerMaintenance(self):
        """Marque la maintenance comme effectuée (mise à jour du rapport/statut)."""
        pass

    def gettypeMaintenance(self):
        """Retourne le type de maintenance."""
        pass

    def settypeMaintenance(self, type_maintenance):
        """Modifie le type de maintenance."""
        pass

    def __repr__(self):
        """Représentation textuelle de la maintenance."""
        pass
