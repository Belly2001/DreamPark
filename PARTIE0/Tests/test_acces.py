import unittest
from datetime import datetime
from Acces import Acces

# ----- Doubles très simples -----

class FakePlace:
    def __init__(self, numero): self.numero = numero
    def getNumero(self): return self.numero

class FakePlacement:
    def __init__(self, numero_place):
        self._place = FakePlace(numero_place)
        self._debut = datetime(2025, 1, 1, 10, 0, 0)
        self._fin = datetime(2025, 1, 1, 11, 0, 0)
    def getPlace(self): return self._place
    def getDateDebut(self): return self._debut
    def getDateFin(self): return self._fin

class FakeParkingOK:
    def __init__(self, place_num=12, montant=4.5):
        self.place_num = place_num
        self.montant = montant
    def garerVoiture(self, voiture, dateArrivee): return FakePlacement(self.place_num)
    def libererPlace(self, numeroPlace, dateSortie): return FakePlacement(numeroPlace)
    def calculerMontant(self, placement): return float(self.montant)

class FakeParkingNoPlace:
    def garerVoiture(self, voiture, dateArrivee): return None
    def libererPlace(self, numeroPlace, dateSortie): return None
    def calculerMontant(self, placement): return 0.0

class FakeCamera:
    def __init__(self, plaque): self.plaque = plaque
    def capturerPlaque(self, voiture): return self.plaque

class FakeBorne:
    def __init__(self, ticket="T-1"): self.ticket = ticket
    def delivrerTicket(self, client): return self.ticket
    def proposerPaiement(self, montant): return f"Paiement accepté : {montant:.2f} €"

class FakePanneau:
    def afficherPlacesDisponibles(self, parking): return "Places disponibles : X"

class FakeVoiture:
    def __init__(self, immat): self.immatriculation = immat

class FakeClient:
    def __init__(self, cid): self.idClient = cid


# ----- Tests -----

class TestAccesSimple(unittest.TestCase):

    def test_entree_ok(self):
        acces = Acces(
            idAcces="A1",
            parking=FakeParkingOK(place_num=27),
            camera=FakeCamera("AB-123-CD"),
            borne=FakeBorne("T-OK"),
            panneau=FakePanneau()
        )
        msg = acces.admettreEntree(FakeClient("C1"), FakeVoiture("AB-123-CD"))
        self.assertIn("[ACCES A1] ENTREE", msg)
        self.assertIn("plaque=AB-123-CD", msg)
        self.assertIn("place 27", msg)
        self.assertIn("ticket=T-OK", msg)
        self.assertTrue(acces.barriereFermee)

    def test_entree_aucune_place(self):
        acces = Acces("A2", parking=FakeParkingNoPlace(), camera=FakeCamera("ZZ-999-ZZ"))
        msg = acces.admettreEntree(FakeClient("C2"), FakeVoiture("ZZ-999-ZZ"))
        self.assertEqual(msg, "[ACCES A2] ENTREE refusée : aucune place")
        self.assertTrue(acces.barriereFermee)

    def test_sortie_ok(self):
        acces = Acces("A3", parking=FakeParkingOK(place_num=12, montant=3.0), borne=FakeBorne())
        msg = acces.enregistrerSortie(numeroPlace=12, client=FakeClient("C3"))
        self.assertIn("[ACCES A3] SORTIE place=12", msg)
        self.assertIn("Paiement accepté : 3.00 €", msg)
        self.assertTrue(acces.barriereFermee)

    def test_sortie_place_libre(self):
        acces = Acces("A4", parking=FakeParkingNoPlace())
        msg = acces.enregistrerSortie(numeroPlace=99, client=FakeClient("C4"))
        self.assertEqual(msg, "[ACCES A4] SORTIE refusée : place 99 libre")
        self.assertTrue(acces.barriereFermee)


if __name__ == "__main__":
    unittest.main()
