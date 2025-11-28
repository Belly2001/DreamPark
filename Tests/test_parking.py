import unittest
from datetime import datetime, timedelta

from Parking import Parking
from Place import Place
from Placement import Placement  # utilisé dans test_calculer_montant_direct


# Double minimal pour la voiture
class FakeVoiture:
    def __init__(self, immatriculation, longueur, hauteur):
        self.immatriculation = immatriculation
        self.longueur = float(longueur)
        self.hauteur = float(hauteur)


class TestParking(unittest.TestCase):

    def test_getters_init(self):
        p = Parking(nom="DreamPark", tarifHoraire=2.5)
        self.assertEqual(p.getNom(), "DreamPark")
        self.assertEqual(p.getTarifHoraire(), 2.5)
        self.assertEqual(len(p.getPlaces()), 0)
        self.assertEqual(len(p.getPlacementsActifs()), 0)

    def test_ajouter_place_et_disponibles(self):
        park = Parking("P", 3.0)
        place1 = Place(numero=1, niveau=0, longueur=5.0, hauteur=2.0)
        place2 = Place(numero=2, niveau=0, longueur=4.0, hauteur=1.8)
        park.ajouterPlace(place1)
        park.ajouterPlace(place2)

        self.assertEqual(len(park.getPlaces()), 2)
        libres = park.placesDisponibles()
        self.assertEqual(len(libres), 2)
        self.assertTrue(all(pl.getEstLibre() for pl in libres))

    def test_trouver_place_libre_compatible(self):
        park = Parking("P", 3.0)
        park.ajouterPlace(Place(1, 0, 4.0, 1.8))
        park.ajouterPlace(Place(2, 0, 5.0, 2.0))

        v = FakeVoiture("AB-123-CD", longueur=4.2, hauteur=1.7)
        pl = park.trouverPlaceLibreCompatible(v)
        # la première place (1) est trop courte (4.0 < 4.2), la 2 convient
        self.assertIsNotNone(pl)
        self.assertEqual(pl.getNumero(), 2)

    def test_garer_voiture_success(self):
        park = Parking("P", 2.0)
        park.ajouterPlace(Place(10, 0, 5.0, 2.0))
        v = FakeVoiture("AB-123-CD", 4.4, 1.7)

        d_entree = datetime(2025, 1, 1, 8, 0, 0)
        placement = park.garerVoiture(v, dateArrivee=d_entree)

        self.assertIsNotNone(placement)
        self.assertIn(10, park.getPlacementsActifs())
        self.assertFalse(park.getPlace(10).getEstLibre())
        self.assertEqual(placement.getPlace().getNumero(), 10)
        self.assertEqual(placement.getDateDebut(), d_entree)

    def test_garer_voiture_aucune_place(self):
        park = Parking("P", 2.0)
        # place trop petite pour la voiture
        park.ajouterPlace(Place(1, 0, 3.5, 1.5))
        v = FakeVoiture("ZZ-999-ZZ", 4.0, 1.6)

        placement = park.garerVoiture(v)
        self.assertIsNone(placement)
        self.assertEqual(len(park.getPlacementsActifs()), 0)

    def test_liberer_place_success(self):
        park = Parking("P", 2.0)
        park.ajouterPlace(Place(7, 0, 5.0, 2.0))
        v = FakeVoiture("AB-321-BA", 4.0, 1.6)

        d_entree = datetime(2025, 1, 1, 9, 0, 0)
        d_sortie = datetime(2025, 1, 1, 11, 0, 0)

        placement = park.garerVoiture(v, dateArrivee=d_entree)
        self.assertIsNotNone(placement)

        cloture = park.libererPlace(7, dateSortie=d_sortie)
        self.assertIsNotNone(cloture)
        self.assertTrue(park.getPlace(7).getEstLibre())
        self.assertNotIn(7, park.getPlacementsActifs())
        self.assertEqual(cloture.getDateFin(), d_sortie)

    def test_liberer_place_deja_libre(self):
        park = Parking("P", 2.0)
        park.ajouterPlace(Place(3, 0, 5.0, 2.0))

        # pas de placement actif sur 3
        res = park.libererPlace(3, datetime(2025, 1, 1, 12, 0, 0))
        self.assertIsNone(res)

    def test_calculer_montant_apres_sortie(self):
        park = Parking("P", 3.0)
        place = Place(9, 0, 5.0, 2.0)
        park.ajouterPlace(place)
        v = FakeVoiture("AA-000-AA", 4.0, 1.6)

        d1 = datetime(2025, 1, 1, 8, 0, 0)
        d2 = datetime(2025, 1, 1, 10, 0, 0)  # 2h

        pl = park.garerVoiture(v, dateArrivee=d1)
        self.assertIsNotNone(pl)

        pl = park.libererPlace(9, dateSortie=d2)
        montant = park.calculerMontant(pl)
        # 2h * 3.0 €/h = 6.0 €
        self.assertEqual(montant, 6.0)

    def test_calculer_montant_direct_sur_placement(self):
        """Vérifie le calcul si on fournit un Placement avec dates connues."""
        park = Parking("P", 2.5)
        debut = datetime(2025, 1, 1, 14, 0, 0)
        fin = debut + timedelta(hours=1, minutes=30)  # 1.5 h
        # on crée un faux Place juste pour satisfaire le constructeur Placement
        dummy_place = Place(1, 0, 10.0, 3.0)
        dummy_voiture = FakeVoiture("TT-111-TT", 4.0, 1.7)
        placement = Placement(dummy_voiture, dummy_place, debut)
        placement.partirPlace(fin)

        montant = park.calculerMontant(placement)
        # 1.5 h * 2.5 €/h = 3.75 €
        self.assertEqual(montant, 3.75)


if __name__ == "__main__":
    unittest.main()
