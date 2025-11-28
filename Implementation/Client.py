from .Voiture import Voiture


class Client:
    """
    Représente un client du parking DreamPark.

    Un client peut posséder plusieurs véhicules, souscrire différents types
    d’abonnements et accéder à divers services selon son statut (abonné standard
    ou PREMIUM). Le client est également associé à un historique d’utilisation
    des services.

    Attributs
    ---------
    nom : str
        Nom du client.
    adresse : str
        Adresse postale du client.
    estAbonne : bool
        Indique si le client possède un abonnement actif.
    estSuperAbonne : bool
        Indique si le client bénéficie d’un abonnement PREMIUM.
    nbFrequentation : int
        Nombre total d’utilisations des services du parking.
    voitures : list[Voiture]
        Liste des véhicules appartenant au client.
    abonnement : Abonnement | None
        Abonnement actuellement associé au client (None si non abonné).
    """

    def __init__(self, nom, adresse):
        """
        Initialise un nouveau client du parking.

        Parameters
        ----------
        nom : str
            Nom du client.
        adresse : str
            Adresse du client.
        """
        self.nom = nom
        self.adresse = adresse
        self.estAbonne = False
        self.estSuperAbonne = False
        self.nbFrequentation = 0
        self.voitures = []
        self.abonnement = None

    # ----- Getters -----

    def getNom(self):
        """Retourne le nom du client."""
        return self.nom

    def getAdresse(self):
        """Retourne l’adresse du client."""
        return self.adresse

    def getEstAbonne(self):
        """Indique si le client possède un abonnement actif."""
        return self.estAbonne

    def getEstSuperAbonne(self):
        """Indique si le client possède un abonnement PREMIUM."""
        return self.estSuperAbonne

    def getNbFrequentation(self):
        """Retourne le nombre d’utilisations des services par le client."""
        return self.nbFrequentation

    def getVoitures(self):
        """Retourne la liste des voitures appartenant au client."""
        return self.voitures

    def getAbonnement(self):
        """Retourne l’abonnement actif du client (ou None s’il n’est pas abonné)."""
        return self.abonnement

    # ----- Setters -----

    def setNom(self, nouvN):
        """
        Modifie le nom du client.

        Parameters
        ----------
        nouvN : str
            Nouveau nom du client.
        """
        self.nom = nouvN

    def setAdresse(self, nouvA):
        """
        Modifie l’adresse du client.

        Parameters
        ----------
        nouvA : str
            Nouvelle adresse du client.
        """
        self.adresse = nouvA

    # ----- Méthodes fonctionnelles -----

    def sAbonner(self, ab):
        """
        Associe un abonnement au client.

        Met à jour le statut d’abonné et, le cas échéant, celui de PREMIUM
        selon le type d’abonnement fourni.

        Parameters
        ----------
        ab : Abonnement
            L’abonnement à attribuer au client.
        """
        self.abonnement = ab
        self.estAbonne = True

        if ab.getType() == "PREMIUM":
            self.estSuperAbonne = True

    def seDesabonner(self):
        """
        Résilie l’abonnement du client.

        Réinitialise les statuts d’abonné et de PREMIUM. Si un abonnement
        était actif, sa méthode interne de résiliation est appelée.
        """
        if self.abonnement:
            self.abonnement.resilier()

        self.estAbonne = False
        self.estSuperAbonne = False
        self.abonnement = None

    def nouvelleVoiture(self, imma, hautV, longV):
        """
        Ajoute une nouvelle voiture à la liste du client.

        Parameters
        ----------
        imma : str
            Immatriculation de la voiture.
        hautV : float
            Hauteur du véhicule.
        longV : float
            Longueur du véhicule.

        Returns
        -------
        Voiture
            La voiture nouvellement créée.
        """
        voiture = Voiture(imma, hautV, longV)
        self.voitures.append(voiture)
        return voiture

    def demanderMaintenance(self, immatriculation):
        """
        Demande un service de maintenance pour un véhicule.

        Ce service est réservé uniquement aux clients PREMIUM.

        Parameters
        ----------
        immatriculation : str
            Immatriculation du véhicule concerné.

        Returns
        -------
        bool
            True si la demande est acceptée (client PREMIUM),
            False sinon.
        """
        if self.estSuperAbonne:
            print(f"Maintenance demandée pour {immatriculation}")
            return True

        print("Service réservé aux abonnés PREMIUM")
        return False

    def demanderLivraison(self, immatriculation, dateLiv, heure, adresseLiv):
        """
        Demande un service de livraison de véhicule.

        Service réservé aux clients PREMIUM.

        Parameters
        ----------
        immatriculation : str
            Immatriculation du véhicule.
        dateLiv : str
            Date souhaitée pour la livraison.
        heure : str
            Heure souhaitée pour la livraison.
        adresseLiv : str
            Adresse de destination.

        Returns
        -------
        bool
            True si la demande est acceptée (client PREMIUM),
            False sinon.
        """
        if self.estSuperAbonne:
            print(f"Livraison programmée pour {immatriculation}")
            return True

        print("Service réservé aux abonnés PREMIUM")
        return False

    def demanderEntretien(self, immatriculation):
        """
        Demande un service d’entretien pour un véhicule.

        Alias de la méthode demanderMaintenance.
        Service réservé aux abonnés PREMIUM.

        Parameters
        ----------
        immatriculation : str
            Immatriculation du véhicule concerné.

        Returns
        -------
        bool
            True si la demande est acceptée,
            False sinon.
        """
        return self.demanderMaintenance(immatriculation)

    def incrementerFrequentation(self):
        """
        Incrémente le compteur de fréquentation du client.

        Appelée à chaque utilisation des services du parking.
        """
        self.nbFrequentation += 1

    def __repr__(self):
        """Représentation textuelle détaillée du client (utile au débogage)."""
        return (
            f"<Client nom={self.nom}, "
            f"adresse={self.adresse}, "
            f"abonne={self.estAbonne}, "
            f"premium={self.estSuperAbonne}, "
            f"voitures={len(self.voitures)}>"
        )
