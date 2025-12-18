from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Place import Place
    from Voiture import Voiture

class Placement:
    """
    Représente l’occupation d’une place par une voiture dans le parking.

    Un placement associe une voiture, une place et une période (date d’entrée,
    éventuellement date de sortie). Il permet de suivre si la voiture est encore
    garée ou si le placement est terminé.

    Attributs
    ---------
    voiture : Voiture
        La voiture concernée par le placement.
    place : Place
        La place de parking attribuée à la voiture.
    dateDebut : datetime | str
        Date et heure de début du placement (arrivée dans le parking).
    dateFin : datetime | str | None
        Date et heure de fin du placement (départ du parking), éventuellement None.
    estEnCours : bool
        Indique si le placement est toujours actif.
    """

    def __init__(self, voiture, place, dateDebut):
        """
        Initialise un placement de véhicule dans une place du parking.

        Parameters
        ----------
        voiture : Voiture
            La voiture à garer.
        place : Place
            La place assignée à cette voiture.
        dateDebut :
            Date du début du placement (arrivée dans le parking).
        """
        self.voiture = voiture
        self.place = place
        self.dateDebut = dateDebut
        self.dateFin = None
        self.estEnCours = True

    # ----- Getters -----

    def getVoiture(self):
        """Retourne la voiture associée à ce placement."""
        return self.voiture
    
    def getPlace(self):
        """Retourne la place occupée par la voiture."""
        return self.place
    
    def getDateDebut(self):
        """Retourne la date de début du placement."""
        return self.dateDebut
    
    def getDateFin(self):
        """Retourne la date de fin du placement (ou None si en cours)."""
        return self.dateFin
    
    def getEstEnCours(self):
        """Indique si le placement est encore actif."""
        return self.estEnCours
    
    # ----- Méthodes -----

    def partirPlace(self, dF):
        """
        Termine le placement en enregistrant la date de sortie.

        Parameters
        ----------
        dF :
            Date de fin du placement (départ du parking).

        Notes
        -----
        Cette méthode met à jour l’état du placement et indique que la voiture
        a quitté sa place. Le composant Parking pourra ensuite réactiver la place.
        """
        self.dateFin = dF
        self.estEnCours = False

    def __repr__(self):
        """Représentation textuelle du placement (utile pour le débogage)."""
        return (
            f"<Placement voiture={self.voiture}, "
            f"place={self.place}, "
            f"debut={self.dateDebut}, "
            f"fin={self.dateFin}, "
            f"enCours={self.estEnCours}>"
        )
