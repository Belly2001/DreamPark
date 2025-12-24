from PARTIE1.Models.Voiture import Voiture
from PARTIE1.Models.Ticket import Ticket

from PARTIE1.Use_Cases.SeGarer import se_garer
from PARTIE2.Use_Cases.Reprendre_Voiture import reprendre_voiture
from PARTIE3.Models.Statistiques import Statistiques


class ConsoleController:
    def __init__(self, parking, view):
        self.parking = parking
        self.view = view
        self.stats = Statistiques()

    def entrer_voiture(self):
        try:
            imma, longueur, hauteur = self.view.demander_infos_voiture()
            voiture = Voiture(imma, longueur, hauteur)

            self.view.afficher_message("→ Recherche d'une place...")
            ticket = se_garer(self.parking, voiture)

            self.view.afficher_ticket(ticket)

        except Exception as e:
            self.view.afficher_erreur(str(e))

    def sortir_voiture(self):
        try:
            ticket_str = self.view.demander_ticket()

            # Ticket complet ou numéro seul
            if "-" in ticket_str:
                parts = ticket_str.split("-")
                if len(parts) < 3:
                    raise Exception("Ticket invalide")
                numero_place = int(parts[1])
            else:
                numero_place = int(ticket_str)

            ticket = Ticket(ticket_str, numero_place)

            voiture, montant, placement_termine = reprendre_voiture(self.parking, ticket)

            # ✅ Maintenant on passe un placement réel (pas None)
            self.stats.enregistrer_sortie(placement_termine, montant)

            self.view.afficher_restitution(voiture, montant)

        except Exception as e:
            self.view.afficher_erreur(str(e))

    def afficher_statistiques(self):
        self.view.afficher_statistiques(
            self.stats.nombre_voitures(),
            self.stats.chiffre_affaires(),
            self.stats.duree_moyenne()
        )
