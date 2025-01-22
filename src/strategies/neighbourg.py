# Le but premier de cette stratégie est d'avoir un chemin court et faire en sorte que le ballon reste le plus possible
# dans sa zone, on pourrait ainsi les placer à des endroits stratégiques et les laisser faire des tours.

from math import inf
from tqdm import trange
from src.datas.graph import WindGraph
from src.datas.types import Action, Coordinates, FullCoordinates
from src.datas.game import Game, Baloon

# le dictionnaire est une variable globale qui va servir à definir quelles cibles sont en cours d'acquisition
# afin que d'autre ballon ne la vise pas. Les données sont stockés sous la forme : {coordonnée de la cible : temps de voyage}
global dictionnaire, liste

dictionnaire = {}


# cette fonction sert à définir la cible du ballon en fonction de son poids et de sa position.
def nearest_target(
    baloon: Baloon, game: Game, graph: WindGraph, weighboard, dictionnaire
):
    path = None
    target = None
    ranges = 1
    max_weight = 0
    while (
        path is None and ranges < 10
    ):  # on incrémente la zone de tolérance de plus en plus
        ranges += 1
        for x in range(ranges * 2 + 1):
            for z in range(
                ranges * 2 + 1
            ):  # on regarde tout le carrée autours du ballon
                current_target = (
                    baloon.pos[0] + x - ranges,
                    baloon.pos[2] + z - ranges,
                )
                if str(
                    current_target
                ) not in dictionnaire.keys() and weighboard.is_in_bound(
                    current_target
                ):  # si la case n'est pas dans dictionnaire et dans la carte
                    current_weight = weighboard[
                        current_target
                    ]  # on regarde le poids de la case
                    if (
                        current_weight > max_weight
                    ):  # si le poids est plus grand que le maximum, il le devient et on sauvegarde le chemin du ballon à cette case
                        max_weight = current_weight
                        target = current_target
                        path = graph.djikstra(baloon.pos, current_target)
                        if (
                            path is not None and len(path) > 10
                        ):  # on définit un temps maximum de 10 tour pour atteindre une cible
                            path = None
                            target = None
                            max_weight = 0
                    elif current_weight == max_weight:
                        path2 = graph.djikstra(
                            baloon.pos, current_target
                        )  # Si on a une case du meme poids que celle maximum,
                        if (
                            path2 is not None
                        ):  # on compare le temps pour aller à chacune et on garde le plus court
                            if path is None and len(path2) <= 10:
                                target = current_target
                                path = path2
                            if path is not None:
                                if len(path) > len(path2) and len(path2) <= 10:
                                    target = current_target
                                    path = path2
    if path is not None:
        dico = deactivate(target, len(path) + game.radius, dictionnaire)
        return target, turn_path_to_actions(path), dico
    else:
        return baloon.pos2d, [1], dictionnaire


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
