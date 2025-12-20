from datetime import datetime
from Models.Placement import Placement


class Parking:
    """
    Gestionnaire principal du parking DreamPark (Singleton).
    """

    _instance = None

    def __new__(cls, nom, tarifHoraire):
        if cls._instance is None:
            cls._instance = super(Parking, cls).__new__(cls)
        return cls._instance

    def __init__(self, nom, tarifHoraire):
        # Empêche la réinitialisation du Singleton
        if hasattr(self, "_initialise") and self._initialise:
            return

        self.nom = nom
        self.tarifHoraire = tarifHoraire
        self.places = {}             # {numeroPlace: Place}
        self.placementsActifs = {}   # {numeroPlace: Placement}

        self._initialise = True

    # ----- Getters -----

    def getNom(self):
        return self.nom

    def getTarifHoraire(self):
        return self.tarifHoraire

    def getPlaces(self):
        return self.places

    def getPlacementsActifs(self):
        return self.placementsActifs

    # ----- Gestion des places -----

    def ajouterPlace(self, place):
        self.places[place.getNumero()] = place

    def getPlace(self, numeroPlace):
        return self.places.get(numeroPlace)

    def placesDisponibles(self):
        return [p for p in self.places.values() if not p.estOccupee()]

    def compterPlacesDisponibles(self):
        return len(self.placesDisponibles())

    def _compatible(self, place, voiture):
        return (
            voiture.getHauteur() <= place.getHauteurMax()
            and voiture.getLongueur() <= place.getLongueurMax()
        )

    def trouverPlaceLibreCompatible(self, voiture):
        for place in self.placesDisponibles():
            if self._compatible(place, voiture):
                return place
        return None

    # ----- Gestion des placements -----

    def garerVoiture(self, voiture, dateArrivee=None):
        place = self.trouverPlaceLibreCompatible(voiture)

        if place is None:
            raise Exception("Aucune place compatible disponible")

        dateArrivee = dateArrivee or datetime.now()
        placement = Placement(voiture, place, dateArrivee)

        self.placementsActifs[place.getNumero()] = placement
        return placement

    def libererPlace(self, numeroPlace, dateSortie=None):
        if numeroPlace not in self.placementsActifs:
            raise Exception("Aucun placement actif pour cette place")

        placement = self.placementsActifs[numeroPlace]

        # Termine le placement
        placement.partirPlace(dateSortie or datetime.now())

        # Libère la place
        place = placement.getPlace()
        place.liberer()

        del self.placementsActifs[numeroPlace]
        return placement

    # ----- Calcul tarif -----

    def calculerMontant(self, placement):
        return placement.dureeHeures() * self.tarifHoraire

    def __repr__(self):
        return (
            f"Parking(nom={self.nom}, tarifHoraire={self.tarifHoraire}, "
            f"places={len(self.places)}, placementsActifs={len(self.placementsActifs)})"
        )
