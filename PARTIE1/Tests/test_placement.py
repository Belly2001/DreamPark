import unittest
from datetime import datetime
from Implementation.Placement import Placement

# Objets factices pour Voiture et Place
class FakeVoiture:
    def __init__(self, immat):
        self.immatriculation = immat
    def __repr__(self):
        return f"<Voiture immatriculation={self.immatriculation}>"

class FakePlace:
    def __init__(self, numero):
        self.numero = numero
    def __repr__(self):
        return f"<Place numero={self.numero}>"

class TestPlacement(unittest.TestCase):

    def test_initialisation(self):
        """Test que les attributs sont correctement initialisés."""
        voiture = FakeVoiture("AA-123-AA")
        place = FakePlace(1)
        debut = datetime(2025, 11, 27, 10, 0)

        p = Placement(voiture, place, debut)

        self.assertEqual(p.getVoiture(), voiture)
        self.assertEqual(p.getPlace(), place)
        self.assertEqual(p.getDateDebut(), debut)
        self.assertIsNone(p.getDateFin())
        self.assertTrue(p.getEstEnCours())

    def test_partirPlace(self):
        """Test que la méthode partirPlace met correctement à jour le placement."""
        voiture = FakeVoiture("BB-456-BB")
        place = FakePlace(2)
        debut = datetime(2025, 11, 27, 10, 0)
        fin = datetime(2025, 11, 27, 15, 30)

        p = Placement(voiture, place, debut)
        p.partirPlace(fin)

        self.assertEqual(p.getDateFin(), fin)
        self.assertFalse(p.getEstEnCours())

    def test_repr(self):
        """Test de la représentation textuelle (__repr__)."""
        voiture = FakeVoiture("CC-789-CC")
        place = FakePlace(3)
        debut = datetime(2025, 11, 27, 9, 0)

        p = Placement(voiture, place, debut)
        attendu = f"<Placement voiture={voiture}, place={place}, debut={debut}, fin={p.dateFin}, enCours={p.estEnCours}>"

        self.assertEqual(repr(p), attendu)


if __name__ == "__main__":
    unittest.main()
