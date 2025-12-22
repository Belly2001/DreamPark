class Statistiques:
    """
    Gestion des statistiques du parking sans base de données.
    """

    def __init__(self):
        self.placements_termines = []

    def enregistrer_sortie(self, placement, montant):
        """
        Enregistre un placement terminé.
        """
        self.placements_termines.append({
            "immatriculation": placement.getVoiture().getImmatriculation(),
            "duree": placement.dureeHeures(),
            "montant": montant
        })

    def nombre_voitures(self):
        return len(self.placements_termines)

    def chiffre_affaires(self):
        return sum(p["montant"] for p in self.placements_termines)

    def duree_moyenne(self):
        if not self.placements_termines:
            return 0
        return sum(p["duree"] for p in self.placements_termines) / len(self.placements_termines)
