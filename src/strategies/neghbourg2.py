# Le but premier de cette stratégie est d'avoir un chemin court et faire en sorte que le ballon aille rapidement vers un autre point
#  afin de limiter le temps de calcul tout en ayant un maximum de point. La forme de cette stratégie est la meme que neighboug.py

from math import inf
from tqdm import trange
from src.datas.graph import WindGraph
from src.datas.types import Action, Coordinates, FullCoordinates
from src.datas.game import Game, Baloon

# le dictionnaire est une variable globale qui va servir à definir quelles cibles sont en cours d'acquisition
# afin que d'autre ballon ne la vise pas. Les données sont stockés sous la forme : {coordonnée de la cible : temps de voyage}
global dictionnaire
dictionnaire = {}


# cette fonction sert à définir la cible du ballon en fonction de son poids et de sa position.
def nearest_target(
    baloon: Baloon, game: Game, graph: WindGraph, weighboard, dictionnaire
):
    path = None  # definition des variables
    target = None
    ranges = 0
    max_weight = 0
    continu = True
    liste = [(baloon.pos)]
    liste_tampon = []
    liste_utilise = []
    while (
        len(liste) > 0 and ranges < 30
    ):  # du temps que tout les chemin de moins de 30 de longeur n'ont pas été essayer
        ranges += 1
        liste_tampon = []
        current = liste.pop(0)
        for val in graph.edges[
            current
        ]:  # on regarde toute les cases atteignables à partir de celle-ci
            if val not in liste_utilise:  # si la case na pas encore été visité
                val2D = (val[0], val[2])
                current_weight = weighboard[val2D]
                if (
                    current_weight > max_weight
                    and str(val2D) not in dictionnaire.keys()
                ):  # si le poids de la case courante est plus grand que le maximum et si la case n'est pas déja visée
                    max_weight = current_weight
                    target = val2D
                    continu = False
                else:
                    liste_tampon.append(val)

                if continu and len(liste_tampon) != 0:
                    for i in liste_tampon:
                        if i not in liste:
                            liste.append(i)
                liste_utilise.append(val)

    if target is not None:
        path = graph.dijkstra(baloon.pos, target)
    elif target is None or all(
        [v == 0 for v in path]
    ):  # si la stratégie n'a pas trouver de cible, on fait une série d'instruction afin de déplacer le ballon
        return baloon.pos2d, [1, 0, -1], dictionnaire
    if path is not None:
        dico = deactivate(
            target, len(path) + game.radius, dictionnaire
        )  # on désactive la cible afin que d'autre ballon ne la visent pas
        return target, turn_path_to_actions(path), dico
    else:
        return baloon.pos2d, [1, 0, -1], dictionnaire


# cette fonction ajoute la case au dictionnaire
def deactivate(target, duration, dictionnaire):
    dictionnaire[str(target)] = duration
    return dictionnaire


# cette fonction est apellée tout les tours et vérifie si il faut enlever la case du dictionnaire
def activate(dictionnaire):
    dictionnaire2 = dictionnaire.copy()
    for key in dictionnaire2.keys():
        if (
            dictionnaire2[str(key)] == 1
        ):  # si la durée tombe à 0, on supprime la case du dictionnaire
            del dictionnaire[str(key)]
        else:  # sinon, on enleve 1 à la durée
            dictionnaire[str(key)] -= 1
    return dictionnaire


# cette fonction permet de transformer une liste de coordonnées en une liste d'action (exemple : [1,0,1])
def turn_path_to_actions(path: list[FullCoordinates]) -> list[Action]:
    actions = []
    for i, v in enumerate(path[1:]):
        actions.append(v[1] - path[i][1])
    return actions


# cette fonction est appelée par le main et sert de fontion principale pour cette stratégie
def run(game: Game, show_visu: bool = False) -> list[list[Action]]:
    global dictionnaire  # on instancie tout les objets necessaire
    coords_for_weight = game.weight_coords()
    weight_board = game.weight_board()
    wind_graph = WindGraph(game.board, weight_board)
    points = 0
    nb_laché = 0
    dictionnaire = {}
    for turn in trange(
        game.turn_count
    ):  # on fait tourner la stratégie sur tout les tours
        for baloon in game.baloons:
            if (
                baloon.alive
            ):  # si le ballon est en vie (cela permet de ne pas avoir à calculer un chemin pour un ballon qui est sorti de la carte)
                fly = True
                if fly:
                    if (
                        baloon.target == baloon.pos2d
                    ):  # si le ballon est arrivé à sa cible, on la lui enlève
                        baloon.target = None

                    if (
                        baloon.target == None
                    ):  # si un ballon n'a pas de cible, on lui en donne une et le chemin jusqu'à elle
                        target, path, dictionnaire = nearest_target(
                            baloon, game, wind_graph, weight_board, dictionnaire
                        )
                        # Set
                        baloon.current_path = path
                        baloon.target = target
            baloon.tick()  # cette fontion effectue les actions du chemin

        game.push_baloons()  # tout les ballons se font emporté par le vent
        activate(dictionnaire)
        # le code suivant permet de calculer les point
        for target in game.board.targets:
            if any(
                baloon.alive
                and game.in_range(baloon.pos2d, target)
                and baloon.pos[1] != -1
                for baloon in game.baloons
            ):
                points += 1
                if show_visu:
                    print(f"{target} is being provided internet access")

        if show_visu:  # ce code lance la visualisation en direct via tkinter
            from src.visualisateur import visu_creation

            visu_creation(game)

    print(f"Score: {points}")
    print(f"Instructions: {[b.path for b in game.baloons]}")
    return [b.path for b in game.baloons]
