from datetime import datetime
from PARTIE1.Models.Placement import Placement


class Parking:
    """
    Parking central du système (Singleton).

    Stratégie de placement :
    - Best-Fit : attribuer la plus petite place compatible
      afin d'éviter le gaspillage des grandes places.
    """

    _instance = None

    def __new__(cls, nom):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, nom):
        if hasattr(self, "_initialise"):
            return

        self.nom = nom
        self.places = {}              # {numero: Place}
        self.placementsActifs = {}    # {numeroPlace: Placement}
        self._initialise = True

    # ------------------------------------------------------------------
    # Gestion des places
    # ------------------------------------------------------------------

    def ajouterPlace(self, place):
        self.places[place.numero] = place

    def placesDisponibles(self):
        return [p for p in self.places.values() if not p.estOccupee()]

    def trouverPlaceCompatible(self, voiture):
        """
        Stratégie Best-Fit :
        - On sélectionne toutes les places compatibles
        - On choisit celle qui a le moins de marge restante
        """

        places_compatibles = [
            p for p in self.placesDisponibles()
            if p.peutAccueillir(voiture)
        ]

        if not places_compatibles:
            return None

        # Best-fit : place la plus ajustée (min gaspillage)
        places_compatibles.sort(
            key=lambda p: (
                p.hauteurMax - voiture.hauteur,
                p.longueurMax - voiture.longueur
            )
        )

        return places_compatibles[0]

    # ------------------------------------------------------------------
    # Gestion des placements
    # ------------------------------------------------------------------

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

    # ------------------------------------------------------------------
    # Tarification
    # ------------------------------------------------------------------

    def calculerMontant(self, placement, tarif_horaire=2.0):
        duree = (placement.dateFin - placement.dateDebut).total_seconds() / 3600
        return round(duree * tarif_horaire, 2)
