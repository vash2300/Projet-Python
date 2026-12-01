# Jeu de course 2D

Projet de Programmation Orientée Objet en Python (2026), Sorbonne Université.
Jeu de course de voitures en 2D pour deux joueurs, inspiré de Mario Kart et de Trackmania.

## Équipe

| Nom | Prénom | Pseudo GitHub |
|-----|--------|---------------|
| [BEEHAREE] | [Vashisth] | [vash2300] |
| [BEEKHY] | [Nasir] | [nasir-syscom] |
| [QUENUM] | [Senakpon] | [sena27-qn] |

Groupe : [SYSCOM]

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

- Python 3.10 ou plus récent (le code utilise la syntaxe `X | None`)
- Git

### Étapes

1. Cloner le dépôt :

   ```bash
   git clone [https://github.com/vash2300/Projet-Python]
   cd [Prohet-Python]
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

Depuis la racine du projet (là où se trouve `main.py`) :

```bash
python main.py
```

## Commandes

| Action | Joueur 1 | Joueur 2 |
|--------|----------|----------|
| Accélérer | Z ou W | Flèche haut |
| Freiner / reculer | S | Flèche bas |
| Tourner à gauche | Q ou A | Flèche gauche |
| Tourner à droite | D | Flèche droite |

Menu : `Entrée` pour jouer, `Échap` pour quitter.

## Organisation du code

Le projet suit le patron de conception **MVC** :

```
.
├── main.py                  # Point d'entrée
├── constants.py             # Constantes globales (fenêtre, tuiles, couleurs, états)
├── requirements.txt         # Dépendances
├── README.md
├── model/                   # (M) Logique et données du jeu
│   ├── game_model.py        # État global de la partie
│   ├── car.py               # Voiture et sa dynamique
│   ├── circuit.py           # Grille de cases du circuit
│   └── road_tile.py         # Case du circuit
├── view/                    # (V) Affichage avec pygame
│   └── game_view.py
└── controller/              # (C) Gestion des entrées et boucle de jeu
    ├── game_controller.py
    └── input_handler.py
```

- **Modèle** : contient les classes qui décrivent le jeu (voiture, circuit, cases,
  terrains, blocs). Il ne dépend pas de pygame pour l'affichage.
- **Vue** : dessine l'état du modèle à l'écran.
- **Contrôleur** : lit le clavier, met à jour le modèle puis demande à la vue de
  se redessiner à chaque image.

[Compléter avec les nouvelles classes : terrains, blocs, circuits, menus, etc.]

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
(outil utilisé : [Claude / ChatGPT ]).

| Usage | Oui / Non | Détails |
|-------|-----------|---------|
| Traduire ou expliquer le sujet | [Oui] | [Explication de la section sur la dynamique des voitures] |
| Aide à la conception | [Oui] | [réflexion sur la répartition des classes] |
| Écriture de code | [Oui] | [première version de la classe X, relue et modifiée par Y] |
| Débogage | [Oui/Non] | [correction d'une erreur d'indices dans la grille] |
| Commentaires et docstrings | [Oui] | [génération par l'IA puis relecture et reformulation par nous] |
| Diagramme de classes UML | [Non] | [non utilisé] |

Nous avons relu et compris l'ensemble du code généré, et nous avons supprimé
ou réécrit les commentaires qui s'adressaient à nous par l'IA.

## Licence

Projet universitaire
