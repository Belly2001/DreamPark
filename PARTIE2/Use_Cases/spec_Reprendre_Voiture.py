def reprendre_voiture(ticket, dateSortie=None):
    """
    Use case : Reprendre la voiture.

    Ce cas d’utilisation permet à un client de récupérer son véhicule
    à la sortie du parking DreamPark à partir d’un ticket valide.

    Le scénario de base est le suivant :
    - le client présente un ticket de parking ;
    - le système identifie la place associée à ce ticket ;
    - le placement actif correspondant est retrouvé ;
    - la durée de stationnement est calculée ;
    - le montant dû est déterminé ;
    - la place est libérée ;
    - la voiture est restituée au client.

    Ce use case ne gère ni l’interface utilisateur ni le paiement.
    Il se concentre uniquement sur la logique applicative, en s’appuyant
    sur les classes métier du système (Parking, Placement, Voiture).

    Paramètres
    ----------
    ticket : Ticket
        Ticket présenté par le client à la sortie du parking.
    dateSortie : datetime, optionnel
        Date et heure de sortie du véhicule. Si non fournie, la date
        courante est utilisée.

    Retour
    ------
    tuple
        Un couple (voiture, montant) où :
        - voiture est l’objet Voiture restitué au client ;
        - montant est le coût total du stationnement.

    Exceptions
    ----------
    Exception
        Levée si aucun placement actif ne correspond au ticket fourni.
    """
    pass
