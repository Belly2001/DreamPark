import unittest
from Teleporteur import Teleporteur


# Doubles très simples
class FakeVoiture:
    def __init__(self, immatriculation):
        self.immatriculation = immatriculation

class FakePlace:
    def __init__(self, numero):
        self._numero = numero
    def getNumero(self):
        return self._numero


class TestTeleporteur(unittest.TestCase):

    def test_getter(self):
        tp = Teleporteur("TP-999")
        self.assertEqual(tp.getIdTeleporteur(), "TP-999")

    def test_teleporter_vers_place(self):
        tp = Teleporteur("TP-001")
        v = FakeVoiture("AB-123-CD")
        p = FakePlace(27)
        msg = tp.teleporterVersPlace(v, p)
        self.assertEqual(msg, "[TP-001] Voiture 'AB-123-CD' assignée à la place 27")

    def test_retirer_de_la_place(self):
        tp = Teleporteur("TP-002")
        p = FakePlace(12)
        msg = tp.retirerDeLaPlace(p)
        self.assertEqual(msg, "[TP-002] Véhicule retiré de la place 12")

    def test_repr(self):
        tp = Teleporteur("TP-777")
        r = repr(tp)
        self.assertIn("Teleporteur", r)
        self.assertIn("TP-777", r)


if __name__ == "__main__":
    unittest.main()
