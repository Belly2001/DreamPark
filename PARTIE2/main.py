from Controllers.console_controller import ConsoleController
from Views.console_view import ConsoleView

if __name__ == "__main__":
    view = ConsoleView()
    controller = ConsoleController(view)

    view.afficher_message("=== DreamPark – Reprendre une voiture ===")
    controller.reprendre_voiture()
