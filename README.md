Projet Poly# 
=======================

Le projet qui nous a été demandé était dans l'idée plutôt simple, mais bien plus compliqué à réaliser.
Le but est de simuler un nouveau moyen d'apporter du réseau aux différentes régions qui en manquent par le biais de ballons aériens.

Seulement, nous n'avons pas le contrôle total de ces ballons de notre simulation, en effet, une fois lancés, ils seront portés par le vent vers un point différent de la carte... Heureusement pour nous, les vents ne sont pas les mêmes en fonction de l'altitude, et c'est précisément ce facteur que l'on peut utiliser à notre avantage. Avant que le ballon ne soit emporté par le vent, on peut choisir de lui faire changer d'altitude ou non, soit en le faisant descendre d'un niveau (si bien sûr le ballon n'est pas trop proche du sol) ou en le faisant monter (s'il n'est pas trop haut).

Nous avons donc à disposition une grille nous servant de carte qui indique le point de lancement des ballons et les "targets" ou endroits cibles, la taille de la carte, les différents niveaux d'altitudes accessibles, le nombre de targets, le rayon de portée des ballons, le nombre de ballons, et le nombre de tours de la simulation.

C'est ensuite à nous de jouer avec les cartes qui nous sont données afin de maximiser les points reçus durant une simulation, sachant qu'on obtient un point lorsqu'une target est dans le rayon de portée d'un ballon, et que une target ne peut donner des points qu'à un seul ballon.

Tâches
=======================

Notre équipe est composée de quatre membres:\
- Simon: Chef de Projet, Création de la base du projet
- Loïc: Création de stratégies
- Zoé: Création de stratégies, Optimisation
- Tristan: Création de Stratégies

Installation du projet
========================

Comment installer le projet sur votre machine:

```bash
git clone git@gitlab.univ-nantes.fr:E221209U/polyhash2024.git
cd polyhash2024
```

Nous recommandons l'utilisation d'un `venv`

```bash
python -m venv ./venv/
source venv/bin/activate
```

Le fichier appelé par la commande `source` doit être changé selon votre environnement shell\
Exemple: `activate.fish` pour moi car j'utilise fish-shell

Après cela, installez les dépendances (pytest pour des tests et tqdm pour estimer le temps d'execution)

```bash
python -m pip install -r requirements.txt
```

Comment lancer le projet
=======================

Après avoir installer, vous pouvez lancer le projet via
```bash
python main.py <fichier input> <fichier output>
```

Il est possible de préciser une stratégie spécifique (par défaut, nous avons mis notre "meilleure")
```bash
python main.py <fichier input> <fichier output> --method <nom de la method>
```

Nous avons aussi un arbitre personnel pour permettre de revoir notre ancienne sortie:

```bash
python launch_validator.py <fichier input> <fichier output>
```

Remplacer les paramètre de la commande par `-h` (`python main.py -h`) donnera plus d'informations sur ce qu'il est aussi possible de faire

Stratégies
=======================

Nous avons testé différentes stratégies afin de maximiser les points:

### La stratégie Basic Weight: 
 On cherche les points les plus stratégiques (soit les points où les ballons marqueront un maximum de points) et on répartit les ballons sur ces différents points.\
 Cette stratégie permet de couvrir un maximum de targets et donc d'engendrer plein de points.\
 Malheureusement, les chemins pour atteindre ces points d'intérêt était souvent trop longs et il arrivait parfois que des ballons se chevauchent en se dirigeant vers deux points d'intérêts proches

 ### La stratégie Neighbourg:
 Pour chaque ballon, on regarde quelle case est accessible au prochain tour, et on se dirige vers celle qui possède le plus grand poids. S'il n'y en a pas, On reste à la même hauteur.\
 Cette stratégie est très faible en coût et permet de marquer des points sûrement et simplement.\
 Malheureusement, il y a de fortes chances que différents ballons se chevauchent, ce qui réduit considérablement les points, et les ballons restent tous dans le même cluster de targets, ce qui peut les empêcher d'atteindre des points à forts intérêts.

 ### La stratégie Glouton:
 Cette stratégie ressemble à la stratégie Neighbourg, mais au lieu de regarder le poids des cibles proches, on regarde leur distance (en terme de chemin).\
 Cette stratégie a également un coût très faible et permet d'avoir toujours le chemin le plus court vers un point d'intérêt.\
 Malheureusement elle présente les mêmes désavantages, donc des risques de chevauchements et de répétitions.


Organisation du projet
=======================

Nous avons utilisé la structure suivante :

```
main.py # Point d'entrée principale
src/
    parser_.py
    sanatize.py
    visualisateur.py
    # Fonctions utilitaires qui sont utilisées pour faire marcher toutes les stratégies
    datas/
        # Tous les objets qui représentent les différents éléments du projet
        # soit: les ballons, la grille et des graphes
    strategies/
        # Nos différentes stratégies

launch_validator.py # Point d'entrée pour notre arbitre personel
validator/
    # Fonction servant au bon fonctionnement de notre arbitre

tests/
    # Tests unitaires pour les différentes parties de la réprésentation des données
    # et des fonctions utilitaires
```

Bugs et limitations connues
=======================

Une limitation connue de la stratégie **Basic Weight** est sa lenteur sur la grille D, d'après nos estimations, cette stratégie prendrait 15 jours à s'exécuter en se basant sur le temps d'exécution sur les grilles A à C.\
C'est pour ça que nous avons changer pour la stratégie **Neighbour**, celle-ci contient malheureusement un bug que nous n'avons pas pu résoudre dans le temps imparti, les résultats sur toutes les grilles sont bien plus rapides et efficaces, seulement quand exécutée sur la grille D, la stratégie fait décoller tous les ballons au premier tour et ne fait plus rien.\
Enfin la stratégie **Glouton** a été réalisé en dernière pour essayer une nouvelle approche et malgrès son explication sur le papier dès qu'elle passe sur des grilles plus grandes que la grille B, elle se retrouve bloqué dans une boucle infinie.


L'équipe (mais avec nos mails cette fois)
=======================

- Loïc Guéguen -loic.gueguen@etu.univ-nantes.fr
- Simon Renoux - simon.renoux@etu.univ-nantes.fr
- Zoé Goujon - zoe.goujon@etu.univ-nantes.fr
- Tristan Defay - tristan.defay@etu.univ-nantes.fr
