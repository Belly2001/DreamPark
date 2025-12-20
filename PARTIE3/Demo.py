from datetime import datetime, timedelta

from Models.Statistiques import Statistiques
from Models.Parking import Parking
from Models.Place import Place
from Models.Voiture import Voiture

# Initialisation
parking = Parking("DreamPark", 2.0)
stats = Statistiques()

# Création d'une place
place = Place(numero=1, niveau=0, longueur=5, hauteur=2)
parking.ajouterPlace(place)

# Création d'une voiture
voiture = Voiture("AB-123-CD", hauteur=1.8, longueur=4.5)

# Entrée de la voiture (il y a 3 heures)
date_entree = datetime.now() - timedelta(hours=3)
placement = parking.garerVoiture(voiture, date_entree)

# Sortie de la voiture
placement_termine = parking.libererPlace(1)
montant = parking.calculerMontant(placement_termine)

# Enregistrement des statistiques
stats.enregistrer_sortie(placement_termine, montant)

# Affichage des statistiques
print("Nombre de voitures :", stats.nombre_voitures())
print("Chiffre d'affaires :", stats.chiffre_affaires())
print("Durée moyenne :", stats.duree_moyenne())
