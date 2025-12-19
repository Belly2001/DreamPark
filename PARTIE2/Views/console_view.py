class ConsoleView:
    """
    Vue console du système de parking DreamPark.

    Cette classe gère uniquement l’interaction avec l’utilisateur
    via le terminal (entrées et sorties).
    """

    def afficher_message(self, message):
        print(message)

    def demander_numero_place(self):
        """
        Demande à l’utilisateur le numéro de la place associé à son ticket.
        """
        return int(input("Entrez le numéro de la place : "))

    def afficher_restitution(self, voiture, montant):
        """
        Affiche les informations lors de la restitution du véhicule.
        """
        print("Véhicule restitué :", voiture)
        print(f"Montant à payer : {montant:.2f} €")

    def afficher_erreur(self, message):
        """
        Affiche un message d’erreur.
        """
        print("Erreur :", message)
