Poly# Project 
=======================

# TODO: describe project

Tasks
=======================

# TODO: write task repartition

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
