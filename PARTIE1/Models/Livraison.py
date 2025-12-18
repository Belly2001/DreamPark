from Implementation.Service import Service

class Livraison(Service):
    """
    Partie 0 — Spécification (squelette sans logique).
    Représente un service de livraison de véhicule réalisé par un voiturier.

    Attributs (spécification)
    -------------------------
    _voiturier : Optional[Voiturier]
        Voiturier chargé de la livraison (optionnel).
    """

    def __init__(
        self,
        date_demande: datetime,
        date_service: Optional[datetime] = None,
        rapport: Optional[str] = None,
        voiturier: Optional["Voiturier"] = None,
    ) -> None:
        """
        Initialisation — sans logique (Partie 0).

        Paramètres (spec)
        -----------------
        date_demande : datetime
            Date de la demande de livraison.
        date_service : Optional[datetime]
            Date prévue ou réalisée de la livraison.
        rapport : Optional[str]
            Rapport associé à la livraison (compte-rendu, remarques, etc.).
        voiturier : Optional[Voiturier]
            Voiturier chargé de la livraison (optionnel).
        """
        pass

    def effectuerLivraison(self, voiturier: Optional["Voiturier"] = None) -> None:
        """
        Effectue la livraison avec un voiturier donné (spécification).

        Pré-conditions (spec) :
            - Un voiturier est défini (en paramètre ou déjà associé).
        Post-conditions (spec) :
            - La livraison est tracée dans le rapport.
        """
        pass

    def getvoiturier(self) -> Optional["Voiturier"]:
        """
        Retourne le voiturier chargé de la livraison (ou None).
        """
        pass

    def setvoiturier(self, voiturier: Optional["Voiturier"]) -> None:
        """
        Modifie le voiturier chargé de la livraison.
        """
        pass

    def __repr__(self) -> str:
        """
        Représentation textuelle (spécification).
        """
        pass


# ----- Stub Partie 0 -----
class Voiturier:
    """Stub minimal pour éviter les imports pendant la Partie 0."""
    pass
