class ConsoleView:
    def afficher_titre(self):
        print("\n=== DREAMPARK – SYSTÈME DE PARKING ===")

    def afficher_menu(self):
        print("\n1. Entrer une voiture")
        print("2. Reprendre une voiture")
        print("3. Afficher les statistiques")
        print("4. Quitter")

    def demander_choix(self):
        return input("Votre choix (1-4) : ")

    def demander_infos_voiture(self):
        imma = input("Immatriculation : ")
        longueur = float(input("Longueur : "))
        hauteur = float(input("Hauteur : "))
        return imma, longueur, hauteur

    def demander_ticket(self):
        return input("Entrez votre ticket (ex: T-1-23 ou 1) : ")

    def afficher_message(self, message):
        print(message)

    def afficher_ticket(self, ticket):
        print(f"→ Ticket délivré : {ticket.idTicket}")

    def afficher_restitution(self, voiture, montant):
        print(f"→ Voiture restituée : {voiture.immatriculation}")
        print(f"→ Montant à payer : {montant:.2f} €")

    def afficher_statistiques(self, nb, ca, duree):
        print("\n=== STATISTIQUES ===")
        print("Nombre de voitures :", nb)
        print("Chiffre d'affaires :", ca)
        print("Durée moyenne :", duree)

    def afficher_erreur(self, message):
        print("❌ Erreur :", message)
