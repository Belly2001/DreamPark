class Abonnement:
    """
    Cette classe représente un abonnement proposé au sein du parking DreamPark.
    Elle permet de définir le niveau de service auquel un client a droit
    (STANDARD ou PREMIUM), le prix de cet abonnement, ainsi que l’activation
    éventuelle d’un pack garage donnant accès à des services supplémentaires.
    """

    def __init__(self, libelle, prix, estPackgar):
        """
        Constructeur de la classe Abonnement.

        Ce constructeur initialise un abonnement en lui associant :
        - un libellé indiquant le type d’abonnement (STANDARD ou PREMIUM),
        - un prix correspondant au coût de cet abonnement,
        - un indicateur précisant si le pack garage est inclus.

        Cette méthode sert uniquement à définir les caractéristiques de base
        d’un abonnement au moment de sa création.
        """
        pass

    # ----- Getters -----

    def getLibelle(self):
        """
        Retourne le type d’abonnement.

        Cette méthode permet d’accéder au libellé de l’abonnement.
        Le libellé est utilisé notamment pour déterminer le niveau de service
        auquel le client a droit (par exemple PREMIUM ouvre l’accès à
        davantage de privilèges).
        """
        pass

    def getPrix(self):
        """
        Retourne le prix de l’abonnement.

        Cette méthode fournit le tarif associé à cet abonnement.
        Ces informations peuvent être utiles lors de l’affichage des offres
        ou de la gestion d’un contrat.
        """
        pass

    def getEstPackgar(self):
        """
        Indique si le pack garage est activé pour cet abonnement.

        Le pack garage permet au client de bénéficier de services additionnels.
        Cette méthode permet donc de vérifier si ce pack est inclus dans
        l’offre souscrite.
        """
        pass

    # ----- Méthode métier -----

    def resilier(self):
        """
        Résilie l’abonnement en supprimant les privilèges liés au pack garage.

        Cette méthode modélise la résiliation d’un abonnement. Elle n’a pas
        pour rôle de gérer le contrat ou le statut du client : ces aspects
        sont pris en charge par d’autres classes (comme Client ou Contrat).
        Elle se contente d’indiquer que le pack garage n’est plus actif.
        """
        pass

    def __repr__(self):
        """
        Retourne une représentation textuelle de l’abonnement.

        Cette méthode est surtout utilisée lors du débogage ou de l’affichage
        technique. Elle fournit un aperçu des principales caractéristiques
        de l’abonnement : type, prix et état du pack garage.
        """
        pass
