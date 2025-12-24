from PARTIE4.Controllers.console_controller import ConsoleController
from PARTIE4.Views.Console_view import ConsoleView

from PARTIE1.Models.Parking import Parking
from PARTIE1.Models.Place import Place


def initialiser_parking():
    parking = Parking("DreamPark")

    numero = 1

    # -------------------------
    # Niveau 0 : petites places
    # -------------------------
    for _ in range(8):   # 8 places
        parking.ajouterPlace(Place(numero, 4.0, 1.7))
        numero += 1

    # -------------------------
    # Niveau 1 : places moyennes
    # -------------------------
    for _ in range(7):   # 7 places
        parking.ajouterPlace(Place(numero, 4.5, 1.9))
        numero += 1

    # -------------------------
    # Niveau 2 : grandes places
    # -------------------------
    for _ in range(5):   # 5 places
        parking.ajouterPlace(Place(numero, 5.0, 2.2))
        numero += 1

    # Total = 8 + 7 + 5 = 20 places
    return parking


def main():
    parking = initialiser_parking()

    view = ConsoleView()
    controller = ConsoleController(parking, view)

    while True:
        view.afficher_titre()
        view.afficher_menu()

        choix = view.demander_choix()

        if choix == "1":
            controller.entrer_voiture()
        elif choix == "2":
            controller.sortir_voiture()
        elif choix == "3":
            controller.afficher_statistiques()
        elif choix == "4":
            print("Au revoir 👋")
            break
        else:
            print("Choix invalide")


if __name__ == "__main__":
    main()
