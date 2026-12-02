"""Joueur : sa voiture et sa progression dans la course."""


class Joueur:
    """Le joueur, sa voiture et où il en est.

    Les blocs du circuit (model/block.py) ne connaissent que la voiture :
    ils appellent car.progress.pass_checkpoint(...) et
    car.progress.cross_finish(...). 
    La voiture est reliée à son joueur par car.set_joueur(), dans GameModel.spawn_car().

    Attributes
    ----------
    numero : int
        Le numéro du joueur (1 ou 2).
    car : Car
        La voiture du joueur.
    laps : int
        Le nombre de tours terminés.
    next_checkpoint : int
        Le numéro du prochain point de passage à franchir (0 = 'a',
        1 = 'b'...). C'est aussi le nombre de points franchis pendant
        le tour en cours.
    last_checkpoint : tuple[float, float]
        La position (en pixels) où la voiture réapparaît si elle tombe
        dans le vide : la case de départ, puis le dernier point de passage.
    last_angle : float
        La direction (en degrés) de la voiture à la réapparition.
    current_tile : Tile | None
        La case où se trouvait la voiture à la frame précédente.
    """

    def __init__(self, numero: int, car, pos_depart: tuple[float, float]):
        """Crée le joueur et le relie à sa voiture.

        Parameters
        ----------
        numero : int
            Numéro du joueur (1 ou 2).
        car : Car
            Voiture du joueur.
        start_position : tuple[float, float]
            Centre de la case de départ, en pixels. Sert de point de
            réapparition tant qu'aucun point de passage n'a été franchi.
        """
        self.numero = numero
        self.car = car
        self.laps = 0
        self.next_checkpoint = 0
        self.last_checkpoint = pos_depart
        self.current_tile = None # utilisé par Course.check_tile
        self.last_angle = car.angle # direction de départ, pour une réapparition avant le premier point


    def pass_checkpoint(self, index: int, position: tuple[float, float]) -> None:
        """Valide un point de passage (appelée par un bloc 'C').

        Les points se franchissent dans l'ordre a, b, c... Un point ne
        compte que si c'est le prochain attendu. Il devient alors le
        nouveau point de réapparition.
        """
        if index == self.next_checkpoint:
            self.next_checkpoint += 1
            self.last_checkpoint = position
            self.last_angle = round(self.car.angle/90) * 90  # angle de la voiture sauvagarder lors du passage arrondi à 0, 90, 180 ou 270 pour eviter les angles bizarres lors de la reapparition

    def cross_finish(self, nb_checkpoint: int) -> None:
        """Passage sur la ligne d'arrivée (appelée par un bloc 'L').

        Le tour compte seulement si tous les points de passage ont été
        franchis. On repart alors de zéro pour le tour suivant.
        """
        if self.next_checkpoint == nb_checkpoint:
            self.laps += 1
            self.next_checkpoint = 0