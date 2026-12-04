# Jeu de course 2D

Projet de Programmation Orientée Objet en Python (2026), Sorbonne Université.
Jeu de course de voitures en 2D pour deux joueurs, inspiré de Mario Kart et de Trackmania.

## Équipe

| Nom | Prénom | Pseudo GitHub |
|-----|--------|---------------|
| BEEHAREE | Vashisth | vash2300 |
| BEEKHY | Nasir | nasir-syscom |
| QUENUM | Senakpon | sena27-qn |

Groupe : SYSCOM

## Description

Deux joueurs s'affrontent sur le même clavier. Chacun contrôle l'accélération et
l'angle de braquage de sa voiture. Le premier à effectuer le nombre de tours
du circuit, en passant par tous les points de passage, gagne la course.

Les voitures peuvent déraper lorsque leur orientation n'est pas alignée avec leur
vitesse. La propension à déraper dépend du terrain.

### Fonctionnalités

- Dynamique des voitures : accélération, freinage, virage, dérapage automatique
- Terrains : route, herbe, terre, glace, vide
- Blocs : départ, points de passage, ligne d'arrivée, boosts
- Interface graphique : affichage du circuit et des voitures, menu de navigation
  (choix du circuit)

## Installation

### Prérequis

- Python 3.10 ou plus récent 
- Git

### Étapes

1. Cloner le dépôt :

   ```bash
   git clone https://github.com/vash2300/Projet-Python
   cd Projet-Python
   ```

2. Créer et activer un environnement virtuel :

   ```bash
   pip install virtualenv
   virtualenv venv
   ```

   - Linux / macOS : `source venv/bin/activate`
   - Windows : `.\venv\Scripts\activate`

3. Installer les dépendances :

   ```bash
   pip install -r requirements.txt
   ```

## Lancement

Depuis la racine du projet (là où se trouve 'main.py') :

```bash
python main.py
```

## Commandes

| Action | Joueur 1 | Joueur 2 |
|--------|----------|----------|
| Accélérer | Flèche haut | Z ou W |
| Freiner / reculer | Flèche bas | S | 
| Tourner à gauche | Flèche gauche | Q ou A |
| Tourner à droite | Flèche droite |  D | 

- Menu : `Entrée` pour jouer, `Échap` pour quitter.
- Choix du circuit : `Flèche haut` / `Flèche bas` pour changer de circuit, `Entrée` pour valider, `Échap` pour revenir au menu.
- Avant le départ : `Entrée` pour commencer la course, `Échap` pour changer de circuit.
- Pendant la course : `Échap` pour mettre en pause.
- Pause : `Entrée` pour reprendre, `Échap` pour abandonner et revenir au menu.
- Victoire : `Entrée` pour revenir au menu.

## Organisation du code

Le projet suit le patron de conception **MVC** :

```
.
├── main.py                    # Point d'entrée : lance le contrôleur
├── constants.py               # Constantes : fenêtre, couleurs, physique, terrains, états du jeu
├── requirements.txt           # Dépendances
├── README.md
├── circuits/                  # Un fichier texte par circuit
│   ├── 01_prairie.txt
│   ├── 02_glacier.txt
│   └── 03_canyon.txt
├── model/                     # (M) Logique et données du jeu
│   ├── game_model.py          # GameModel : état du jeu, circuit choisi, voitures, joueurs, course
│   ├── car.py                 # Car : position, vitesse, virages, dérapage, boost, réapparition
│   ├── circuit.py             # Circuit, grille de cases lue depuis un fichier circuit
│   ├── tile.py                # Tile, une case du circuit (un terrain + un bloc éventuel)
│   ├── terrain.py             # Terrain : Road, Grass, Dirt, Ice, Void
│   ├── block.py               # Block, les blocs départ, passage, arrivée, boost
│   ├── joueur.py              # Joueur : tours faits, prochain point de passage, point de réapparition
│   └── course.py              # Course : applique les effets des cases, trouve le vainqueur
├── view/                      # (V) Affichage avec pygame
│   ├── game_view.py           # GameView : menus, course, bandeau, pause, victoire
│   └── circuit_renderer.py    # CircuitRenderer : dessine les terrains et les blocs
└── controller/                # (C) Entrées clavier et boucle de jeu
    ├── game_controller.py     # GameController : boucle de jeu, touches des menus
    └── input_handler.py       # InputHandler : touches de conduite de chaque joueur
```

- **Modèle** : contient les classes qui décrivent le jeu (voiture, circuit, cases,
  terrains, blocs). Il ne dépend pas de pygame pour l'affichage.
- **Vue** : dessine l'état du modèle à l'écran.
- **Contrôleur** : lit le clavier, met à jour le modèle puis demande à la vue de
  se redessiner à chaque image.



## Avancement

- [x] Structure MVC et boucle de jeu
- [x] Affichage d'une grille et d'une voiture
- [x] Rotation et braquage
- [x] Dérapage
- [x] Terrains (route, herbe, terre, glace, vide)
- [x] Blocs (départ, points de passage, arrivée, boosts)
- [x] Deuxième joueur
- [x] Menu de choix du circuit
- [x] Comptage des tours et fin de course

## Déclaration d'utilisation de l'IA

Conformément à l'énoncé, voici comment nous avons utilisé des outils d'IA
(outil utilisé : Claude et ChatGPT ).

| Usage | Oui / Non | Détails |
|-------|-----------|---------|
| Traduire ou expliquer le sujet | Oui | Explication de la section sur la dynamique des voitures et des notions Python utilisées|
| Aide à la conception | Oui | Réflexion sur la répartition des classes |
| Écriture de code | Oui | Aide à l'écriture des codes de block, terrain et à la réalisation des circuits. Code adapté et modifié pour dessiner le boost. |
| Débogage | Oui | correction des erreurs au niveau de l'affichage du circuit de course et pour le checkpoint et progrés de chaque joueur |
| Commentaires et docstrings | Oui | Génération par l'IA puis relecture et reformulation par nous|




## Licence

Projet universitaire
