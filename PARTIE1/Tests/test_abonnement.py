import unittest
from Implementation.Abonnement import Abonnement


class TestAbonnement(unittest.TestCase):

    def test_initialisation(self):
        """Test que les attributs sont correctement initialisés."""
        abo = Abonnement("STANDARD", 29.99, True)

        self.assertEqual(abo.getLibelle(), "STANDARD")
        self.assertEqual(abo.getPrix(), 29.99)
        self.assertTrue(abo.getEstPackgar())

    def test_resiliation(self):
        """Test que la résiliation désactive le pack garage."""
        abo = Abonnement("PREMIUM", 49.99, True)
        abo.resilier()

        self.assertFalse(abo.getEstPackgar())

    def test_repr(self):
        """Test de la représentation textuelle (__repr__)."""
        abo = Abonnement("STANDARD", 29.99, False)
        attendu = "<Abonnement libelle=STANDARD, prix=29.99, packGarage=False>"

        self.assertEqual(repr(abo), attendu)


if __name__ == "__main__":
    unittest.main()
