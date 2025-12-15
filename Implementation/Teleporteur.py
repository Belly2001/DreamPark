class Teleporteur:
    """
    Service technique qui assigne ou retire une voiture d'une place.

    Attributs
    ---------
    idTeleporteur : str
        Identifiant du téléporteur.
    """

    def __init__(self, idTeleporteur="TP-001"):
        """
        Initialise un téléporteur.

        Parameters
        ----------
        idTeleporteur : str
            Identifiant du téléporteur.
        """
        self.idTeleporteur = idTeleporteur

    # ----- Getters -----

    def getIdTeleporteur(self):
        """Retourne l'identifiant du téléporteur."""
        return self.idTeleporteur

    # ----- Méthodes -----

    def teleporterVersPlace(self, voiture, place):
        """
        Associe logiquement la voiture à la place (simulation).

        Supposé :
        - voiture.immatriculation existe
        - place.getNumero() existe

        Retour
        ------
        str : message d'action
        """
        plaque = voiture.immatriculation
        numero = place.getNumero()
        return f"[{self.idTeleporteur}] Voiture '{plaque}' assignée à la place {numero}"

    def retirerDeLaPlace(self, place):
        """
        Simule le retrait d'un véhicule d'une place.

        Supposé :
        - place.getNumero() existe

        Retour
        ------
        str : message d'action
        """
        numero = place.getNumero()
        return f"[{self.idTeleporteur}] Véhicule retiré de la place {numero}"

    def __repr__(self):
        return f"<Teleporteur id={self.idTeleporteur}>"
