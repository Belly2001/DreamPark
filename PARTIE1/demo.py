from Models.Parking import Parking
from Models.Place import Place
from Models.Voiture import Voiture
from Use_Cases.SeGarer import se_garer

# 1) Créer le parking + ajouter des places
parking = Parking("DreamPark")
parking.ajouterPlace(Place(1, 4.5, 1.9))
parking.ajouterPlace(Place(2, 4.0, 1.7))
parking.ajouterPlace(Place(3, 5.0, 2.1))  # une place plus grande

# 2) Liste de voitures à garer
voitures = [
    Voiture("AA-111-AA", 4.0, 1.6),  # ok (place 2 ou 1)
    Voiture("BB-222-BB", 4.6, 1.8),  # ok (place 1 ou 3)
    Voiture("CC-333-CC", 5.2, 1.9),  # trop longue pour 1/2/3 -> peut échouer selon tes tailles
    Voiture("DD-444-DD", 3.8, 1.65), # ok si encore une place libre
]

# 3) On tente de garer chaque voiture
tickets = []
for v in voitures:
    try:
        ticket = se_garer(parking, v)
        tickets.append(ticket)
        print(f"[OK] {v.immatriculation} garée en place {ticket.numeroPlace} | ticket={ticket.idTicket}")
    except Exception as e:
        print(f"[ECHEC] {v.immatriculation} : {e}")

# 4) Petit récap
print("\n--- Récap ---")
print("Tickets générés :", len(tickets))
print("Placements actifs :", list(parking.placementsActifs.keys()))
