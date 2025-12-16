import unittest
from Implementation.Place import Place

# Création d'une classe factice pour simuler Placement
class FakePlacement:
    def __init__(self, voiture_id):
        self.voiture_id = voiture_id


class TestPlace(unittest.TestCase):

    def test_initialisation(self):
        """Test que les attributs sont correctement initialisés."""
        place = Place(1, 0, 5.0, 2.0)

        self.assertEqual(place.getNumero(), 1)
        self.assertEqual(place.getNiveau(), 0)
        self.assertEqual(place.getLongueur(), 5.0)
        self.assertEqual(place.getHauteur(), 2.0)
        self.assertTrue(place.getEstlibre())
        self.assertIsNone(place.getPlacement())

    def test_addPlacement_sur_place_libre(self):
        """Test l'ajout d'un placement sur une place libre."""
        place = Place(1, 0, 5.0, 2.0)
        p = FakePlacement("voiture_123")

        resultat = place.addPlacement(p)

        self.assertTrue(resultat)
        self.assertFalse(place.getEstlibre())
        self.assertEqual(place.getPlacement(), p)

    def test_addPlacement_sur_place_occupee(self):
        """Test que l'ajout sur une place déjà occupée échoue."""
        place = Place(1, 0, 5.0, 2.0)
        p1 = FakePlacement("voiture_123")
        p2 = FakePlacement("voiture_456")

        place.addPlacement(p1)
        resultat = place.addPlacement(p2)

        self.assertFalse(resultat)
        self.assertFalse(place.getEstlibre())
        self.assertEqual(place.getPlacement(), p1)  # Le placement initial reste

    def test_repr(self):
        """Test la représentation textuelle (__repr__)."""
        place = Place(1, 0, 5.0, 2.0)
        attendu_libre = "<Place numero=1, niveau=0, longueur=5.0, hauteur=2.0, statut=libre>"
        self.assertEqual(repr(place), attendu_libre)

        place.addPlacement(FakePlacement("v"))
        attendu_occupee = "<Place numero=1, niveau=0, longueur=5.0, hauteur=2.0, statut=occupée>"
        self.assertEqual(repr(place), attendu_occupee)


if __name__ == "__main__":
    unittest.main()
