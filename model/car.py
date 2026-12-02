import pygame
import math
from constants import (CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE, CAR_DECELERATION, CAR_TURN_SPEED, MAX_SPEED)
#Imports des cstes pr le drift
from constants import (SPEED_MIN, STEERING_MIN, MAX_SPEED, MAX_REVERSE, AIR_FRICTION, K_NRML, K_DRIFT, TERRAIN_STATS)
from model.terrain import Terrain


class Car:
    """
    Voiture de course.
    La classe definie les positions x et y de la voiture.
    Elle définie sa vitesse et son angle de braquage en degrés.
    Elle à un sprite : rectangle de couleur qui tourne (avant d'etre afficher)
    Gère la physique de la voiture

    Attributes
    ----------
    x : float
        Position de la voiture sur l'axe des abscisse (horizontale) en pixels
    y : float
        Position de la voiture sur l'axe des ordonnées (verticale) en pixels
    speed : float
        Vitesse de la voiture (avance si elle est >0 et recule si <0) (vitesse longitudinale)
    angle : float
        Orientation de la voiture en degrés. ###Direction vers laquelle la voiture est orientée
    sprite : pygame.Surface
        Forme de base / d'origine de la voiture
    velocity_angle : float
        Représente l'angle de la trajectoire (réelle) de le voiture
    steering : int
        Direction du "volant" commande du joueur (Ne tourne pas = 0, Tourne à gauche = -1, Tourne à droite = 1)
    drift_intensity : float
        Indique l'intensité du drift (facteur de vitesse * |steering|)
    drifting : bool
        Indique si la voiture dérape ou pas
    """

    def __init__(self, start_col: int, start_row: int, couleur):
        """
        Création d'une voiture au centre d'une case de la grille.

        Parameters
        ----------
        start_col : int
            Numéro de la colonne de départ
        start_row : int
            Numéro de la ligne de départ
        couleur : tuple of int, optional
            Couleur de la voiture en RGB
        """
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: float = 0.0 #indique à quelle vitesse la voiture avance ou recule, mais pas la direction dans laquelle elle se déplace sur l'écran.
        self.angle: float = 0.0 #représente toujours la direction vers laquelle la voiture pointe, même si elle est en train de glisser latéralement.
        self.sprite = self.build_sprite(couleur)
        #Param pr le drift
        self.velocity_angle: float = 0.0 #Direction dans laquelle la voiture se déplace réellement
        self.steering : int = 0 #Direction du volant, gauche, droite ou neutre
        self.drift_intensity: float = 0.0  #Intensité du drift
        self.drifting = False

        #details de la voiture durant la course
        self.progress = None  #variable demander dans block.py, le progress de la voiture est le joueur qui la conduit
        self.boost_timer = 0        # frames de boost restantes
        self.boost_strength = 0.0   # vitesse ajoutée à chaque frame de boost

    def set_joueur(self, joueur) -> None:
        """Relie la voiture au joueur qui la conduit.

        Les blocs du circuit passent par car.progress pour trouver le
        joueur (valider un point de passage, compter un tour), et
        respawn() l'utilise pour retrouver le dernier point de passage.

        Parameters
        ----------
        joueur : Joueur
            Le joueur qui conduit cette voiture.
        """
        self.progress = joueur

    def accelerate(self) -> None:
        """
        Augmente la vitesse de la voiture de "CAR_ACCELERATION"
        """
        self.speed = min(self.speed + CAR_ACCELERATION, MAX_SPEED)

    #implement deceleration and reverse methods
    def decelerate(self) -> None:
        """
        Diminue la vitesse de la voiture de "CAR_DECELERATION"
        """
        self.speed = max(self.speed - CAR_DECELERATION, MAX_REVERSE)

    # Implémentation des virages : Tourner à droite/gauche
    def turn(self, direction: int) -> None:
        """
        Méthode permettant de faire tourner la voiture et mémorise le braquage du volant.
        l'angle de la voiture change en fonction de la direction (gauche : 1 et droite : -1) 
        à la même vitesse que accel et decel
        consigne : Tourner à gauche : augmente l’angle de braquage et Tourner à droite : diminue l’angle
        """
        self.steering = direction #Mémorisation de la direction (input joueur)

        if self.speed > 0.1:
            self.angle += direction * CAR_TURN_SPEED
        elif self.speed < -0.1:
            self.angle -= direction * CAR_TURN_SPEED
        
        """ Code de base fonctionne tres bien avec Drive mais pas Reverse
        if self.speed != 0 : # Pour éviter de tourner sur place
        self.angle += direction #* CAR_TURN_SPEED # gauche => direction = +1 et droite => direction = -1
        """

    def reset_steering(self) -> None:
        """
        Reset la direction demandée par le joueur.

        A chaque frame, la méthode est appelée avant de recup les nouveaux inputs joueur.
        """
        self.steering = 0

    def calculate_drift(self, terrain: Terrain | None = None) -> None:
        """
        Parameters
        ----------
        terrain : Terrain
            Terrain sur lequel se trouve la voiture
        """
        #traction, drift_threshold, drift_friction = TERRAIN_STATS.get(terrain, TERRAIN_STATS["road"])  #On recup les prop physiques du terrain pour tester.
        #Recup des propriétes physiques directement du terrain (de terrain.py)
        if terrain is None:
            drift_threshold = TERRAIN_STATS["road"][1]
        else:
            drift_threshold = terrain.drift_threshold

        speed_factor = min(abs(self.speed) / MAX_SPEED, 1.0) # Calcul du facteur de vitesse (valeur entre 0 et 1)
        steering_factor = abs(self.steering) # intensité du drift si les conditions sont remplies
        potential_drift = speed_factor * steering_factor # Valeur du drift si conditions = true

        # Conditions pour déclancher le drift : si la vitesse >= Vitesse_min pour drifter et Braquage >= Braquage_min pr drifter et La valeur du drift >= seuil pour pouvoir drifter sur le terrain en question
        self.drifting = (self.speed >= SPEED_MIN and steering_factor >= STEERING_MIN and potential_drift >= drift_threshold)

        # Si les conditions sont remplies, l'intensité du drift voulue/ciblée = l'intensité potentiel de drift
        if self.drifting:
            target_intensity = potential_drift
        else:
            target_intensity = 0.0

        drift_speed = 0.10 if self.drift_intensity < target_intensity else 0.05 # On va faire evoluer le drift progressivement (les valeurs peuvent changer)
        self.drift_intensity += (target_intensity - self.drift_intensity) * drift_speed # Evolution  de l'intensité
        self.drift_intensity = max(0.0,min(self.drift_intensity, 1.0)) # Pour avoir une intensité entre 0 et 1

    def update_position(self, terrain: Terrain | None = None) -> None:
        """
        Met à jour la position de la voiture en fonction de sa vitesse et de son angle

        Conversion de l'angle en radians car "math.sin" et "math.cos" prennent des rad en arguments.
        Le déplacement de la voiture (frame "speed") est projeté sur 2 axes "x" et "y"

        Parameters
        ----------
        terrain : Terrain
            Terrain sur lequel se trouve la voiture
        """
        #self.y += self.speed #code original par défaut
        """modif de update_position pour pouvoir faire tourner la voiture"""
        #rad = math.radians(self.angle)
        #self.x -= math.sin(rad)* self.speed
        #self.y -= math.cos(rad)* self.speed
        
        """Modif de update_position pour l'implémentation du drift automatique"""
        #1- On recup les prop physiques du terrain
        #traction, drift_threshold, drift_friction = TERRAIN_STATS.get(terrain, TERRAIN_STATS["road"])
        if terrain is None:
            traction, drift_threshold, drift_friction = TERRAIN_STATS["road"]
        else:
            traction = terrain.traction
            drift_friction = terrain.drift_friction

        #2- Calcul du drift
        self.calculate_drift(terrain)
        
        #3- Calcul du réalignement de la voiture avec la trajectoire K_EFFICACE
        alignment= K_NRML * (1 - self.drift_intensity) + K_DRIFT * self.drift_intensity
        alignment *= traction #Alignement en fonction de l'adhérence du terrain (on peut simplifier avec l157 si tt lmonde comprends les etapes)
        
        #4- angle/chemin le plus court
        shortest_angle_diff = ((self.angle-self.velocity_angle+180)%360)-180
        
        #5- Réalignement de la voiture avec la trajectoire
        self.velocity_angle += shortest_angle_diff * alignment

        #6- Ajout des frotements de l'air en fonction du drift (friction)
        friction = AIR_FRICTION
        if self.drifting :
            friction += drift_friction * self.drift_intensity
        if self.speed > 0 : 
            self.speed =  max(0.0, self.speed - friction) #On evite d'avoir une vitesse <0 => la voiture recule
        elif self.speed < 0 :
            self.speed = min(0.0, self.speed + friction)

        #7- Remise à zero de la vitesse
        if abs(self.speed) < AIR_FRICTION :
            self.speed = 0.0
        
        #8-Déplacement de la voiture selon la trajectoire réelle
        rad = math.radians(self.velocity_angle) #Pour le drift, on remplace self.angle par self.velocity_angle
        self.x -= math.sin(rad)* self.speed
        self.y -= math.cos(rad)* self.speed


    def build_sprite(self, couleur) -> pygame.Surface:
        """
        Construction de forme/ l'image de la voiture.
        Un rectangle avec les bords arrondis.

        Parameters
        ----------
        couleur : tuple of int
            Couleur du rectangle (RGB)

        Returns
        -------
        surf : pygame.Surface
            une surface de dimension "CAR_WIDTH"*"CAR_HEIGHT"
        """
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, couleur, (0, 0, CAR_WIDTH,
                         CAR_HEIGHT), border_radius=5)
        
        # Pare-brise : couleur éclaircie, placé sur l'avant de la voiture
        pare_brise = tuple(min(255, c + 80) for c in couleur)
        pygame.draw.rect(surf, pare_brise,
                (2, 2, CAR_WIDTH - 4,
                 CAR_HEIGHT // 4), border_radius=3)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """
        Revoie le sprite tourné par rapport à un angle "angle" et le rectangle d'affichage

        Returns
        -------
        rotated : pygame.Surface
            Image de la voiture tournée de "-angle" degrés
        rect : pygame.Rect
            Rectangle de la taille de "rotated", centré sur "x,y"
        """
        rotated = pygame.transform.rotate(self.sprite, self.angle) # rotate an image rotate(surface, angle) -> Surface. Unfiltered counterclockwise rotation. The angle argument represents degrees and can be any floating point value. Negative angle amounts will rotate clockwise.
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect

    def apply_boost(self, strength: float, duration: int) -> None:
        """
        Lance un boost (appelée par un bloc 'B').

        Parameters
        ----------
        strength : float
            Vitesse ajoutée à chaque frame pendant le boost.
        duration : int
            Durée du boost en frames (60 frames = 1 seconde).
        """
        self.boost_strength = strength
        self.boost_timer = duration

    def update_boost(self) -> None:
        """
        Applique le boost pendant une frame, s'il est actif.
        La vitesse augmente sans dépasser 1,5 fois la vitesse maximale.
        """
        if self.boost_timer > 0:
            if self.speed < MAX_SPEED * 1.5:
                self.speed += self.boost_strength
            self.boost_timer -= 1

    def respawn(self) -> None:
        """
        Téléporte la voiture à son dernier point de passage, avec une vitesse nulle.
        Appelée quand la voiture tombe dans le vide ou sort de la carte.
        """
        self.x, self.y = self.progress.last_checkpoint
        self.angle = self.progress.last_angle 
        self.speed = 0.0
        self.velocity_angle = self.angle #l'angle de la voiture du joueur lors du dernier passage
        self.drifting = False
        self.drift_intensity = 0.0
        self.steering = 0.0
        self.boost_timer = 0