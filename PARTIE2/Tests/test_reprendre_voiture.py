import unittest
from datetime import datetime, timedelta

from implementation.parking import Parking
from implementation.place import Place
from implementation.voiture import Voiture
from implementation.ticket import Ticket
from use_cases.reprendre_voiture import reprendre_voiture


class TestReprendreVoiture(unittest.TestCase):

    def setUp(self):
        """
        Prépare un environnement de test minimal :
        - un parking,
        - une place,
        - une voiture,
        - un placement actif,
        - un ticket valide.
        """
        # Initialisation du parking (Singleton)
        self.parking = Parking("DreamPark", 2.0)

        # Création d’une place
        self.place = Place(numero=1, niveau=0, longueur=5, hauteur=2)
        self.parking.ajouterPlace(self.place)

        # Création d’une voiture
        self.voiture = Voiture("AB-123-CD", hauteur=1.8, longueur=4.5)

        # Garer la voiture il y a 2 heures
        date_entree = datetime.now() - timedelta(hours=2)
        self.placement = self.parking.garerVoiture(self.voiture, date_entree)

        # Ticket associé à la place
        self.ticket = Ticket("T-1", self.place.getNumero())

    def test_reprendre_voiture_cas_nominal(self):
        """
        Vérifie que la restitution d’une voiture avec un ticket valide
        fonctionne correctement.
        """
        voiture, montant = reprendre_voiture(self.ticket)

        self.assertEqual(voiture, self.voiture)
        self.assertGreater(montant, 0)
        self.assertTrue(self.place.getEstlibre())

    def test_reprendre_voiture_ticket_invalide(self):
        """
        Vérifie qu’une exception est levée si le ticket ne correspond
        à aucun placement actif.
        """
        ticket_invalide = Ticket("T-999", 999)

        with self.assertRaises(Exception):
            reprendre_voiture(ticket_invalide)


if __name__ == "__main__":
    unittest.main()
