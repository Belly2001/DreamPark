def test_se_garer():
    """
    Spécification des tests du use case : Se garer.

    Objectif
    --------
    Vérifier que le système permet de garer une voiture si une place
    compatible est disponible, et qu’il refuse l’entrée sinon.

    Cas de test
    -----------
    1. Cas nominal :
       - Une place compatible est disponible.
       - Une voiture arrive.
       - Un ticket est délivré.

    2. Cas d’erreur :
       - Aucune place compatible n’est disponible.
       - Une exception est levée.

    Préconditions
    -------------
    - Le parking est initialisé avec des places.

    Postconditions
    --------------
    - En cas de succès, la place est occupée.
    - En cas d’échec, l’état du parking reste inchangé.
    """
    pass