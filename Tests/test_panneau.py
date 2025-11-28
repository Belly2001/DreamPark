import unittest

# Import de la classe à tester
# Si le fichier s'appelle PanneauAffichage.py et est dans le même dossier :
from PanneauAffichage import PanneauAffichage


class FakeParking:
    """
    Double de test très simple pour simuler un Parking.
    Fournit uniquement ce que PanneauAffichage utilise :
    - compterPlacesDisponibles()
    - getTarifHoraire()
    """
    def __init__(self, nb_libres=0, tarif=2.5):
        self._nb_libres = nb_libres
        self._tarif = tarif

    def compterPlacesDisponibles(self):
        return self._nb_libres

    def getTarifHoraire(self):
        return self._tarif


class TestPanneauAffichage(unittest.TestCase):
    def test_getters(self):
        p = PanneauAffichage(idPanneau="PAN-01", nom="Entrée Nord")
        self.assertEqual(p.getIdPanneau(), "PAN-01")
        self.assertEqual(p.getNom(), "Entrée Nord")

    def test_getters_nom_none(self):
        p = PanneauAffichage(idPanneau="PAN-02")
        self.assertEqual(p.getIdPanneau(), "PAN-02")
        self.assertIsNone(p.getNom())

    def test_afficher_places_disponibles(self):
        parking = FakeParking(nb_libres=7, tarif=2.5)
        p = PanneauAffichage("PAN-03", "Sortie")
        self.assertEqual(p.afficherPlacesDisponibles(parking), "Places disponibles : 7")

    def test_afficher_tarifs_formattage_2_decimales(self):
        parking = FakeParking(nb_libres=0, tarif=2.5)
        p = PanneauAffichage("PAN-04", "Info")
        self.assertEqual(p.afficherTarifs(parking), "Tarif horaire : 2.50 €/h")

        parking2 = FakeParking(nb_libres=0, tarif=3)
        self.assertEqual(p.afficherTarifs(parking2), "Tarif horaire : 3.00 €/h")

        parking3 = FakeParking(nb_libres=0, tarif=0)
        self.assertEqual(p.afficherTarifs(parking3), "Tarif horaire : 0.00 €/h")

    def test_afficher_message(self):
        p = PanneauAffichage("PAN-05", "Hall")
        self.assertEqual(p.afficherMessage("Bienvenue"), "[PANNEAU PAN-05] Bienvenue")

    def test_repr(self):
        p = PanneauAffichage("PAN-06", "Principal")
        r = repr(p)
        self.assertIn("PanneauAffichage", r)
        self.assertIn("PAN-06", r)
        self.assertIn("Principal", r)


if __name__ == "__main__":
    unittest.main()
