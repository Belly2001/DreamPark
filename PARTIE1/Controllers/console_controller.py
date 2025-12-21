from Models.Voiture import Voiture
from Use_Cases.SeGarer import se_garer


class ConsoleController:
    """
    Contrôleur console pour le use case : Se garer.
    """

    def _init_(self, view):
        self.view = view

    def se_garer(self):
        try:
            self.view.afficher_message("→ Nouvelle voiture détectée")

            imma, longueur, hauteur = self.view.demander_infos_voiture()
            voiture = Voiture(imma, longueur, hauteur)

            self.view.afficher_message("→ Recherche d’une place compatible...")
            ticket = se_garer(voiture)

            self.view.afficher_message("→ Place attribuée")
            self.view.afficher_ticket(ticket)

        except Exception as e:
            self.view.afficher_erreur(str(e))