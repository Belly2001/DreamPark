import unittest
from time import sleep
from BorneTicket import BorneTicket


# Double minimal pour le client
class FakeClient:
    def __init__(self, cid):
        self.idClient = cid


class TestBorneTicket(unittest.TestCase):

    def test_getters(self):
        b = BorneTicket("BR-01", enService=True)
        self.assertEqual(b.getIdBorne(), "BR-01")
        self.assertTrue(b.getEnService())

    def test_delivrer_ticket_format(self):
        b = BorneTicket("BR-02")
        c = FakeClient("C123")
        tid = b.delivrerTicket(c)
        # Format attendu: T-BR-02-C123-YYYYMMDDHHMMSS
        self.assertTrue(tid.startswith("T-BR-02-C123-"))
        # L'horodatage change dans le temps : on vérifie juste la longueur globale minimale
        self.assertGreaterEqual(len(tid), len("T-BR-02-C123-20240101000000"))

    def test_delivrer_ticket_unique(self):
        b = BorneTicket("BR-03")
        c = FakeClient("C9")
        t1 = b.delivrerTicket(c)
        sleep(1)  # pour s'assurer d'un timestamp différent
        t2 = b.delivrerTicket(c)
        self.assertNotEqual(t1, t2)

    def test_imprimer_ticket(self):
        b = BorneTicket("BR-04")
        msg = b.imprimerTicket("T-XYZ-1")
        self.assertEqual(msg, "Ticket imprimé : T-XYZ-1")

    def test_proposer_paiement_ok(self):
        b = BorneTicket("BR-05", enService=True)
        self.assertEqual(b.proposerPaiement(3), "Paiement accepté : 3.00 €")
        self.assertEqual(b.proposerPaiement(2.5), "Paiement accepté : 2.50 €")

    def test_proposer_paiement_hors_service(self):
        b = BorneTicket("BR-06", enService=False)
        self.assertEqual(b.proposerPaiement(10), "Borne hors service")

    def test_repr(self):
        b = BorneTicket("BR-07", enService=True)
        r = repr(b)
        self.assertIn("BorneTicket", r)
        self.assertIn("BR-07", r)
        self.assertIn("True", r)


if __name__ == "__main__":
    unittest.main()
