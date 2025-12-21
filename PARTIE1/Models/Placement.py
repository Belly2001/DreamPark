from datetime import datetime

class Placement:
    def __init__(self, voiture, place, dateDebut):
        self.voiture = voiture
        self.place = place
        self.dateDebut = dateDebut
        self.dateFin = None

        self.place.addPlacement(self)
        self.voiture.entrerParking()

    def terminer(self, dateFin=None):
        self.dateFin = dateFin or datetime.now()
        self.voiture.sortirParking()