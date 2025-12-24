class Statistiques:
    """
    Gestion des statistiques du parking sans base de données.
    (Compatible avec tes classes PARTIE1: Placement/Voiture sans getters.)
    """

    def __init__(self):
        self.placements_termines = []

    def enregistrer_sortie(self, placement, montant):
        """
        Enregistre un placement terminé (placement != None).
        """
        if placement is None:
            raise Exception("Placement manquant pour les statistiques")

        if placement.dateFin is None:
            raise Exception("Le placement n'est pas terminé (dateFin manquante)")

        duree = (placement.dateFin - placement.dateDebut).total_seconds() / 3600

        self.placements_termines.append({
            "immatriculation": placement.voiture.immatriculation,
            "duree": duree,
            "montant": float(montant)
        })

    def nombre_voitures(self):
        return len(self.placements_termines)

    def chiffre_affaires(self):
        return sum(p["montant"] for p in self.placements_termines)

    def duree_moyenne(self):
        if not self.placements_termines:
            return 0
        return sum(p["duree"] for p in self.placements_termines) / len(self.placements_termines)
