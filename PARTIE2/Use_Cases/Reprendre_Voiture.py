from datetime import datetime


def reprendre_voiture(parking, ticket, dateSortie=None):
    """
    Use case : Reprendre une voiture à partir d'un ticket.
    Retourne (voiture, montant, placement_termine).
    """
    numero_place = ticket.numeroPlace
    placement = parking.trouverPlacement(numero_place)

    if placement is None:
        raise Exception("Aucun placement actif associé à ce ticket")

    # On libère la place -> renvoie le placement terminé (dateFin posée)
    placement_termine = parking.libererPlace(numero_place, dateSortie or datetime.now())

    # Calcul du montant après clôture
    montant = parking.calculerMontant(placement_termine)

    return placement_termine.voiture, montant, placement_termine
