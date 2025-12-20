from datetime import datetime
from Models.Voiture import Voiture
from Models.Place import Place



class Placement:
    """
    Représente l’occupation d’une place par une voiture.
    """

    def __init__(self, voiture, place, dateDebut):
        self.voiture = voiture
        self.place = place
        self.dateDebut = dateDebut
        self.dateFin = None
        self.estEnCours = True

        # Associer le placement à la place
        self.place.addPlacement(self)
        self.voiture.entrerParking()

    # ----- Getters -----

    def getVoiture(self):
        return self.voiture

    def getPlace(self):
        return self.place

    def getDateDebut(self):
        return self.dateDebut

    def getDateFin(self):
        return self.dateFin

    def getEstEnCours(self):
        return self.estEnCours

    # ----- Méthodes métier -----

    def partirPlace(self, dateFin=None):
        if not self.estEnCours:
            raise Exception("Le placement est déjà terminé")

        self.dateFin = dateFin or datetime.now()
        self.estEnCours = False
        self.voiture.sortirParking()

    def dureeHeures(self):
        fin = self.dateFin or datetime.now()
        return (fin - self.dateDebut).total_seconds() / 3600

    def __repr__(self):
        etat = "en cours" if self.estEnCours else "terminé"
        return (
            f"Placement(voiture={self.voiture}, place={self.place}, "
            f"dateDebut={self.dateDebut}, dateFin={self.dateFin}, etat={etat})"
        )
