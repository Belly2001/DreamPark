import unittest
from Models.Parking import Parking
from Models.Place import Place
from Models.Voiture import Voiture
from Use_Cases.SeGarer import se_garer


class TestSeGarer(unittest.TestCase):

    def setUp(self):
        """Prépare un parking avec deux places."""
        self.parking = Parking("DreamPark")
        self.parking.ajouterPlace(Place(1, 4.5, 1.9))
        self.parking.ajouterPlace(Place(2, 4.0, 1.7))

    def test_se_garer_cas_nominal(self):
        voiture = Voiture("AB-123-CD", 4.2, 1.6)
        ticket = se_garer(self.parking, voiture)  

        self.assertIsNotNone(ticket)
        self.assertIn(ticket.numeroPlace, self.parking.placementsActifs)

    def test_se_garer_aucune_place(self):
        voiture = Voiture("XX-999-YY", 6.0, 2.5)

        with self.assertRaises(Exception):
            se_garer(self.parking, voiture)


if __name__ == "__main__":
    unittest.main()
