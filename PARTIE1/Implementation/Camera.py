class Camera:
    """
    Caméra installée à un accès du parking.

    Attributs
    ---------
    idCamera : str
        Identifiant de la caméra.
    zone : str | None
        Zone surveillée (ex. "ACCES_NORD"), optionnelle.
    """

    def __init__(self, idCamera, zone=None):
        self.idCamera = idCamera
        self.zone = zone

    # ----- Getters -----

    def getIdCamera(self):
        """Retourne l'identifiant de la caméra."""
        return self.idCamera

    def getZone(self):
        """Retourne la zone surveillée (ou None)."""
        return self.zone

    # ----- Méthodes -----

    def capturerPlaque(self, voiture):
        """
        Retourne la plaque d'immatriculation lue sur la voiture.
        Supposé : voiture.immatriculation existe.
        """
        return voiture.immatriculation

    def capturerMesuresVehicule(self, voiture):
        """
        Retourne des mesures simples du véhicule.

        Retour
        ------
        dict : {'hauteur': float, 'longueur': float}
        Supposé : voiture.hauteur et voiture.longueur existent.
        """
        return {
            "hauteur": voiture.hauteur,
            "longueur": voiture.longueur
        }

    def __repr__(self):
        return f"<Camera id={self.idCamera}, zone={self.zone}>"
