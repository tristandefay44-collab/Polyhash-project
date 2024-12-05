import math
from src.datas import Game, Baloon
from src.graph import Graph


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
    graph: Graph,
    current_pos: tuple[int, int, int],
):
    weight = get_max_weigth(weight_dict)

    # Get a target and its path
    i = -1
    path = None
    target: tuple[int, int, int] = (0, 0, 0)
    while path == None or len(path) == 0:
        i += 1
        target = weight_dict[weight][i]
        path = graph.path2(
            current_pos,
            target,
        )
        if i == len(weight_dict[weight]) - 1 and (path == None or len(path) == 0):
            weight = get_max_weigth(weight_dict, weight)
            i = 0
    print(f"Weight selected: {weight} | Point selected: {weight_dict[weight][i]}")
    print(f"Path selected: {path}")
    weight_dict[weight].pop(i)
    return weight, target, path


def strategie(game: Game) -> list[list[int]]:
    nb_tour = 0
    index = 0
    map_weight = dict(
        sorted(game.weight_list().copy().items(), key=lambda t: t[0], reverse=True)
    )
    graph = Graph(game.board)
    for _ in range(game.n_ballons):
        game.list_baloon.append(Baloon(game.board.start, game.board.start, -1, 0))

    while nb_tour < game.turn_count:
        current_baloon = game.list_baloon[index]
        if current_baloon.alive:
            if (
                current_baloon.target == game.board.start
            ):  # initialisation des cibles des ballons
                # Deploy baloon
                current_baloon.layer = 0
                current_baloon.total_path.append(1)

                # Get weight, target and path
                weight, target, path = get_target_and_path(
                    map_weight,
                    graph,
                    (
                        current_baloon.pos[0],
                        current_baloon.layer,
                        current_baloon.pos[1],
                    ),
                )

                # Set
                current_baloon.target = target
                current_baloon.weight = weight
                current_baloon.path = path

            elif (
                current_baloon.pos == current_baloon.target
                or len(current_baloon.path) == 0
            ):
                # For comments, refere yourself to above commented code
                weight, target, path = get_target_and_path(
                    map_weight,
                    graph,
                    (
                        current_baloon.pos[0],
                        current_baloon.layer,
                        current_baloon.pos[1],
                    ),
                )

                weight_tmp = current_baloon.weight
                target_tmp = current_baloon.target

                current_baloon.target = target
                current_baloon.weight = weight
                current_baloon.path = path

                if weight_tmp in map_weight.keys():
                    map_weight[weight_tmp].append(target_tmp)
                else:
                    map_weight[weight_tmp] = [target_tmp]

            if nb_tour != 0:
                current_baloon.layer += current_baloon.path[0]
                current_baloon.total_path.append(current_baloon.path.pop(0))
        else:
            pass
            # print(f"Baloon is dead at turn {nb_tour}")
            # current_baloon.total_path.append(0)
        index += 1
        if index == game.n_ballons:
            nb_tour += 1
            """print(game.list_baloon[0])
            print(game.list_baloon[0].target)
            print(game.list_baloon[0].total_path)"""
            game.push_baloons()
            index = 0
    liste_instructe = []
    for i in game.list_baloon:
        liste_instructe.append(i.total_path)
    print(f"Instructions: {liste_instructe}")
    return liste_instructe
