from datetime import datetime

class BorneTicket:
    """
    Borne de ticket/paiement à l'entrée/sortie.

    Attributs
    ---------
    idBorne : str
        Identifiant de la borne.
    enService : bool
        True si la borne est opérationnelle.
    """

    def __init__(self, idBorne, enService=True):
        self.idBorne = idBorne
        self.enService = enService

    # ----- Getters -----

    def getIdBorne(self):
        """Retourne l'identifiant de la borne."""
        return self.idBorne

    def getEnService(self):
        """Indique si la borne est opérationnelle."""
        return self.enService

    # ----- Méthodes -----

    def delivrerTicket(self, client):
        """
        Génère un identifiant de ticket simple.

        Retour
        ------
        str : identifiant de ticket
        Supposé : client.idClient existe.
        """
        horodatage = datetime.now().strftime("%Y%m%d%H%M%S")
        return f"T-{self.idBorne}-{client.idClient}-{horodatage}"

    def imprimerTicket(self, ticketId):
        """Retourne un message comme si le ticket était imprimé."""
        return f"Ticket imprimé : {ticketId}"

    def proposerPaiement(self, montant):
        """
        Simule un paiement sur la borne.

        Retour
        ------
        str : message de résultat
        """
        if not self.enService:
            return "Borne hors service"
        return f"Paiement accepté : {float(montant):.2f} €"

    def __repr__(self):
        return f"<BorneTicket id={self.idBorne}, enService={self.enService}>"
