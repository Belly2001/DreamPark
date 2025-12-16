import unittest
from Camera import Camera


# Double minimal pour une voiture
class FakeVoiture:
    def __init__(self, immatriculation, hauteur, longueur):
        self.immatriculation = immatriculation
        self.hauteur = hauteur
        self.longueur = longueur


class TestCamera(unittest.TestCase):

    def test_getters(self):
        cam = Camera(idCamera="CAM-01", zone="ACCES_NORD")
        self.assertEqual(cam.getIdCamera(), "CAM-01")
        self.assertEqual(cam.getZone(), "ACCES_NORD")

    def test_getters_zone_none(self):
        cam = Camera(idCamera="CAM-02")  # zone par défaut = None
        self.assertEqual(cam.getIdCamera(), "CAM-02")
        self.assertIsNone(cam.getZone())

    def test_capturer_plaque(self):
        cam = Camera("CAM-03", "ACCES_SUD")
        v = FakeVoiture("AB-123-CD", 1.45, 4.20)
        self.assertEqual(cam.capturerPlaque(v), "AB-123-CD")

    def test_capturer_mesures(self):
        cam = Camera("CAM-04")
        v = FakeVoiture("ZZ-999-ZZ", 1.60, 4.50)
        mesures = cam.capturerMesuresVehicule(v)
        self.assertEqual(mesures, {"hauteur": 1.60, "longueur": 4.50})

    def test_repr(self):
        cam = Camera("CAM-05", "PORTAIL")
        r = repr(cam)
        self.assertIn("Camera", r)
        self.assertIn("CAM-05", r)
        self.assertIn("PORTAIL", r)


if __name__ == "__main__":
    unittest.main()
