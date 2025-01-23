Poly# Project 
=======================

# TODO: describe project
Le projet qui nous a été demandé était dans l'idée plutôt simple, mais bien plus compliqué à réaliser.
Le but est de simuler un nouveau moyen d'apporter de l'internet aux différentes régions qui en manquent, cela s'effectuant par le biais de ballons aériens.

Seulement, nous n'avons pas le contrôle total de ces ballons dans notre simulation, en effet, une fois lancés, ils seront portés par le vent vers un point de la carte différent... Heureusement pour nous, les vents ne sont pas tous les mêmes sur différentes altitudes, et c'est précisément ce facteur que l'on peut utiliser à notre avantage. Avant que le ballon ne soit emporté par le vent, on peut choisir de lui faire changer d'altitude ou non, soit en le faisant descendre d'un niveau (si bien sûr le ballon n'est pas trop proche du sol) ou en le faisant monter (s'il n'est pas trop haut).

Nous avons donc à disposition une grille nous servant de carte qui indique le point de lancement des ballons et les "targets" ou endroits cibles, sa taille, les différents niveaux d'altitudes accessibles, le nombre de targets, la rayon de portée des ballons, le nombre de ballons, et le nombre de tours de la simulation.

C'est ensuite à nous de jouer avec les cartes qui nous sont données afin de maximiser les points reçus durant une simulation, sachant qu'on obtient un point lorsqu'une target est dans le rayon de portée d'un ballon, et que une target ne donne des points qu'à un seul ballon.

Tasks
=======================

# TODO: write task repartition
Notre équipe est composée de quatre membres:
Simon: 
Loïc:
Zoé:
Tristan:

Project instalation
========================

How to install the project on your own machine:

```bash
git clone git@gitlab.univ-nantes.fr:E221209U/polyhash2024.git
cd polyhash2024
```

I'm recommanding to use a `venv`

```bash
python -m venv ./venv/
source venv/bin/activate
```

The file called by the source command should be changed for the file of your current shell environnement\
Example: `activate.fish` for me because, I use fish-shell

After that install the dependencies (pytest for automated tests, )

```bash
python -m pip install -r requirements.txt
```

Project Launching
=======================

After that you can launch the project

```bash
python main.py -h
```

with this command you'll get the help for how the file is supposed to be called

same is available for `launch_validator.py`

Strategies
=======================

# TODO: detail strategies, performance talk (memory and time)
Nous avons testé différentes stratégies afin de maximiser les points

Project Organisation
=======================

We used the following tree organization

```
main.py # Entrypoint
src/
    parser_.py
    sanatize.py
    visualisateur.py
    # Utility functions that are used to make the program work but not in any strategie
    datas/
        # All the object that represents the different elements of the project
        # so the baloons, the board and a graph
    strategies/
        # Our different strategies

launch_validator.py # Entrypoint for our validator to skip the need 
                    # to relaunch a strategie or use the online referee if we still have
                    # the generated file
validator/
    # All the functions for the validator to work

tests/
    # Automated tests for different part of data representation and the utility functions
```

Bugs and known limitation
=======================

# TODO: write this part

Team
=======================

- Loïc Guéguen -loic.gueguen@etu.univ-nantes.fr
- Simon Renoux - simon.renoux@etu.univ-nantes.fr ADMIN
- Zoé Goujon - zoe.goujon@etu.univ-nantes.fr
- Tristan Defay - tristan.defay@etu.univ-nantes.fr
