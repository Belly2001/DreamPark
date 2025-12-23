# Livraison.py
from Service import Service

class Livraison(Service):
    """
    Cette classe représente un service de livraison de véhicule.

    Rôle fonctionnel :
    - associer une livraison à un voiturier,
    - marquer la livraison comme effectuée,
    - conserver un rapport.
    """

    def __init__(self, date_demande, date_service=None, rapport=None, voiturier=None):
        """Initialise une livraison (spécialisation d’un service)."""
        pass

    def effectuerLivraison(self, voiturier=None):
        """
        Réalise la livraison.

        Si un voiturier est fourni, il devient le voiturier responsable.
        Si aucun voiturier n’est défini, la livraison ne peut pas être réalisée.
        """
        pass

    def getvoiturier(self):
        """Retourne le voiturier associé à la livraison."""
        pass

    def setvoiturier(self, voiturier):
        """Modifie le voiturier associé."""
        pass

    def __repr__(self):
        """Représentation textuelle de la livraison."""
        pass
