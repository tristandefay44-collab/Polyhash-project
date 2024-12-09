import math
from src.datas import Game
from src.graph import Graph
from tqdm import trange


def get_max_weigth(
    weight_dict: dict[int, list[tuple[int, int, int]]],
    banned: int = math.inf,
):
    weight = 0
    for k in weight_dict.keys():
        if k > weight and weight_dict[k] != [] and k < banned:
            weight = k

    return weight


def get_target_and_path(
    weight_dict: dict[int, list[tuple[int, int, int]]],
):
    weight = get_max_weigth(weight_dict)

    # Get a target and its path
    i = -1
    path = None
    target: tuple[int, int, int] = (0, 0, 0)
    while path == None or len(path) == 0:
        i += 1
        target = weight_dict[weight][i][0]
        path = weight_dict[weight][i][1]
        if i == len(weight_dict[weight]) - 1 and (path == None or len(path) == 0):
            weight = get_max_weigth(weight_dict, weight)
            i = 0
    print(f"Weight selected: {weight} | Point selected: {target}")
    print(f"Path selected: {path}")
    weight_dict[weight].pop(i)
    return weight, target, path


def strategie(game: Game, show_visu: bool = False) -> list[list[int]]:
    graph = Graph(game.board)

    for turn in trange(game.turn_count):
        print(turn)
        for baloon in game.list_baloon:
            if baloon.alive:
                if baloon.target == game.board.start:
                    map_weight = game.weight_ratioed(
                        graph, (baloon.pos[0], baloon.layer, baloon.pos[1])
                    )
                    # Get weight, target and path
                    weight, target, path = get_target_and_path(map_weight)

                    # Set
                    baloon.target = target
                    baloon.weight = weight
                    baloon.path = path

                elif baloon.pos == baloon.target or len(baloon.path) == 0:
                    map_weight = game.weight_ratioed(
                        graph, (baloon.pos[0], baloon.layer, baloon.pos[1])
                    )

                    weight, target, path = get_target_and_path(map_weight)

                    weight_tmp = baloon.weight
                    target_tmp = baloon.target

                    baloon.target = target
                    baloon.weight = weight
                    baloon.path = path

                    if weight_tmp in map_weight.keys():
                        map_weight[weight_tmp].append(target_tmp)
                    else:
                        map_weight[weight_tmp] = [target_tmp]

                baloon.layer += baloon.path[0]
                baloon.total_path.append(baloon.path.pop(0))
            else:
                pass
                # print(f"Baloon is dead at turn {nb_tour}")
                # baloon.total_path.append(0)
        print(turn)
        if show_visu:
            from src.visualisateur import visu_creation

            visu_creation(game)
        game.push_baloons()

    liste_instructe = []
    for i in game.list_baloon:
        liste_instructe.append(i.total_path)
    print(f"Instructions: {liste_instructe}")
    return liste_instructe
