class ConsoleView:
    """
    Vue console pour le use case : Se garer.
    """

    def afficher_message(self, message):
        print(message)

    def demander_infos_voiture(self):
        imma = input("Immatriculation : ")
        longueur = float(input("Longueur du véhicule : "))
        hauteur = float(input("Hauteur du véhicule : "))
        return imma, longueur, hauteur

    def afficher_ticket(self, ticket):
        print("Ticket délivré :", ticket.idTicket)

    def afficher_erreur(self, message):
        print("Erreur :", message)