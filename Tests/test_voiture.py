import unittest
from Implementation.Voiture import Voiture


class TestVoiture(unittest.TestCase):

    def test_initialisation(self):
        """Test que les attributs sont correctement initialisés."""
        v = Voiture("AA-123-AA", 1.5, 4.2)

        self.assertEqual(v.getImmatriculation(), "AA-123-AA")
        self.assertEqual(v.getHauteur(), 1.5)
        self.assertEqual(v.getLongueur(), 4.2)
        self.assertFalse(v.getEstDansParking())

    def test_repr(self):
        """Test de la représentation textuelle (__repr__)."""
        v = Voiture("BB-456-BB", 1.8, 4.5)
        attendu = "<Voiture immatriculation=BB-456-BB, hauteur=1.8, longueur=4.5, estDansParking=False>"

        self.assertEqual(repr(v), attendu)


if __name__ == "__main__":
    unittest.main()
