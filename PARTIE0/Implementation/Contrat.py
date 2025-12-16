from .Client import Client
from .Abonnement import Abonnement

class Contrat:
    """
    Cette classe représente un contrat liant un client à un abonnement dans
    le système DreamPark. Un contrat précise la durée de validité de l’abonnement,
    son état (actif ou rompu), et donne accès aux informations relatives au
    client et à l’abonnement souscrit.
    """

    def __init__(self, dateDebut, dateFin, client, abonnement):
        """
        Constructeur du contrat.

        Cette méthode initialise un contrat en lui associant :
        - une date de début,
        - une date de fin prévue,
        - le client ayant souscrit à l’offre,
        - l’abonnement choisi.

        Le contrat est automatiquement créé comme étant "en cours". Il formalise
        la relation entre un client et l’abonnement souscrit.
        """
        pass

    # ----- Getters -----

    def getDateDebut(self):
        """
        Retourne la date de début du contrat.

        Cette information permet de connaître la date à partir de laquelle
        l’abonnement commence à produire ses effets.
        """
        pass

    def getDateFin(self):
        """
        Retourne la date de fin prévue du contrat.

        Cette méthode est utile pour savoir quand l’abonnement arrivera à échéance
        ou devra être renouvelé.
        """
        pass

    def getEstEnCours(self):
        """
        Indique si le contrat est encore actif.

        Un contrat peut être actif ou rompu. Cette méthode permet de vérifier
        l'état actuel du contrat afin de déterminer si le client bénéficie
        toujours des services liés à son abonnement.
        """
        pass

    def getClient(self):
        """
        Retourne le client associé au contrat.

        Permet d'accéder à l'identité du client ayant souscrit l'abonnement.
        Cette information est essentielle pour toute gestion administrative.
        """
        pass

    def getLibelle(self):
        """
        Retourne le libellé de l’abonnement lié au contrat.

        Fournit un accès direct au type d’abonnement (STANDARD ou PREMIUM)
        sans avoir à consulter directement l'objet Abonnement.
        """
        pass

    # ----- Setters -----

    def setDateFin(self, dateFin):
        """
        Modifie la date de fin du contrat.

        Cette méthode permet de prolonger ou d’ajuster la durée du contrat,
        par exemple en cas de renouvellement anticipé ou de modification
        des conditions.
        """
        pass

    def setClient(self, client):
        """
        Modifie le client associé au contrat.

        Cette opération peut être utilisée pour corriger une erreur
        administrative ou transférer un contrat dans des cas exceptionnels.
        """
        pass

    # ----- Méthodes métier -----

    def rompreContrat(self):
        """
        Rompt le contrat en cours.

        Rompre un contrat signifie le rendre inactif tout en conservant
        les informations associées. L’abonnement lié n'est plus considéré
        comme actif pour ce client, mais l’historique est conservé.
        """
        pass

    def __str__(self):
        """
        Retourne une version simplifiée du contrat sous forme textuelle.

        Cette méthode est surtout utilisée pour afficher rapidement
        l’état du contrat, son type d’abonnement et sa durée.
        """
        pass

    def __repr__(self):
        """
        Retourne une représentation détaillée du contrat.

        Utile pour le débogage ou les logs, cette méthode affiche :
        - le nom du client,
        - le type d’abonnement,
        - les dates de début et fin,
        - l'état (actif ou rompu).
        """
        pass
