class Ticket:
    """
    Représente un ticket de parking associé à une place.
    """

    def __init__(self, idTicket, numeroPlace):
        self.idTicket = idTicket
        self.numeroPlace = numeroPlace

    # ----- Getters -----

    def getIdTicket(self):
        return self.idTicket

    def getNumeroPlace(self):
        return self.numeroPlace

    def __repr__(self):
        return f"Ticket(idTicket={self.idTicket}, numeroPlace={self.numeroPlace})"
