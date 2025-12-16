class PanneauAffichage:
    """
    Panneau d'information du parking.

    Attributs
    ---------
    idPanneau : str
        Identifiant du panneau.
    nom : str | None
        Nom lisible (optionnel).
    """

    def __init__(self, idPanneau, nom=None):
        self.idPanneau = idPanneau
        self.nom = nom

    # ----- Getters -----

    def getIdPanneau(self):
        """Retourne l'identifiant du panneau."""
        return self.idPanneau

    def getNom(self):
        """Retourne le nom du panneau (ou None)."""
        return self.nom

    # ----- Méthodes -----

    def afficherPlacesDisponibles(self, parking):
        """
        Construit un message indiquant le nombre de places libres.

        Supposé : parking.compterPlacesDisponibles() existe.
        """
        nb = parking.compterPlacesDisponibles()
        return f"Places disponibles : {nb}"

    def afficherTarifs(self, parking):
        """
        Construit un message indiquant le tarif horaire.

        Supposé : parking.getTarifHoraire() existe.
        """
        return f"Tarif horaire : {parking.getTarifHoraire():.2f} €/h"

    def afficherMessage(self, message):
        """Retourne un message formaté comme s'il était affiché."""
        return f"[PANNEAU {self.idPanneau}] {message}"

    def __repr__(self):
        return f"<PanneauAffichage id={self.idPanneau}, nom={self.nom}>"
