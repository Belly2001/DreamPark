
from __future__ import annotations
from typing import Optional
from datetime import datetime
from Implementation.Service import Service

class Maintenance(Service):
    """
    Partie 0 — Spécification (squelette sans logique).
    Représente un service de maintenance effectué sur un véhicule.

    Exemples : révision, réparation, contrôle technique interne, etc.

    Attributs (spécification)
    -------------------------
    _type_maintenance : Optional[str]
        Type de maintenance (optionnel).
    """

    def __init__(
        self,
        date_demande: datetime,
        date_service: Optional[datetime] = None,
        rapport: Optional[str] = None,
        type_maintenance: Optional[str] = None,
    ) -> None:
        """Initialisation — sans logique (Partie 0)."""
        pass

    def effectuerMaintenance(self) -> None:
        """
        Effectue la maintenance (spécification).
        Post-condition (spec) : la trace/rapport est mis à jour.
        """
        pass

    def gettypeMaintenance(self) -> Optional[str]:
        """Retourne le type de maintenance (ou None)."""
        pass

    def settypeMaintenance(self, type_maintenance: Optional[str]) -> None:
        """Modifie le type de maintenance."""
        pass

    def __repr__(self) -> str:
        """Représentation textuelle (spécification)."""
        pass
