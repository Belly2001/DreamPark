from datetime import datetime
from PARTIE1.Models.Parking import Parking


def reprendre_voiture(ticket, dateSortie=None):
    """
    Implémentation du use case : Reprendre la voiture.
    """

    # Récupération du parking (Singleton)
    parking = Parking(None, None)

    numero_place = ticket.getNumeroPlace()
    placements_actifs = parking.getPlacementsActifs()

    if numero_place not in placements_actifs:
        raise Exception("Aucun placement actif associé à ce ticket")

    placement = placements_actifs[numero_place]

    # Calcul du montant dû
    montant = parking.calculerMontant(placement)

    # Libération de la place
    parking.libererPlace(numero_place, dateSortie or datetime.now())

    voiture = placement.getVoiture()

    return voiture, montant
