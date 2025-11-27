import unittest
from Implementation.Contrat import Contrat

# Objets factices pour Client et Abonnement
class FakeClient:
    def __init__(self, nom):
        self.nom = nom
    def getNom(self):
        return self.nom
    def __repr__(self):
        return f"<Client nom={self.nom}>"

class FakeAbonnement:
    def __init__(self, libelle):
        self.libelle = libelle
    def __repr__(self):
        return f"<Abonnement libelle={self.libelle}>"

class TestContrat(unittest.TestCase):

    def test_initialisation(self):
        """Test que les attributs sont correctement initialisés."""
        client = FakeClient("Alice")
        abo = FakeAbonnement("STANDARD")
        contrat = Contrat("2025-01-01", "2025-12-31", client, abo)

        self.assertEqual(contrat.getDateDebut(), "2025-01-01")
        self.assertEqual(contrat.getDateFin(), "2025-12-31")
        self.assertTrue(contrat.getEstEnCours())
        self.assertEqual(contrat.getClient(), client)
        self.assertEqual(contrat.getLibelle(), "STANDARD")

    def test_setters(self):
        """Test des setters setDateFin et setClient."""
        client1 = FakeClient("Alice")
        client2 = FakeClient("Bob")
        abo = FakeAbonnement("PREMIUM")
        contrat = Contrat("2025-01-01", "2025-12-31", client1, abo)

        contrat.setDateFin("2026-01-01")
        contrat.setClient(client2)

        self.assertEqual(contrat.getDateFin(), "2026-01-01")
        self.assertEqual(contrat.getClient(), client2)

    def test_rompreContrat(self):
        """Test que rompreContrat désactive le contrat."""
        client = FakeClient("Alice")
        abo = FakeAbonnement("STANDARD")
        contrat = Contrat("2025-01-01", "2025-12-31", client, abo)

        contrat.rompreContrat()
        self.assertFalse(contrat.getEstEnCours())

    def test_str(self):
        """Test de la méthode __str__."""
        client = FakeClient("Alice")
        abo = FakeAbonnement("STANDARD")
        contrat = Contrat("2025-01-01", "2025-12-31", client, abo)

        attendu = "Contrat STANDARD (2025-01-01 - 2025-12-31) : en cours"
        self.assertEqual(str(contrat), attendu)

        contrat.rompreContrat()
        attendu_rompu = "Contrat STANDARD (2025-01-01 - 2025-12-31) : rompu"
        self.assertEqual(str(contrat), attendu_rompu)

    def test_repr(self):
        """Test de la méthode __repr__."""
        client = FakeClient("Alice")
        abo = FakeAbonnement("STANDARD")
        contrat = Contrat("2025-01-01", "2025-12-31", client, abo)

        attendu = "<Contrat client=Alice, abonnement=STANDARD, debut=2025-01-01, fin=2025-12-31, actif=True>"
        self.assertEqual(repr(contrat), attendu)


if __name__ == "__main__":
    unittest.main()
