from .Voiture import Voiture

class Client:
    """
    Cette classe représente un client utilisant les services du parking DreamPark.
    Un client peut posséder plusieurs véhicules, souscrire un abonnement standard
    ou PREMIUM, et bénéficier de différents services selon son statut.
    Elle centralise les informations personnelles et les données d'activité du client.
    """

    def __init__(self, nom, adresse):
        """
        Constructeur du client.

        Cette méthode initialise un nouveau client en enregistrant son nom,
        son adresse et en initialisant :
        - son statut d'abonné (non abonné au départ),
        - son statut PREMIUM (non premium au départ),
        - son compteur de fréquentation,
        - la liste de ses véhicules,
        - son abonnement éventuel (aucun à la création).

        Le constructeur sert donc à définir l'identité et l’état initial
        d’un client dans le système.
        """
        pass

    # ----- Getters -----

    def getNom(self):
        """
        Retourne le nom du client.

        Permet d'accéder à l'information d'identité du client,
        utilisée dans plusieurs interactions du système (contrats, affichages...).
        """
        pass

    def getAdresse(self):
        """
        Retourne l'adresse du client.

        Cette méthode permet de consulter l’adresse enregistrée
        pour l’envoi de documents, livraisons ou communications liées au parking.
        """
        pass

    def getEstAbonne(self):
        """
        Indique si le client possède un abonnement actif.

        Cette information permet de déterminer si le client bénéficie
        de tarifs ou services réservés aux abonnés.
        """
        pass

    def getEstSuperAbonne(self):
        """
        Indique si le client possède un abonnement PREMIUM.

        Le statut PREMIUM donne accès à des services supplémentaires
        (maintenance, livraison, entretien...).
        """
        pass

    def getNbFrequentation(self):
        """
        Retourne le nombre total d'utilisations des services du parking.

        Ce compteur peut être utilisé pour des statistiques ou pour appliquer
        des avantages basés sur la fidélité.
        """
        pass

    def getVoitures(self):
        """
        Retourne la liste des voitures appartenant au client.

        Permet de consulter l’ensemble des véhicules enregistrés
        et éligibles aux services du parking.
        """
        pass

    def getAbonnement(self):
        """
        Retourne l'abonnement actuellement associé au client.

        Cette méthode permet de savoir si le client est abonné
        et à quel type d’offre il a souscrit. Elle retourne None
        si aucun abonnement n’est actif.
        """
        pass

    # ----- Setters -----

    def setNom(self, nouvN):
        """
        Modifie le nom du client.

        Cette méthode permet de mettre à jour les informations personnelles
        du client en cas de changement d’état civil ou correction.
        """
        pass

    def setAdresse(self, nouvA):
        """
        Modifie l’adresse du client.

        Permet de tenir à jour les informations nécessaires
        pour les services tels que la livraison de véhicule.
        """
        pass

    # ----- Méthodes fonctionnelles -----

    def sAbonner(self, ab):
        """
        Associe un abonnement au client.

        Cette méthode met à jour le statut du client :
        - il devient abonné,
        - il devient éventuellement PREMIUM selon l’abonnement fourni.

        Elle permet ainsi d'activer de nouveaux droits pour le client.
        """
        pass

    def seDesabonner(self):
        """
        Résilie l’abonnement du client.

        Cette méthode :
        - désactive son abonnement,
        - réinitialise les statuts d’abonné et de PREMIUM,
        - et appelle la résiliation interne de l’abonnement si celui-ci existe.

        Elle sert à formaliser la fin des avantages liés à la souscription.
        """
        pass

    def nouvelleVoiture(self, imma, hautV, longV):
        """
        Ajoute une nouvelle voiture au client.

        Cette méthode crée un objet Voiture avec les caractéristiques fournies,
        puis l'ajoute à la liste des véhicules du client.

        Elle permet donc d’associer des véhicules supplémentaires au client
        pour les services du parking.
        """
        pass

    def demanderMaintenance(self, immatriculation):
        """
        Demande un service de maintenance pour un véhicule.

        Seuls les clients PREMIUM peuvent accéder à ce service.
        Cette méthode vérifie donc le statut du client avant d’autoriser
        la demande. Elle retourne True si la demande peut être effectuée,
        False sinon.
        """
        pass

    def demanderLivraison(self, immatriculation, dateLiv, heure, adresseLiv):
        """
        Demande un service de livraison de véhicule.

        Ce service premium nécessite :
        - une immatriculation,
        - une date,
        - une heure de livraison,
        - une adresse de destination.

        La méthode vérifie si le client possède un statut PREMIUM
        avant d’accepter la demande.
        """
        pass

    def demanderEntretien(self, immatriculation):
        """
        Demande un service d’entretien pour un véhicule.

        Cette méthode est un alias de demanderMaintenance.
        Elle est réservée aux clients PREMIUM.

        Sert à simplifier l’interface utilisateur en regroupant
        l’entretien et la maintenance dans une logique commune.
        """
        pass

    def incrementerFrequentation(self):
        """
        Incrémente le compteur de fréquentation.

        Cette méthode est appelée à chaque fois que le client utilise
        un service du parking. Elle permet de suivre les habitudes
        et la fidélité du client.
        """
        pass

    def __repr__(self):
        """
        Représentation textuelle détaillée du client.

        Utilisée principalement pour le débogage et l’affichage interne,
        elle fournit un aperçu rapide :
        - du nom,
        - de l’adresse,
        - du statut d’abonnement,
        - du statut premium,
        - du nombre de véhicules enregistrés.
        """
        pass
