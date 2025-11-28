from datetime import datetime
from Placement import Placement

class Parking:
    """
    Gère les places et les placements (occupation) du parking DreamPark.

    Attributs
    ---------
    nom : str
        Nom du parking.
    tarifHoraire : float
        Tarif horaire de base (€/h).
    places : dict[int, Place]
        Places indexées par leur numéro.
    placementsActifs : dict[int, Placement]
        Placements en cours indexés par numéro de place.
    """

    def __init__(self, nom, tarifHoraire):
        """
        Initialise un parking.

        Parameters
        ----------
        nom : str
            Nom du parking.
        tarifHoraire : float
            Prix horaire.
        """
        self.nom = nom
        self.tarifHoraire = tarifHoraire
        self.places = {}            # numero -> Place
        self.placementsActifs = {}  # numero -> Placement

    # ----- Getters -----

    def getNom(self):
        """Retourne le nom du parking."""
        return self.nom

    def getTarifHoraire(self):
        """Retourne le tarif horaire de base."""
        return self.tarifHoraire

    def getPlaces(self):
        """Retourne toutes les places (dict[numero -> Place])."""
        return self.places

    def getPlacementsActifs(self):
        """Retourne les placements actifs (dict[numero -> Placement])."""
        return self.placementsActifs

    # ----- Gestion des places -----

    def ajouterPlace(self, place):
        """
        Ajoute une place au parking.

        Parameters
        ----------
        place : Place
        """
        self.places[place.getNumero()] = place

    def getPlace(self, numeroPlace):
        """Retourne la place correspondant au numéro."""
        return self.places.get(numeroPlace)

    def placesDisponibles(self):
        """Liste des places libres (objets Place)."""
        libres = []
        for p in self.places.values():
            if p.getEstLibre():
                libres.append(p)
        return libres

    def compterPlacesDisponibles(self):
        """Nombre de places libres."""
        return len(self.placesDisponibles())

    def _compatible(self, place, voiture):
        """
        Vérifie simplement la compatibilité dimensionnelle.
        (Suppose que voiture.longueur et voiture.hauteur existent)
        """
        return (
            voiture.longueur <= place.getLongueur() and
            voiture.hauteur  <= place.getHauteur()
        )

    def trouverPlaceLibreCompatible(self, voiture):
        """
        Retourne la première place libre compatible avec la voiture.
        """
        for p in self.placesDisponibles():
            if self._compatible(p, voiture):
                return p
        return None

    # ----- Gestion des placements -----

    def garerVoiture(self, voiture, dateArrivee=None):
        """
        Crée un placement pour la voiture sur une place libre compatible
        et marque la place comme occupée.

        Returns
        -------
        Placement | None
        """
        place = self.trouverPlaceLibreCompatible(voiture)
        if place is None:
            print("Aucune place disponible ou compatible")
            return None

        d = dateArrivee if dateArrivee is not None else datetime.now()
        placement = Placement(voiture, place, d)

        ok = place.addPlacement(placement)  # met la place à occupée
        if not ok:
            return None

        self.placementsActifs[place.getNumero()] = placement
        return placement

    def libererPlace(self, numeroPlace, dateSortie=None):
        """
        Clôture le placement actif d'une place et la rend libre.

        Returns
        -------
        Placement | None
            Le placement clôturé, ou None si aucune occupation.
        """
        placement = self.placementsActifs.get(numeroPlace)
        if placement is None:
            print("Aucun placement actif sur cette place")
            return None

        d = dateSortie if dateSortie is not None else datetime.now()
        placement.partirPlace(d)  # met estEnCours=False + dateFin

        place = placement.getPlace()
        place.liberer()  # remet estLibre=True + placement=None

        del self.placementsActifs[numeroPlace]
        return placement

    # ----- Calcul tarif (simple) -----

    def calculerMontant(self, placement):
        """
        Montant = durée (heures) × tarifHoraire.
        """
        debut = placement.getDateDebut()
        fin = placement.getDateFin()
        if fin is None:
            fin = datetime.now()

        duree_heures = (fin - debut).total_seconds() / 3600.0
        if duree_heures < 0:
            duree_heures = 0.0
        montant = duree_heures * float(self.tarifHoraire)
        return round(montant, 2)

    def __repr__(self):
        return (
            f"<Parking nom={self.nom}, tarifHoraire={self.tarifHoraire}, "
            f"nbPlaces={len(self.places)}, actifs={len(self.placementsActifs)}>"
        )
