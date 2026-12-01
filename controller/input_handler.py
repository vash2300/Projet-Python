import pygame


MAPPING_P1 = {
    pygame.K_UP:     "accelerate",
    pygame.K_DOWN:   "decelerate",
    pygame.K_LEFT:   "turn_left", # Ajout de la touche fleche gauche
    pygame.K_RIGHT:  "turn_right", # Ajout de la touche flèche droite
}

MAPPING_P2 = {
    pygame.K_z:     "accelerate",
    pygame.K_s:     "decelerate",
    pygame.K_q:     "turn_left",
    pygame.K_d:     "turn_right",
    #Clavier qwerty:
    pygame.K_w:     "accelerate",
    pygame.K_a:     "turn_left",
}

class InputHandler:
    """
    Gestion des entrées clavier des joueurs.
    La classe associe les touches du clavier à des actions comme accelérer, tourner, etc.
    
    Attributes
    ----------
    mapping : dict
        Dictionnaire qui associe les touches du joueur 1 aux actions demandées
    mapping_p2 : dict
        Dictionnaire qui associe les touches du joueur 1 aux actions demandées
    """

    def __init__(self):
        """
        Initialisation des mappings des 2 joueurs
        """
        self.mapping_p1 = MAPPING_P1
        self.mapping_p2 = MAPPING_P2

    def get_inputs(self, player: int) -> dict:
        """
        Prends les actions des touches pressées.
        Parcourt le dictionnaire correspondant au mapping des joueurs et si une touche est appuyer,
        l'action qui lui correspond passe a "True"

        Parameters
        ----------
        player : int
            Numéro du joueur

        Returns
        -------
        p : dict
            Dictionnaire avec pour keys les actions et values True si l'action est valide et False si elle ne l'est pas.
        """
        if player == 1 :
            mapping = self.mapping_p1
        elif player == 2 :
            mapping = self.mapping_p2
        
        keys = pygame.key.get_pressed()
        p = {action: False for action in mapping.values()}

        for key, action in mapping.items():
            if keys[key]:
                p[action] = True

        return p
