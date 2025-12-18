# test_partie1_simple.py
import unittest
from Use_Cases.SeGarer import (
    Voiture, Client, Place, Parking, Camera, BorneTicket, Teleporteur, Acces
)

class TestSeGarerPartie1Simple(unittest.TestCase):

    def setUp(self):
        places = [
            Place(1, 4.5, 1.9),
            Place(2, 4.0, 1.7),
        ]
        self.parking = Parking(places)
        self.acces = Acces(self.parking, Camera(), BorneTicket(), Teleporteur())

    def test_succes_se_garer_retourne_ticket(self):
        v = Voiture("AA-111-AA", 4.0, 1.6)
        c = Client(abonne=True)
        res = self.acces.se_garer(v, c)
        self.assertIsInstance(res, str)
        self.assertIn("TICKET|place=", res)
        # la place doit être occupée après téléportation
        self.assertTrue(self.parking.places[0].occupee or self.parking.places[1].occupee)

    def test_aucune_place_disponible(self):
        # Deux voitures trop grandes pour les deux places
        v = Voiture("BB-222-BB", 5.5, 2.2)
        c = Client(abonne=False)
        res = self.acces.se_garer(v, c)
        self.assertEqual(res, Acces.MSG_PLEIN)

    def test_prend_premiere_place_compatible(self):
        # Première place (4.5, 1.9) convient → doit être occupée
        v = Voiture("CC-333-CC", 4.4, 1.8)
        c = Client()
        res = self.acces.se_garer(v, c)
        self.assertIn("place=1", res)
        self.assertTrue(self.parking.places[0].occupee)

    def test_abonne_ou_non_abonne_ne_bloque_pas(self):
        # Abonné
        v1 = Voiture("DD-444-DD", 4.0, 1.6)
        c1 = Client(abonne=True)
        res1 = self.acces.se_garer(v1, c1)
        self.assertIn("TICKET|", res1)

        # Non abonné (sur nouvelle place)
        self.parking.places.append(Place(3, 4.5, 1.9))
        v2 = Voiture("EE-555-EE", 4.0, 1.6)
        c2 = Client(abonne=False)
        res2 = self.acces.se_garer(v2, c2)
        self.assertIn("TICKET|", res2)


if __name__ == "__main__":
    unittest.main()
