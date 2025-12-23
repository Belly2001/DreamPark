from datetime import datetime
from PARTIE1.Models.Placement import Placement

class Parking:
    _instance = None

    def _new_(cls, nom):
        if cls._instance is None:
            cls.instance = super().new_(cls)
        return cls._instance

    def __init__(self, nom):
        if hasattr(self, "_init"):
            return
        self.nom = nom
        self.places = {}
        self.placementsActifs = {}
        self._init = True

    def ajouterPlace(self, place):
        self.places[place.numero] = place

    def placesDisponibles(self):
        return [p for p in self.places.values() if not p.estOccupee()]

    def trouverPlaceCompatible(self, voiture):
        for p in self.placesDisponibles():
            if p.peutAccueillir(voiture):
                return p
        return None

    def garerVoiture(self, voiture, dateArrivee=None):
        place = self.trouverPlaceCompatible(voiture)
        if place is None:
            raise Exception("Parking plein ou aucune place compatible")

        placement = Placement(voiture, place, dateArrivee or datetime.now())
        self.placementsActifs[place.numero] = placement
        return placement