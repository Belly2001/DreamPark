import unittest
from datetime import datetime, timedelta

# ----- Import selon ton arborescence -----
# Si Parking.py est dans Implementation/
# from Implementation.Parking import Parking

from Parking import Parking

# Mocks simples pour Place, Voiture, Placement
class FakePlace:
    def __init__(self, numero, longueur=5, hauteur=2):
        self.numero = numero
        self.longueur = longueur
        self.hauteur = hauteur
        self.estLibre = True
        self.placement = None

    def getNumero(self):
        return self.numero

    def getLongueur(self):
        return self.longueur

    def getHauteur(self):
        return self.hauteur

    def getEstLibre(self):
        return self.estLibre

    def addPlacement(self, placement):
        if not self.estLibre:
            return False
        self.estLibre = False
        self.placement = placement
        return True

    def liberer(self):
        self.estLibre = True
        self.placement = None


class FakeVoiture:
    def __init__(self, longueur=4, hauteur=1.8):
        self.longueur = longueur
        self.hauteur = hauteur


class FakePlacement:
    def __init__(self, voiture, place, dateDebut):
        self.voiture = voiture
        self.place = place
        self.dateDebut = dateDebut
        self.dateFin = None
        self.estEnCours = True

    def getPlace(self):
        return self.place

    def getDateDebut(self):
        return self.dateDebut

    def getDateFin(self):
        return self.dateFin

    def partirPlace(self, dateSortie):
        self.dateFin = dateSortie
        self.estEnCours = False


# Patch pour remplacer Placement original dans Parking
import sys
sys.modules["Placement"] = type(sys)("Placement")
setattr(sys.modules["Placement"], "Placement", FakePlacement)


# ===========================
#      TEST DE PARKING
# ===========================
class TestParking(unittest.TestCase):

    def test_ajouter_place(self):
        p = Parking("DreamPark", 2.5)
        place = FakePlace(1)
        p.ajouterPlace(place)

        self.assertIn(1, p.getPlaces())
        self.assertEqual(p.getPlace(1), place)

    def test_places_disponibles(self):
        p = Parking("DreamPark", 2.5)
        p.ajouterPlace(FakePlace(1))
        p.ajouterPlace(FakePlace(2))

        libres = p.placesDisponibles()
        self.assertEqual(len(libres), 2)

    def test_trouver_place_compatible(self):
        p = Parking("DreamPark", 2.5)
        p.ajouterPlace(FakePlace(1, longueur=3))  # trop petit
        p.ajouterPlace(FakePlace(2, longueur=6))  # ok

        v = FakeVoiture(longueur=4)
        place = p.trouverPlaceLibreCompatible(v)

        self.assertIsNotNone(place)
        self.assertEqual(place.getNumero(), 2)

    def test_garer_voiture(self):
        p = Parking("DreamPark", 2.5)
        p.ajouterPlace(FakePlace(1))

        v = FakeVoiture()
        placement = p.garerVoiture(v)

        self.assertIsNotNone(placement)
        self.assertIn(1, p.getPlacementsActifs())
        self.assertFalse(p.getPlace(1).getEstLibre())

    def test_liberer_place(self):
        p = Parking("DreamPark", 2.5)
        p.ajouterPlace(FakePlace(1))

        v = FakeVoiture()
        placement = p.garerVoiture(v)

        result = p.libererPlace(1)

        self.assertIsNotNone(result)
        self.assertEqual(len(p.getPlacementsActifs()), 0)
        self.assertTrue(p.getPlace(1).getEstLibre())

    def test_calcul_montant(self):
        p = Parking("DreamPark", 2.5)

        place = FakePlace(1)
        p.ajouterPlace(place)
        v = FakeVoiture()

        debut = datetime(2024, 1, 1, 12, 0)
        fin = debut + timedelta(hours=4)

        placement = FakePlacement(v, place, debut)
        placement.partirPlace(fin)

        montant = p.calculerMontant(placement)

        self.assertEqual(montant, 4 * 2.5)


if __name__ == "__main__":
    unittest.main()
