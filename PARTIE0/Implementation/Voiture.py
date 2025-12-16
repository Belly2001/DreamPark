from datetime import datetime

class Voiture:
    """
    La classe Voiture représente un véhicule entrant ou sortant du parking
    DreamPark. Chaque voiture est identifiée par son immatriculation et
    possède des caractéristiques physiques (hauteur et longueur) permettant
    de vérifier sa compatibilité avec les places disponibles.

    La voiture possède également un état indiquant si elle se trouve
    actuellement ou non dans le parking.
    """

    def __init__(self, immatriculation, hauteur, longueur):
        """
        Constructeur de la classe Voiture.

        Cette méthode initialise un véhicule en enregistrant :
        - son immatriculation, utilisée comme identifiant unique ;
        - sa hauteur et sa longueur, nécessaires pour vérifier si la voiture
          peut être garée dans une place donnée ;
        - son état initial (hors du parking), car elle n’est pas garée lors
          de sa création.

        Ce constructeur prépare ainsi la voiture à être gérée par le système
        de parking, que ce soit pour l’entrée, la sortie ou la compatibilité.
        """
        pass

    # ----- Getters -----

    def getImmatriculation(self):
        """
        Retourne l’immatriculation de la voiture.

        Ce getter permet d’accéder à l’identifiant unique du véhicule,
        indispensable pour l’identifier dans le parking ou les placements.
        """
        pass

    def getHauteur(self):
        """
        Retourne la hauteur du véhicule.

        Cette information est utilisée lors de la recherche d’une place
        compatible au sein du parking.
        """
        pass

    def getLongueur(self):
        """
        Retourne la longueur du véhicule.

        La longueur est un paramètre essentiel pour vérifier la compatibilité
        d’une place avant de garer le véhicule.
        """
        pass

    def getEstDansParking(self):
        """
        Indique si la voiture est actuellement garée dans le parking.

        Cette méthode permet au système de savoir si la voiture occupe une place
        ou non, ce qui est crucial pour la gestion des flux d’entrée et sortie.
        """
        pass

    def __repr__(self):
        """
        Fournit une représentation textuelle du véhicule.

        Cette représentation inclut :
        - l’immatriculation,
        - les dimensions du véhicule,
        - son état (dans le parking ou non).

        Elle est principalement utilisée pour le débogage et l’affichage
        d’informations techniques lors des tests ou du suivi interne.
        """
        pass
