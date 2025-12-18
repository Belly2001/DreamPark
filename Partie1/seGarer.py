# dreampark_partie1.py
# Partie 1 – Réalisation du use case « Se garer »
# Conforme au diagramme d’activité (page 3) et aux consignes de la livraison Partie 1.
# Références: Projet DreamPark UT2J (diagrammes et méthode de travail).

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


# ---------- Domaines de base ----------

@dataclass
class Voiture:
    immatriculation: str
    longueur: float
    hauteur: float


@dataclass
class Client:
    abonne: bool = False

    def est_abonne(self) -> bool:
        return self.abonne


class Place:
    def __init__(self, numero: int, longueur: float, hauteur: float):
        self.numero = numero
        self.longueur = longueur
        self.hauteur = hauteur
        self.occupee = False

    def est_disponible(self) -> bool:
        return not self.occupee

    def peut_accueillir(self, voiture: Voiture) -> bool:
        return (
            voiture.longueur <= self.longueur and
            voiture.hauteur <= self.hauteur
        )

    def occuper(self) -> None:
        self.occupee = True

    def liberer(self) -> None:
        self.occupee = False


class Parking:
    """
    Collection de places. Politique d’allocation: first-fit (première place
    disponible compatible avec les dimensions du véhicule).
    """
    def __init__(self, places: List[Place]):
        self.places = places

    def chercher_place_disponible(self, voiture: Voiture) -> Optional[Place]:
        for p in self.places:
            if p.est_disponible() and p.peut_accueillir(voiture):
                return p
        return None


# ---------- Capteurs / Bornes / Actionneurs ----------

class Camera:
    """
    Dans la Partie 1, on se contente d’« analyser » (valider) et renvoyer la voiture.
    On pourrait extraire la plaque/l*h via OCR/vision plus tard (Parties suivantes).
    """
    def analyser_voiture(self, voiture: Voiture) -> Voiture:
        # Ici on pourrait vérifier des formats, lever des erreurs, etc.
        return voiture


@dataclass
class Ticket:
    place_numero: int
    issued_at: datetime
    immatriculation: str
    client_abonne: bool

    def __str__(self) -> str:
        return (f"Ticket(place={self.place_numero}, "
                f"date={self.issued_at.isoformat(timespec='seconds')}, "
                f"imma={self.immatriculation}, "
                f"abonne={self.client_abonne})")


class BorneTicket:
    def delivrer_ticket(self, place: Place, voiture: Voiture, client: Client) -> Ticket:
        return Ticket(
            place_numero=place.numero,
            issued_at=datetime.now(),
            immatriculation=voiture.immatriculation,
            client_abonne=client.est_abonne()
        )


class Teleporteur:
    """
    Actionne l’acheminement vers la place et marque la place occupée.
    """
    def transporter(self, voiture: Voiture, place: Place) -> None:
        # Dans un vrai système, on gérerait des états, des temps, des logs…
        place.occuper()


# ---------- Orchestrateur du scénario « Se garer » ----------

class Acces:
    """
    Orchestration du use case « Se garer » (diagramme d’activité).
    Étapes:
      1) Caméra : récupérer infos véhicule
      2) Demander statut client (abonné ?)
      3) Chercher place
          - si aucune → message d’échec
      4) (Abonné ?) : proposer services (placeholder Partie 1)
         (Non abonné) : demander mode de paiement / proposer abo (placeholder)
      5) Délivrer ticket
      6) Activer téléporteur
    """
    MSG_PLEIN = "Aucune place disponible pour votre véhicule"

    def __init__(self, parking: Parking, camera: Camera, borne: BorneTicket, teleporteur: Teleporteur):
        self.parking = parking
        self.camera = camera
        self.borne = borne
        self.teleporteur = teleporteur

    def se_garer(self, voiture: Voiture, client: Client):
        # 1) caméra : analyser véhicule
        self.camera.analyser_voiture(voiture)

        # 2) (statut client déjà disponible via client.est_abonne())

        # 3) chercher place
        place = self.parking.chercher_place_disponible(voiture)
        if place is None:
            # Branche « aucune place » (diagramme : afficher un message)
            return self.MSG_PLEIN

        # 4) logiques abonné / non abonné (placeholders Partie 1)
        if client.est_abonne():
            # proposer services: livraison/entretien/maintenance (Parties suivantes)
            pass
        else:
            # demander mode de paiement (CB ou espèce) + proposer abonnement (placeholder)
            pass

        # 5) délivrer ticket
        ticket = self.borne.delivrer_ticket(place, voiture, client)

        # 6) activer le téléporteur
        self.teleporteur.transporter(voiture, place)

        # Retourner le ticket (preuve de réussite)
        return ticket


# ---------- Démo minimale (exécutable) ----------
if __name__ == "__main__":
    # Création d’un parking de 3 places
    places = [
        Place(1, longueur=4.5, hauteur=1.9),
        Place(2, longueur=4.0, hauteur=1.7),
        Place(3, longueur=5.0, hauteur=2.0),
    ]
    parking = Parking(places)
    acces = Acces(
        parking=parking,
        camera=Camera(),
        borne=BorneTicket(),
        teleporteur=Teleporteur()
    )

    # Cas 1: succès
    v1 = Voiture("AB-123-CD", 4.2, 1.6)
    c1 = Client(abonne=True)
    res1 = acces.se_garer(v1, c1)
    print(res1)  # Ticket(...)

    # Cas 2: échec (aucune place compatible)
    v2 = Voiture("EF-456-GH", 6.0, 2.5)  # trop grand
    c2 = Client(abonne=False)
    res2 = acces.se_garer(v2, c2)
    print(res2)  # "Aucune place disponible pour votre véhicule"
