from datetime import datetime

class Acces:
    """
    Point d'accès relié à un Parking, avec caméra, borne, panneau.

    Attributs
    ---------
    idAcces : str
        Identifiant de l'accès.
    parking : Parking
        Référence vers le parking.
    camera : Camera | None
        Caméra de lecture de plaque (optionnelle).
    borne : BorneTicket | None
        Borne de ticket/paiement (optionnelle).
    panneau : PanneauAffichage | None
        Panneau d'information (optionnel).
    barriereFermee : bool
        État de la barrière.
    """

    def __init__(self, idAcces, parking, camera=None, borne=None, panneau=None):
        self.idAcces = idAcces
        self.parking = parking
        self.camera = camera
        self.borne = borne
        self.panneau = panneau
        self.barriereFermee = True

    # ----- Barrière -----

    def ouvrirBarriere(self):
        self.barriereFermee = False

    def fermerBarriere(self):
        self.barriereFermee = True

    # ----- Scénarios -----

    def admettreEntree(self, client, voiture, dateArrivee=None):
        """
        Entrée d'un véhicule :
        - caméra lit la plaque (si présente)
        - parking gare la voiture (création Placement)
        - borne délivre un ticket (si présente)
        - panneau affiche les places libres (si présent)
        - barrière s'ouvre puis se referme
        """
        if self.camera is not None:
            plaque = self.camera.capturerPlaque(voiture)
        else:
            plaque = voiture.immatriculation

        placement = self.parking.garerVoiture(
            voiture,
            dateArrivee if dateArrivee is not None else datetime.now()
        )
        if placement is None:
            return f"[ACCES {self.idAcces}] ENTREE refusée : aucune place"

        if self.borne is not None:
            ticket = self.borne.delivrerTicket(client)
        else:
            ticket = "T-NA"

        if self.panneau is not None:
            _ = self.panneau.afficherPlacesDisponibles(self.parking)

        self.ouvrirBarriere()
        message = (
            f"[ACCES {self.idAcces}] ENTREE plaque={plaque} "
            f"-> place {placement.getPlace().getNumero()} | ticket={ticket}"
        )
        self.fermerBarriere()
        return message

    def enregistrerSortie(self, numeroPlace, client, dateSortie=None):
        """
        Sortie d'un véhicule :
        - parking libère la place (clôture Placement)
        - calcul du montant
        - paiement via borne (si présente)
        - barrière s'ouvre puis se referme
        """
        placement = self.parking.libererPlace(
            numeroPlace,
            dateSortie if dateSortie is not None else datetime.now()
        )
        if placement is None:
            return f"[ACCES {self.idAcces}] SORTIE refusée : place {numeroPlace} libre"

        montant = self.parking.calculerMontant(placement)

        if self.borne is not None:
            paiement = self.borne.proposerPaiement(montant)
        else:
            paiement = f"Montant à payer : {montant} € (pas de borne)"

        self.ouvrirBarriere()
        message = (
            f"[ACCES {self.idAcces}] SORTIE place={numeroPlace} | {paiement}"
        )
        self.fermerBarriere()
        return message
