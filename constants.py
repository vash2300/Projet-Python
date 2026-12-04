import os

# ======================================================================
# PARAMÈTRES GÉNÉRAUX
# ======================================================================

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

# ======================================================================
# PARAMÈTRES VOITURE
# ======================================================================

CAR_ACCELERATION = 0.05
CAR_DECELERATION = 0.05
CAR_TURN_SPEED = 1

CAR_WIDTH = 30
CAR_HEIGHT = 50

# ======================================================================
# ÉTATS DU JEU
# ======================================================================


class GameState:
    MENU = "menu"
    CIRCUIT_SELECT = "circuit_select"
    READY = "ready"  # page aide avant la course avec les commandes
    RACING = "racing"
    FINISHED = "finished"
    PAUSED = "paused"


# ======================================================================
# COULEURS UI
# ======================================================================

COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
COLOR_J1 = (255, 0, 0)  # Couleur du joueur 1
COLOR_J2 = (0, 0, 255)  # Couleur du joueur 2

# ======================================================================
# PARAMÈTRES GÉNÉRAUX DE LA PHYSIQUE DU DRIFT
# ======================================================================

SPEED_MIN = 1.5  # Vitesse minimale pour activer le drift (c'est un seuil)
STEERING_MIN = 0.5  # Seuil minimum de braquage pour activer le drift

MAX_SPEED = 3.0  # Vitesse maximal de la voiture en D
MAX_REVERSE = -1.5  # Vitesse max en R

AIR_FRICTION = 0.005  # Frottements due à l'air (NRML_FRICTION)

K_NRML = 0.15  # Vitesse de réalignement normale (qd la voiture adhère)
K_DRIFT = 0.025  # Vitesse de réalignement en drift


# ======================================================================
# CIRCUITS
# ======================================================================

# Dossier contenant les fichiers texte des circuits
# (à côté de ce fichier)
CIRCUITS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "circuits"
)


# ======================================================================
# BOOST
# ======================================================================

# Force du boost : bonus d'accélération
BOOST_STRENGTH = 0.15

# Durée du boost en frames (60 FPS = 1 seconde)
BOOST_DURATION = 60


# ======================================================================
# PROPRIÉTÉS PHYSIQUES DES TERRAINS
# Format : (traction, drift_threshold, drift_friction)
# ======================================================================

TERRAIN_STATS = {
    "road":  (1.0, 0.80, 0.080),
    "grass": (0.6, 0.50, 0.050),
    "dirt":  (0.5, 0.30, 0.030),
    "ice":   (0.2, 0.10, 0.002),
    "void":  (0.0, 0.00, 0.000),
}


# ======================================================================
# COULEURS DES TERRAINS
# ======================================================================

TERRAIN_COLORS = {
    "road":  (85, 85, 95),
    "grass": (60, 140, 60),
    "dirt":  (150, 105, 60),
    "ice":   (170, 220, 240),
    "void":  (10, 10, 18),
}


# ======================================================================
# COULEURS DES BLOCS
# ======================================================================

# Clé = label du bloc

BLOCK_COLORS = {
    "1": (255, 90, 90),      # Départ joueur 1
    "2": (90, 150, 255),     # Départ joueur 2
    "C": (255, 200, 0),       # Point de passage (checkpoint)
    "L": (240, 240, 240),     # Ligne d'arrivée
    "B": (0, 220, 130),       # Boost
}

# ======================================================================
# Touches de contrôle par défaut pour les joueurs
# ======================================================================
TOUCHES_JOUEURS = [
    ("Accélérer", "Flèche haut", "Z/W"),
    ("Freiner / reculer", "Flèche bas", "S"),
    ("Tourner à gauche", "Flèche gauche", "Q/A"),
    ("Tourner à droite", "Flèche droite", "D"),
]
