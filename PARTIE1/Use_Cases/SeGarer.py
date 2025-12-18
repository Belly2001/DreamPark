# SeGarer.py
# --------- Domaines de base ---------
class Voiture:
    def __init__(self, immatriculation, longueur, hauteur):
        self.immatriculation = immatriculation
        self.longueur = longueur
        self.hauteur = hauteur


class Client:
    def __init__(self, abonne=False):
        self.abonne = abonne

    def est_abonne(self):
        return self.abonne


class Place:
    def __init__(self, numero, longueur, hauteur):
        self.numero = numero
        self.longueur = longueur
        self.hauteur = hauteur
        self.occupee = False

    def est_disponible(self):
        return not self.occupee

    def peut_accueillir(self, voiture):
        return (voiture.longueur <= self.longueur) and (voiture.hauteur <= self.hauteur)

    def occuper(self):
        self.occupee = True

    def liberer(self):
        self.occupee = False


class Parking:
    def __init__(self, places):
        # places : liste de Place
        self.places = places

    def chercher_place_disponible(self, voiture):
        # Politique: first-fit
        for p in self.places:
            if p.est_disponible() and p.peut_accueillir(voiture):
                return p
        return None


# --------- Capteurs / Bornes / Actionneurs ---------

class Camera:
    def analyser_voiture(self, voiture):
        # Ici on « valide » simplement. (Placeholder Partie 1)
        return voiture


class BorneTicket:
    def delivrer_ticket(self, place, voiture, client):
        # Pour rester très simple, on retourne juste une chaîne.
        # (Plus tard: objet Ticket avec date, etc.)
        return f"TICKET|place={place.numero}|imma={voiture.immatriculation}|abonne={client.est_abonne()}"


class Teleporteur:
    def transporter(self, voiture, place):
        # On simule le transport en marquant la place occupée.
        place.occuper()


# --------- Orchestrateur du scénario « Se garer » ---------

class Acces:
    MSG_PLEIN = "Aucune place disponible pour votre véhicule"

    def __init__(self, parking, camera, borne, teleporteur):
        self.parking = parking
        self.camera = camera
        self.borne = borne
        self.teleporteur = teleporteur

    def se_garer(self, voiture, client):
        # 1) caméra
        self.camera.analyser_voiture(voiture)

        # 2) chercher place
        place = self.parking.chercher_place_disponible(voiture)
        if place is None:
            return self.MSG_PLEIN

        # 3) logiques abonné / non abonné (placeholders)
        if client.est_abonne():
            pass  # proposer services (livraison/entretien/maintenance) → plus tard
        else:
            pass  # demander paiement + proposer abonnement → plus tard

        # 4) délivrer ticket
        ticket = self.borne.delivrer_ticket(place, voiture, client)

        # 5) activer le téléporteur
        self.teleporteur.transporter(voiture, place)

        return ticket


# --------- Démo minimale ---------
if __name__ == "__main__":
    places = [
        Place(1, 4.5, 1.9),
        Place(2, 4.0, 1.7),
        Place(3, 5.0, 2.0),
    ]
    parking = Parking(places)
    acces = Acces(parking, Camera(), BorneTicket(), Teleporteur())

    # Cas succès
    v1 = Voiture("AB-123-CD", 4.2, 1.6)
    c1 = Client(abonne=True)
    print(acces.se_garer(v1, c1))  # TICKET|...

    # Cas échec (trop grand → aucune place compatible)
    v2 = Voiture("EF-456-GH", 6.0, 2.5)
    c2 = Client(abonne=False)
    print(acces.se_garer(v2, c2))  # "Aucune place disponible..."
    
