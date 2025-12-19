from Models.Ticket import Ticket
from Use_Cases.Reprendre_Voiture import reprendre_voiture


class ConsoleController:
    """
    Contrôleur console.

    Cette classe fait le lien entre la vue console et les use cases.
    Elle ne contient aucune logique métier.
    """

    def __init__(self, view):
        self.view = view

    def reprendre_voiture(self):
        """
        Déclenche le use case 'Reprendre la voiture' via l’interface console.
        """
        try:
            numero_place = self.view.demander_numero_place()
            ticket = Ticket("T-CONSOLE", numero_place)

            voiture, montant = reprendre_voiture(ticket)

            self.view.afficher_restitution(voiture, montant)

        except Exception as e:
            self.view.afficher_erreur(str(e))
