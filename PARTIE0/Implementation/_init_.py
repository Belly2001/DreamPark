class Voiturier:
    """
    Représente un voiturier dans le système DreamPark.

    Un voiturier est une personne chargée de prendre en charge
    les véhicules des clients pour les garer ou les livrer.

    Attributs
    ---------
    num_voiturier : int | str
        Identifiant (numéro) du voiturier.
    """

    def __init__(self, numVoiturier):
        """
        Initialise un nouveau voiturier.

        Parameters
        ----------
        numVoiturier : int | str
            Numéro ou identifiant du voiturier.
        """
        self._num_voiturier = numVoiturier

    def livrerVoiture(self, v, date, heure):
        """
        Livre une voiture à une date et une heure données.

       

        Parameters
        ----------
        v :
            Véhicule à livrer (objet Voiture ou similaire).
        date :
            Date prévue ou réelle de la livraison.
        heure :
            Heure prévue ou réelle de la livraison.
        """
       
        pass

    def getnumVoiturier(self):
        """
        Retourne le numéro du voiturier.

        Returns
        -------
        int | str
            Numéro (identifiant) du voiturier.
        """
        return self._num_voiturier

    def setnumVoiturier(self, numvoiturier):
        """
        Modifie le numéro du voiturier.

        Parameters
        ----------
        numvoiturier : int | str
            Nouveau numéro du voiturier.
        """
        self._num_voiturier = numvoiturier

    def __repr__(self):
        """Représentation textuelle utile pour le débogage."""
        return f"<Voiturier #{self._num_voiturier}>"

from datetime import datetime

class Voiture:
    """
    Représente une voiture entrant ou sortant du parking.

    Une voiture est identifiée par son immatriculation et possède des
    caractéristiques physiques (hauteur, longueur) permettant de vérifier
    la compatibilité avec les places disponibles.

    Attributs
    ---------
    immatriculation : str
        Numéro d'immatriculation unique du véhicule.
    hauteur : float | int
        Hauteur de la voiture, utilisée pour le contrôle des places adaptées.
    longueur : float | int
        Longueur de la voiture, utilisée pour le contrôle des places adaptées.
    estDansParking : bool
        Indique si la voiture est actuellement présente dans le parking.
    """

    def __init__(self, immatriculation, hauteur, longueur):
        """
        Initialise une nouvelle voiture.

        Parameters
        ----------
        immatriculation : str
            Immatriculation du véhicule.
        hauteur : float | int
            Hauteur du véhicule.
        longueur : float | int
            Longueur du véhicule.
        """
        self.immatriculation = immatriculation
        self.hauteur = hauteur
        self.longueur = longueur
        self.estDansParking = False   # Valeur par défaut : la voiture n’est pas encore garée

    # ----- Getters -----

    def getImmatriculation(self):
        """Retourne l'immatriculation de la voiture."""
        return self.immatriculation
    
    def getHauteur(self):
        """Retourne la hauteur de la voiture."""
        return self.hauteur
    
    def getLongueur(self):
        """Retourne la longueur de la voiture."""
        return self.longueur
    
    def getEstDansParking(self):
        """Indique si la voiture est actuellement dans le parking."""
        return self.estDansParking

    def __repr__(self):
        """Représentation textuelle du véhicule (utile pour le débogage)."""
        return (
            f"<Voiture immatriculation={self.immatriculation}, "
            f"hauteur={self.hauteur}, longueur={self.longueur}, "
            f"estDansParking={self.estDansParking}>"
        )
        
"""
Module service
Définit la classe Service, utilisée pour représenter un service
(réparation, entretien, livraison, etc.) associé à une voiture.
"""
class Service:
    """
    Représente un service effectué pour un véhicule.

    Attributs
    ---------
    date_demande : str | date
        Date à laquelle le service a été demandé.
    date_service : str | date | None
        Date prévue ou réalisée du service.
    rapport : str | None
        Rapport ou commentaire sur le service (compte-rendu, observations...).

   
    """

    def __init__(self, date_demande, date_service, rapport):
        """
        Initialise un nouveau service.

        Parameters
        ----------
        date_demande :
            Date de la demande de service.
        date_service :
            Date prévue ou réalisée du service.
        rapport :
            Rapport ou commentaire associé au service.
        """
        self._date_demande = date_demande
        self._date_service = date_service
        self._rapport = rapport

    # --- Getters ---

    def get_date_demande(self):
        """Retourne la date de demande du service."""
        return self._date_demande

    def get_date_service(self):
        """Retourne la date de réalisation (ou prévue) du service."""
        return self._date_service

    def get_rapport(self):
        """Retourne le rapport associé au service."""
        return self._rapport

    # --- Setters ---

    def set_date_demande(self, date_demande):
        """Modifie la date de demande du service."""
        self._date_demande = date_demande

    def set_date_service(self, date_service):
        """Modifie la date de réalisation (ou prévue) du service."""
        self._date_service = date_service

    def set_rapport(self, rapport):
        """Modifie le rapport associé au service."""
        self._rapport = rapport

    def __repr__(self):
        """Représentation textuelle."""
        return (f"<Service demande={self._date_demande}, "
                f"service={self._date_service}, "
                f"rapport={repr(self._rapport)}>")
from Implementation.Service import Service


class Entretien(Service):
    """
    Représente un service d'entretien effectué sur un véhicule.

    

    Attributs supplémentaires
    -------------------------
    type_entretien : str | None
        
    """

    def __init__(self, date_demande, date_service=None, rapport=None, type_entretien=None):
        """
        Initialise un service d'entretien.

        Parameters
        ----------
        date_demande :
            Date de la demande d'entretien.
        date_service :
            Date prévue ou réalisée de l'entretien.
        rapport :
            Rapport ou commentaire associé à l'entretien.
        type_entretien :
            Type d'entretien (optionnel).
        """
        super().__init__(date_demande, date_service, rapport)
        self._type_entretien = type_entretien

    def effectuerEntretien(self):
        """
        Effectue l'entretien.

        Pour l'instant, on se contente d'ajouter une mention dans le rapport.
        Plus tard, on pourra mettre à jour l'état du véhicule, l'historique, etc.
        """
        self._rapport = (self._rapport or "") + " | Entretien effectué."

    def gettypeEntretien(self):
        """Retourne le type d'entretien (si défini)."""
        return self._type_entretien

    def settypeEntretien(self, type_entretien):
        """Modifie le type d'entretien."""
        self._type_entretien = type_entretien

    def __repr__(self):
        """Représentation textuelle ."""
        return (
            f"<Entretien demande={self._date_demande}, "
            f"service={self._date_service}, "
            f"type={self._type_entretien}, "
            f"rapport={repr(self._rapport)}>"
        )

