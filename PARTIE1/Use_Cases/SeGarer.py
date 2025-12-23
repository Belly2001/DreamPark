from datetime import datetime
from PARTIE1.Models.Ticket import Ticket


def se_garer(parking, voiture, client=None):
    """
    UC : Se garer
    - Utilise un parking existant (déjà configuré avec des places)
    - Gère l'arrivée d'une voiture et génère un ticket
    """
    placement = parking.garerVoiture(voiture, dateArrivee=datetime.now())

    ticket = Ticket(
        idTicket=f"T-{placement.place.numero}-{voiture.immatriculation}",
        numeroPlace=placement.place.numero
    )
    return ticket
