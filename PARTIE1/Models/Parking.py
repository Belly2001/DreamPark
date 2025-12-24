from datetime import datetime
from PARTIE1.Models.Placement import Placement


class Parking:
    _instance = None

    def __new__(cls, nom):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, nom):
        if hasattr(self, "_initialise"):
            return

        self.nom = nom
        self.places = {}
        self.placementsActifs = {}
        self._initialise = True

    def ajouterPlace(self, place):
        self.places[place.numero] = place

    def placesDisponibles(self):
        return [p for p in self.places.values() if not p.estOccupee()]

    def trouverPlaceCompatible(self, voiture):
        for place in self.placesDisponibles():
            if place.peutAccueillir(voiture):
                return place
        return None

    def garerVoiture(self, voiture, dateArrivee=None):
        place = self.trouverPlaceCompatible(voiture)
        if place is None:
            raise Exception("Parking plein ou aucune place compatible")

        placement = Placement(voiture, place, dateArrivee or datetime.now())
        self.placementsActifs[place.numero] = placement
        return placement

    def trouverPlacement(self, numero_place):
        return self.placementsActifs.get(numero_place)

    def libererPlace(self, numero_place, dateSortie=None):
        placement = self.trouverPlacement(numero_place)
        if placement is None:
            raise Exception("Aucun placement actif pour cette place")

        placement.terminer(dateSortie or datetime.now())
        placement.place.liberer()
        del self.placementsActifs[numero_place]
        return placement

    def calculerMontant(self, placement, tarif_horaire=2.0):
        duree = (placement.dateFin - placement.dateDebut).total_seconds() / 3600
        return round(duree * tarif_horaire, 2)
