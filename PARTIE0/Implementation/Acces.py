# Acces.py
class Acces:
    """
    Cette classe représente un point d’accès (entrée ou sortie) du parking DreamPark.

    Un accès orchestre les interactions entre :
    - une caméra (lecture de plaque / mesures),
    - une borne (ticket / paiement),
    - un téléporteur (déplacement logique du véhicule),
    - un panneau (information client),
    - et le parking (réservation/occupation/libération des places).

    L’objectif est de modéliser le déroulement des use cases :
    - Se garer (entrée),
    - Reprendre sa voiture (sortie),
    - et éventuellement des variantes (services, abonnements…).
    """

    def __init__(self, idAcces, parking, camera=None, borne=None, panneau=None, teleporteur=None):
        """
        Constructeur de la classe Acces.

        Initialise un accès avec :
        - un identifiant,
        - une référence vers le parking,
        - et des composants optionnels (caméra, borne, panneau, téléporteur).

        Cette méthode sert uniquement à configurer l’accès.
        """
        pass

    # ----- Getters -----

    def getIdAcces(self):
        """Retourne l’identifiant de l’accès."""
        pass

    def getParking(self):
        """Retourne le parking associé à cet accès."""
        pass

    def getCamera(self):
        """Retourne la caméra de l’accès (ou None)."""
        pass

    def getBorne(self):
        """Retourne la borne de l’accès (ou None)."""
        pass

    def getPanneau(self):
        """Retourne le panneau de l’accès (ou None)."""
        pass

    def getTeleporteur(self):
        """Retourne le téléporteur de l’accès (ou None)."""
        pass

    # ----- Barrière -----

    def ouvrirBarriere(self):
        """
        Ouvre la barrière de l’accès.

        Dans une version simple, cette méthode ne fait que modifier un état interne.
        """
        pass

    def fermerBarriere(self):
        """
        Ferme la barrière de l’accès.

        Dans une version simple, cette méthode ne fait que modifier un état interne.
        """
        pass

    def estBarriereFermee(self):
        """
        Indique si la barrière est actuellement fermée.

        Retour
        ------
        bool
        """
        pass

    # ----- Use cases -----

    def admettreEntree(self, client, voiture, dateArrivee=None):
        """
        Réalise le use case « Se garer ».

        Rôle attendu (fonctionnel) :
        - la caméra identifie le véhicule (si présente),
        - le parking cherche/assigne une place compatible,
        - la borne délivre un ticket (si présente),
        - le téléporteur place la voiture sur la place (si présent),
        - le panneau affiche l’état des places (si présent),
        - la barrière s’ouvre puis se referme.

        Retour
        ------
        str : message de résultat (succès/refus), ou un objet Ticket selon votre modèle.
        """
        pass

    def enregistrerSortie(self, ticket, client=None, dateSortie=None):
        """
        Réalise le use case « Reprendre sa voiture ».

        Rôle attendu (fonctionnel) :
        - contrôle/lecture du ticket via la borne,
        - activation du téléporteur pour récupérer le véhicule,
        - libération de la place côté parking,
        - calcul du montant et paiement via la borne,
        - mise à jour de l’affichage,
        - ouverture/fermeture de la barrière.

        Retour
        ------
        str : message de résultat (ou tuple voiture/montant selon votre architecture).
        """
        pass

    def __repr__(self):
        """Retourne une représentation textuelle de l’accès (débogage)."""
        pass
