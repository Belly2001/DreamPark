class Abonnement:
    """
    Représente un abonnement souscrit par un client du parking DreamPark.

    Un abonnement détermine le type de service auquel le client a accès
    (STANDARD ou PREMIUM), son tarif, ainsi que l’activation éventuelle du
    pack garage, qui permet d’accéder à des services supplémentaires.

    Attributs
    ---------
    libelle : str
        Type d’abonnement (ex. : "STANDARD", "PREMIUM").
    prix : float
        Prix associé à cet abonnement.
    estPackgar : bool
        Indique si le pack garage est activé pour cet abonnement.
    """

    def __init__(self, libelle, prix, estPackgar):
        """
        Initialise un nouvel abonnement.

        Parameters
        ----------
        libelle : str
            Libellé de l’abonnement (STANDARD ou PREMIUM).
        prix : float
            Prix de l’abonnement.
        estPackgar : bool
            Indique si l'abonnement inclut le pack garage.
        """
        self.libelle = libelle
        self.prix = prix
        self.estPackgar = estPackgar

    # ----- Getters -----

    def getLibelle(self):
        """Retourne le libellé de l’abonnement."""
        return self.libelle

    def getPrix(self):
        """Retourne le prix associé à l’abonnement."""
        return self.prix

    def getEstPackgar(self):
        """Indique si le pack garage est activé."""
        return self.estPackgar

    # ----- Méthodes -----

    def resilier(self):
        """
        Résilie l’abonnement.

        Notes
        -----
        La résiliation désactive le pack garage associé.
        Le client reste néanmoins responsable de la gestion de son contrat
        ou de son statut, selon la logique définie dans la classe Client.
        """
        self.estPackgar = False

    def __repr__(self):
        """Représentation textuelle de l’abonnement (utile pour le débogage)."""
        return (
            f"<Abonnement libelle={self.libelle}, "
            f"prix={self.prix}, "
            f"packGarage={self.estPackgar}>"
        )
