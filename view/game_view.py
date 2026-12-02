"""Vue du jeu : dessine les menus, la course, les infos des joueurs et l'écran de victoire."""
import pygame
from constants import (
    CAR_WIDTH, CAR_HEIGHT, COLOR_J1, COLOR_J2, TOUCHES_JOUEURS,WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.game_model import GameModel
from view.circuit_renderer import CircuitRenderer
from model.course import Course


class GameView:
    """Dessine l'état du modèle à l'écran.
 
    La vue lit le modèle mais ne le modifie jamais.
 
    Attributes
    ----------
    screen : pygame.Surface
        La fenêtre du jeu.
    font : pygame.font.Font
        La police des menus et des infos.
    circuit_renderer : CircuitRenderer
        L'objet qui dessine le circuit (terrains et blocs).
    """

    def __init__(self, screen: pygame.Surface):
        """Crée la police et le dessinateur de circuit.
 
        Parameters
        ----------
        screen : pygame.Surface
            La fenêtre du jeu.
        """
        self.screen = screen #la fenêtre du jeu, où tout sera dessiné
        self.font = pygame.font.SysFont("Arial", 24) #la police utilisée pour les menus et les infos des joueurs
        self.circuit_renderer = CircuitRenderer()   # dessine le circuit(terrains + blocs)

    def draw(self, model: GameModel) -> None:
        """Dessine l'écran qui correspond à l'état du jeu.
 
        Parameters
        ----------
        model : GameModel
            Le modèle à afficher.
        """
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU: # si l'état du jeu est MENU, on dessine le menu principal
            self._draw_menu(model) 
        elif model.state == GameState.CIRCUIT_SELECT: # si l'état du jeu est CIRCUIT_SELECT, on dessine l'écran de sélection du circuit
            self._draw_select(model) 
        elif model.state == GameState.READY: # si l'état du jeu est READY, on dessine la page d'aide avant la course
            self._draw_racing(model)
            self._draw_ready(model)
        elif model.state == GameState.RACING: # si l'état du jeu est RACING, on dessine la course
            self._draw_racing(model) 
            self._draw_tours(model) 
        elif model.state == GameState.PAUSED: # si l'état du jeu est PAUSED, on dessine l'écran de pause
            self._draw_racing(model)
            self._draw_tours(model)
            self._draw_pause(model) 
        elif model.state == GameState.FINISHED: # si l'etat du jeu est FINISHED, on termine la course
            self._draw_racing(model) 
            self._draw_victoire(model)
        pygame.display.flip()

    def _draw_menu(self, model: GameModel) -> None:
        """Dessine le menu principal : le titre et les deux boutons (jouer, quitter).
 
        Parameters
        ----------
        model : GameModel
            Le modèle du jeu.
        """
        cx = WINDOW_WIDTH // 2 #centre de l'écran en x

        title_surf = self.font.render("Jeu de course 2D", True, COLOR_ACCENT) # rendu du texte du titre
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160))) # affichage du titre centré en haut de l'écran

        options = [("JOUER (Enter)", GameState.RACING),
                   ("QUITTER (Escape)", None)]
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))


    #utilisation de la fonction _draw_select pour dessiner l'écran de sélection du circuit
    def _draw_select(self, model: GameModel) -> None:
        """Dessine l'écran de choix du circuit.
 
        Un carré par circuit ; le circuit sélectionné est mis en évidence.
 
        Parameters
        ----------
        model : GameModel
            Le modèle du jeu, qui contient les noms des circuits et
            l'indice du circuit sélectionné.
        """
        cx = WINDOW_WIDTH // 2 #centre de l'écran en x

        title_surf = self.font.render("Choix du circuit", True, COLOR_ACCENT) 
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160))) 

        for i, nom in enumerate(model.noms_circuits): # pour chaque circuit, on dessine un rectangle avec le nom du circuit
            y = 300 + i * 80 # y est la position verticale du rectangle, on espace les rectangles de 80 pixels
            rect = pygame.Rect(cx - 140, y - 25, 280, 50) 
            selectionne = (i == model.index_selection) # circuit sélectionné
            couleur = COLOR_ACCENT if selectionne else COLOR_TEXT 
            bordure = COLOR_ACCENT if selectionne else COLOR_PANEL_BORDER 
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8) 
            pygame.draw.rect(self.screen, bordure, rect, 2, border_radius=8) 
            text_surf = self.font.render(nom, True, couleur) 
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))
        aide = self.font.render("Haut/Bas : choisir   Enter : jouer   Escape : retour",True, COLOR_TEXT) #instructions pour l'utilisateur
        self.screen.blit(aide, aide.get_rect(center=(cx, 700))) #affichage des instructions en bas de l'écran

    def _draw_ready(self, model: GameModel) -> None:
        """Dessine l'écran avant le départ, par-dessus la course figée.

        Affiche le nom du circuit, le nombre de tours et un tableau des
        touches de chaque joueur (lignes de TOUCHES_JOUEURS).

        Parameters
        ----------
        model : GameModel
            Le modèle du jeu, dont le circuit est déjà chargé.
        """
        # ecran semi-transparent sur la course
        shade = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 160))
        self.screen.blit(shade, (0, 0))

        cx = WINDOW_WIDTH // 2
        cy = WINDOW_HEIGHT // 2

        # Cadre au centre
        cadre = pygame.Rect(0, 0, 720, 400)
        cadre.center = (cx, cy)
        pygame.draw.rect(self.screen, COLOR_PANEL, cadre, border_radius=12)
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, cadre, 3, border_radius=12)

        # Titre : nom du circuit et nombre de tours
        circuit = model.circuit
        titre = self.font.render(f"{circuit.name}  -  {circuit.nb_laps} tours", True, COLOR_ACCENT)
        self.screen.blit(titre, titre.get_rect(center=(cx, cadre.top + 40)))

        # Position x des 3 colonnes du tableau
        col_action = cadre.left + 50
        col_j1 = cadre.left + 300
        col_j2 = cadre.left + 500

        # En-têtes des colonnes, dans la couleur de chaque voiture
        y = cadre.top + 100
        entete_j1 = self.font.render("Joueur 1", True, COLOR_J1)
        entete_j2 = self.font.render("Joueur 2", True, COLOR_J2)
        self.screen.blit(entete_j1, (col_j1, y))
        self.screen.blit(entete_j2, (col_j2, y))

        # Une ligne par action
        y += 50
        for action, touche_j1, touche_j2 in TOUCHES_JOUEURS:
            self.screen.blit(self.font.render(action, True, COLOR_TEXT), (col_action, y))
            self.screen.blit(self.font.render(touche_j1, True, COLOR_TEXT), (col_j1, y))
            self.screen.blit(self.font.render(touche_j2, True, COLOR_TEXT), (col_j2, y))
            y += 40

        # Touches pour continuer
        bas = self.font.render("Enter : commencer      Escape : changer de circuit", True, COLOR_TEXT)
        self.screen.blit(bas, bas.get_rect(center=(cx, cadre.bottom - 40)))

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine le circuit (terrains et blocs) puis les deux voitures.
 
        Une voiture dont le boost est actif est dessinée avec une flamme
        à l'arrière.
 
        Parameters
        ----------
        model : GameModel
            Le modèle du jeu, qui contient le circuit et les voitures.
        """

        if model.circuit is None: # si le circuit n'est pas chargé, on ne dessine rien
            return
        self.circuit_renderer.draw(self.screen, model.circuit) #dessine le circuit (terrains et blocs) sur l'écran

        # Dessiner les deux voitures
        for car in model.cars:
            if car.boost_timer > 0: # si le boost est actif, on dessine la flamme derrière la voiture
                self._draw_flamme(car) 
            surf, rect = car.get_rotated_sprite() #récupère la surface et le rectangle de la voiture tourné selon son angle
            rect.center = (car.x, car.y) #centre le rectangle de la voiture sur la position de la voiture
            self.screen.blit(surf, rect) #affiche la voiture sur l'écran à la position de la voiture

    def _draw_tours(self, model: GameModel) -> None:
        """Affiche les infos de chaque joueur en haut de l'écran.
 
        Pour chaque joueur on a le tour en cours, les points de passage
        franchis. Le joueur 1 est
        à gauche, le joueur 2 à droite.
 
        Parameters
        ----------
        model : GameModel
            Le modèle du jeu, qui contient la course et ses joueurs.
        """
        course = model.race

        # Bandeau semi-transparent sur toute la largeur, en haut de l'écran
        hauteur_bandeau = 30
        bandeau = pygame.Surface((WINDOW_WIDTH, hauteur_bandeau), pygame.SRCALPHA)
        bandeau.fill((0, 0, 0, 110))        
        self.screen.blit(bandeau, (0, 0))

        # Rappel au centre du bandeau : comment mettre en pause
        rappel = self.font.render("Esc : pause", True, COLOR_TEXT)
        self.screen.blit(rappel, rappel.get_rect(center=(WINDOW_WIDTH // 2, hauteur_bandeau // 2)))

        for joueur in course.joueurs:
            numero_joueur = joueur.numero

            tour = joueur.laps + 1 # le tour en cours est le nombre de tours complets + 1
            texte = f"J{numero_joueur}   Tour {tour}/{course.nb_laps}" # texte à afficher pour le joueur, numero du joueur, tour en cours et nombre total de tours
            texte += f"     Passages {joueur.next_checkpoint}/{course.nb_checkpoints}" # le nombre de points de passage franchis sur le nombre total de points de passage

            if numero_joueur == 1: #pour le joueur 1
                couleur = COLOR_J1
                position = (16, 5)
            else:
                couleur = COLOR_J2
                position = (WINDOW_WIDTH - 310, 5)

            image = self.font.render(texte, True, couleur) # rendu du texte avec la couleur du joueur
            self.screen.blit(image, position) # affichage du texte à la position définie pour le joueur

    def _draw_victoire(self, model: GameModel) -> None:
        """Dessine l'écran de victoire par-dessus la course.
 
        Un écran noir semi-transparent assombrit la course, puis le nom du
        gagnant s'affiche dans un cadre au centre de l'écran, dans la
        couleur de sa voiture.
 
        Parameters
        ----------
        model : GameModel
            Le modèle du jeu, dont la course a un vainqueur.
        """
        gagnant = model.race.winner          # le Joueur qui a gagné
        numero = gagnant.numero # le numéro du joueur qui a gagné (1 ou 2)

        # block semi_transparent superposé sur le racing
        shade = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 160)) # la couleur du block semi_transparent (noir avec alpha 160)
        self.screen.blit(shade, (0, 0)) # affichage du block semi_transparent sur le racing

        cx = WINDOW_WIDTH // 2 #centre de l'écran en x
        cy = WINDOW_HEIGHT // 2 #centre de l'écran en y

        # Cadre derrière le message
        cadre = pygame.Rect(0, 0, 640, 200) # rectangle du cadre derrière le message
        cadre.center = (cx, cy)
        pygame.draw.rect(self.screen, COLOR_PANEL, cadre, border_radius=12) # affichage du cadre
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, cadre, 3, border_radius=12) # affichage de la bordure du cadre

        # Message dans la couleur du gagnant
        if numero == 1:
            couleur = (255, 0, 0) # couleur du joueur 1 (rouge)
        else:
            couleur = (0, 0, 255) # couleur du joueur 2 (bleu)
        titre = self.font.render(f"Joueur {numero} gagne !", True, couleur) # rendu du texte du message de victoire avec la couleur du gagnant
        self.screen.blit(titre, titre.get_rect(center=(cx, cy - 30))) # affichage du message de victoire centré dans le cadre

        aide = self.font.render("Enter : retour au menu", True, COLOR_TEXT) # rendu du texte des instructions pour revenir au menu
        self.screen.blit(aide, aide.get_rect(center=(cx, cy + 40))) # affichage des instructions pour revenir au menu centré dans le cadre

        
    def _draw_flamme(self, car) -> None:
        """Dessine une flamme à l'arrière d'une voiture boostée.
 
        La flamme est dessinée sous une voiture tournée vers le haut, puis
        l'image est tournée du même angle que la voiture, comme dans
        car.get_rotated_sprite().
 
        Parameters
        ----------
        car : Car
            La voiture dont le boost est actif.
        """
        # Image transparente, la place de la voiture au milieu, la flamme en bas
        image = pygame.Surface((CAR_WIDTH, CAR_HEIGHT + 50), pygame.SRCALPHA) #car height + 50 pr avoir un centre de flamme et voiture jpareil
        bas = CAR_HEIGHT + 25    # ligne de l'arrière de la voiture dans l'image

        # Deux triangles orange (grand) puis jaune (petit) par-dessus
        pygame.draw.polygon(image, (255, 120, 0), [(4, bas), (CAR_WIDTH - 4, bas), (CAR_WIDTH // 2, bas + 25)]) #coin gauche, puis coin droit, puis pointe du triangle
        pygame.draw.polygon(image, (255, 230, 80), [(9, bas), (CAR_WIDTH - 9, bas), (CAR_WIDTH // 2, bas + 14)])

        # On tourne l'image comme la voiture et on la centre sur elle
        tournee = pygame.transform.rotate(image, car.angle) #image meme rotation que la voiture
        rect = tournee.get_rect(center=(car.x, car.y))
        self.screen.blit(tournee, rect) #blit place l'image sur le screen, rect contient les coordonnées de l'image

    def _draw_pause(self, model: GameModel) -> None:
        """Dessine l'écran de pause par-dessus la course.
 
        Un écran noir semi-transparent assombrit la course, puis le texte
        "PAUSE" s'affiche au centre de l'écran.
 
        Parameters
        ----------
        model : GameModel
            Le modèle du jeu, qui est en pause.
        """
        # block semi_transparent superposé sur le racing
        shade = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 160)) # la couleur du block semi_transparent (noir avec alpha 160)
        self.screen.blit(shade, (0, 0)) # affichage du block semi_transparent sur le racing

        cx = WINDOW_WIDTH // 2 #centre de l'écran en x
        cy = WINDOW_HEIGHT // 2 #centre de l'écran en y

        # Cadre au centre
        cadre = pygame.Rect(0, 0, 460, 200)
        cadre.center = (cx, cy)
        pygame.draw.rect(self.screen, COLOR_PANEL, cadre, border_radius=12)
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, cadre, 3, border_radius=12)

        # Titre et touches
        titre = self.font.render("PAUSE", True, COLOR_ACCENT)
        self.screen.blit(titre, titre.get_rect(center=(cx, cy - 50)))

        reprendre = self.font.render("Enter : reprendre la partie", True, COLOR_TEXT)
        self.screen.blit(reprendre, reprendre.get_rect(center=(cx, cy + 5)))

        quitter = self.font.render("Escape : retour au menu", True, COLOR_TEXT)
        self.screen.blit(quitter, quitter.get_rect(center=(cx, cy + 45)))