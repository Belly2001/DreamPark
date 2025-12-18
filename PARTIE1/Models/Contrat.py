from .Client import Client
from .Abonnement import Abonnement

class Contrat:
    """
    Représente un contrat liant un client à un abonnement du parking DreamPark.

    Un contrat indique la période de validité d’un abonnement ainsi que son état
    (actif ou rompu). Il permet également d’accéder aux informations associées au
    client et à l’abonnement souscrit.

    Attributs
    ---------
    dateDebut : str
        Date à laquelle débute le contrat.
    dateFin : str
        Date prévue de fin du contrat.
    estEnCours : bool
        Indique si le contrat est toujours actif.
    client : Client
        Le client ayant souscrit au contrat.
    abonnement : Abonnement
        L’abonnement associé à ce contrat.
    """

    def __init__(self, dateDebut, dateFin, client, abonnement):
        """
        Initialise un contrat entre un client et un abonnement.

        Parameters
        ----------
        dateDebut : str
            Date de début du contrat.
        dateFin : str
            Date de fin prévue du contrat.
        client : Client
            Client à l’origine de la souscription.
        abonnement : Abonnement
            Abonnement choisi par le client.
        """
        self.dateDebut = dateDebut
        self.dateFin = dateFin
        self.estEnCours = True
        self.client = client
        self.abonnement = abonnement

    # ----- Getters -----

    def getDateDebut(self):
        """Retourne la date de début du contrat."""
        return self.dateDebut

    def getDateFin(self):
        """Retourne la date prévue de fin du contrat."""
        return self.dateFin

    def getEstEnCours(self):
        """Indique si le contrat est actuellement actif."""
        return self.estEnCours

    def getClient(self):
        """Retourne le client associé à ce contrat."""
        return self.client

    def getLibelle(self):
        """Retourne le libellé de l’abonnement lié à ce contrat."""
        return self.abonnement.libelle

    # ----- Setters -----

    def setDateFin(self, dateFin):
        """
        Modifie la date de fin du contrat.

        Parameters
        ----------
        dateFin : str
            Nouvelle date prévue de fin.
        """
        self.dateFin = dateFin

    def setClient(self, client):
        """
        Modifie le client associé au contrat.

        Parameters
        ----------
        client : Client
            Nouveau client lié à ce contrat.
        """
        self.client = client

    # ----- Méthodes -----

    def rompreContrat(self):
        """
        Rompt le contrat en cours.

        Notes
        -----
        La rupture du contrat désactive celui-ci, mais n’efface pas les données
        associées. L'abonnement devient simplement inactif.
        """
        self.estEnCours = False

    def __str__(self):
        """Représentation textuelle simplifiée du contrat."""
        statut = "en cours" if self.estEnCours else "rompu"
        return f"Contrat {self.abonnement.libelle} ({self.dateDebut} - {self.dateFin}) : {statut}"

    def __repr__(self):
        """Représentation textuelle détaillée (utile pour le débogage)."""
        return (
            f"<Contrat client={self.client.getNom()}, "
            f"abonnement={self.abonnement.libelle}, "
            f"debut={self.dateDebut}, "
            f"fin={self.dateFin}, "
            f"actif={self.estEnCours}>"
        )
