Projet Poly#
============

TODO: decrire le projet

Fonctionnement du projet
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

After that install the dependencies

```bash
python -m pip install -r requirements.txt
```

After that you can launch the project

```bash
python main.py -h
```

with this command you'll get the help for how the file is supposed to be called

same is available for `launch_validator.py`

Note on coordinates
![coords](./docs/coords.png)


L'équipe
========

- Loïc Guéguen -loic.gueguen@etu.univ-nantes.fr
- Simon Renoux - simon.renoux@etu.univ-nantes.fr ADMIN
- Zoé Goujon - zoe.goujon@etu.univ-nantes.fr
- Tristan Defay - tristan.defay@etu.univ-nantes.fr
