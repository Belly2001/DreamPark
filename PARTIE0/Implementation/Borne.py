# BorneTicket.py
class BorneTicket:
    """
    Cette classe représente une borne à l’entrée/sortie du parking.

    Rôle fonctionnel :
    - délivrer un ticket à l’entrée,
    - permettre le paiement à la sortie,
    - éventuellement imprimer ou afficher des informations.
    """

    def __init__(self, idBorne, enService=True):
        """
        Initialise une borne avec un identifiant et un état de fonctionnement.
        """
        pass

    def getIdBorne(self):
        """Retourne l’identifiant de la borne."""
        pass

    def getEnService(self):
        """Indique si la borne est opérationnelle."""
        pass

    def delivrerTicket(self, client):
        """
        Délivre un ticket d’entrée.

        Fonctionnellement, le ticket sert à :
        - identifier la place/placement,
        - autoriser la récupération du véhicule à la sortie.

        Retour
        ------
        Ticket ou str : selon votre modèle de ticket.
        """
        pass

    def imprimerTicket(self, ticket):
        """
        Imprime (ou simule l’impression) d’un ticket.

        Retour
        ------
        str : message d’impression.
        """
        pass

    def proposerPaiement(self, montant, modePaiement=None):
        """
        Propose un paiement pour un montant donné.

        Si la borne est hors service, la méthode doit renvoyer une information d’échec.
        """
        pass

    def __repr__(self):
        """Représentation textuelle de la borne."""
        pass
