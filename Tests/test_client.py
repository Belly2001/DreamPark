import unittest
from Implementation.Client import Client

# Objet factice pour Abonnement
class FakeAbonnement:
    def __init__(self, libelle, typeAb):
        self.libelle = libelle
        self.type = typeAb
        self.estPackgar = True
    def getType(self):
        return self.type
    def resilier(self):
        self.estPackgar = False
    def __repr__(self):
        return f"<Abonnement libelle={self.libelle}, type={self.type}>"

class TestClient(unittest.TestCase):

    def test_initialisation_getters(self):
        """Test des getters et initialisation."""
        c = Client("Alice", "123 Rue A")
        self.assertEqual(c.getNom(), "Alice")
        self.assertEqual(c.getAdresse(), "123 Rue A")
        self.assertFalse(c.getEstAbonne())
        self.assertFalse(c.getEstSuperAbonne())
        self.assertEqual(c.getNbFrequentation(), 0)
        self.assertEqual(c.getVoitures(), [])
        self.assertIsNone(c.getAbonnement())

    def test_setters(self):
        """Test des setters setNom et setAdresse."""
        c = Client("Alice", "123 Rue A")
        c.setNom("Bob")
        c.setAdresse("456 Rue B")
        self.assertEqual(c.getNom(), "Bob")
        self.assertEqual(c.getAdresse(), "456 Rue B")

    def test_nouvelleVoiture(self):
        """Test l'ajout d'une voiture au client."""
        c = Client("Alice", "123 Rue A")
        voiture = c.nouvelleVoiture("AA-123-AA", 1.5, 4.2)
        self.assertEqual(len(c.getVoitures()), 1)
        self.assertEqual(c.getVoitures()[0], voiture)
        self.assertEqual(voiture.getImmatriculation(), "AA-123-AA")

    def test_abonnement_standard(self):
        """Test sAbonner avec abonnement STANDARD."""
        c = Client("Alice", "123 Rue A")
        abo = FakeAbonnement("Standard", "STANDARD")
        c.sAbonner(abo)
        self.assertTrue(c.getEstAbonne())
        self.assertFalse(c.getEstSuperAbonne())
        self.assertEqual(c.getAbonnement(), abo)

    def test_abonnement_premium(self):
        """Test sAbonner avec abonnement PREMIUM."""
        c = Client("Alice", "123 Rue A")
        abo = FakeAbonnement("Premium", "PREMIUM")
        c.sAbonner(abo)
        self.assertTrue(c.getEstAbonne())
        self.assertTrue(c.getEstSuperAbonne())

    def test_seDesabonner(self):
        """Test la résiliation d'abonnement."""
        c = Client("Alice", "123 Rue A")
        abo = FakeAbonnement("Premium", "PREMIUM")
        c.sAbonner(abo)
        c.seDesabonner()
        self.assertFalse(c.getEstAbonne())
        self.assertFalse(c.getEstSuperAbonne())
        self.assertIsNone(c.getAbonnement())
        self.assertFalse(abo.estPackgar)

    def test_services_premium(self):
        """Test des services réservés aux clients PREMIUM."""
        c = Client("Alice", "123 Rue A")
        abo = FakeAbonnement("Premium", "PREMIUM")
        c.sAbonner(abo)
        self.assertTrue(c.demanderMaintenance("AA-123-AA"))
        self.assertTrue(c.demanderLivraison("AA-123-AA", "2025-11-27", "10:00", "123 Rue A"))
        self.assertTrue(c.demanderEntretien("AA-123-AA"))

    def test_services_non_premium(self):
        """Test des services pour clients non-PREMIUM."""
        c = Client("Alice", "123 Rue A")
        abo = FakeAbonnement("Standard", "STANDARD")
        c.sAbonner(abo)
        self.assertFalse(c.demanderMaintenance("AA-123-AA"))
        self.assertFalse(c.demanderLivraison("AA-123-AA", "2025-11-27", "10:00", "123 Rue A"))
        self.assertFalse(c.demanderEntretien("AA-123-AA"))

    def test_incrementerFrequentation(self):
        """Test de l'incrémentation de la fréquentation."""
        c = Client("Alice", "123 Rue A")
        c.incrementerFrequentation()
        c.incrementerFrequentation()
        self.assertEqual(c.getNbFrequentation(), 2)

    def test_repr(self):
        """Test de la représentation textuelle (__repr__)."""
        c = Client("Alice", "123 Rue A")
        c.nouvelleVoiture("AA-123-AA", 1.5, 4.2)
        attendu = "<Client nom=Alice, adresse=123 Rue A, abonne=False, premium=False, voitures=1>"
        self.assertEqual(repr(c), attendu)


if __name__ == "__main__":
    unittest.main()
