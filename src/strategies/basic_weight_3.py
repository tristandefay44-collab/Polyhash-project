from math import inf
from tqdm import trange
from src.datas.graph import WindGraph
from src.datas.types import Action, Coordinates, FullCoordinates
from src.datas.game import Game

"""
diffence of basic_weight_3 with the 1 and 2 version is the implementation of clusters into the strategie to 
try to get a result on map d
"""

def get_max_weigth(
    weight_dict: dict[int, list[FullCoordinates]],
    banned: int = inf,
):
    for k in range(min(max(weight_dict.keys()), banned), 0, -1):
        if weight_dict[k] != [] and k < banned:
            return k
    return 0


def get_target_and_path(
    weight_dict: dict[int, list[tuple[int, int, int]]],
    current_pos: tuple[int, int, int],
    game: Game,
):
    weight = get_max_weigth(weight_dict)

    # Get a target and its path
    i = -1
    path = None
    target: FullCoordinates = (0, 0, 0)
    while path == None or len(path) == 1:
        i += 1
        target = weight_dict[weight][i]
        n_board = game.board.reduce((current_pos[0], current_pos[2]), target)
        graph = WindGraph(n_board, False)
        path = graph.dijkstra(current_pos, target)
        if i == len(weight_dict[weight]) - 1 and (path == None or len(path) == 1):
            weight = get_max_weigth(weight_dict, weight)
            i = 0
    weight_dict[weight].pop(i)
    return weight, target, path


def turn_path_to_actions(path: list[FullCoordinates]) -> list[Action]:
    actions = []
    for i, v in enumerate(path[1:]):
        actions.append(v[1] - path[i][1])
    return actions


def run(game: Game, show_visu: bool = False) -> list[list[Action]]:
    coords_for_weight = game.weight_coords()
    weight_board = game.weight_board()

    def reduced_target(targets, cluster):
        red_targ = []
        for i in range(len(targets)):
            if (
                cluster[0][0] <= targets[i][0] <= cluster[0][1] + 1
                and cluster[1][0] <= targets[i][1] <= cluster[1][1] + 1
            ):
                red_targ.append(targets[i])
        return red_targ

    def new_start(game, original_start, clusters):
        def nearest(game, current_pos, targets):
            d = {i: float("inf") for i in range(len(targets))}
            pa = {i: None for i in range(len(targets))}

            for i in range(len(targets)):

                path = game.graph.dijkstra(current_pos, targets[i])
                if path is None:
                    pass
                else:
                    dist = len(path)
                    if dist < d[i]:
                        d[i] = dist
                        pa[i] = path

            min_dist = float("inf")
            dest, path = None, None
            for i in range(len(targets)):
                if d[i] < min_dist:
                    min_dist = d[i]
                    dest = targets[i]
                    path = pa[i]

                if dest is None:
                    raise ValueError("Aucune cible atteignable.")

            return dest, path

        target_min = None
        min = 1000000000
        path_min = None

        for i in range(len(clusters[0][0], clusters[0][1])):
            dest, path = nearest(original_start, clusters)
            if len(path) < min:
                target_min = dest
                path_min = path
        return target_min, path_min

    points = 0

    if game.board.height > 30 and game.board.width > 30: #case where the map is too big to get a result in a reasonable time
        clusters = game.clusters()
        nstart = {i: [] for i in range(len(clusters))}
        reduced_target = {i: [] for i in range(len(clusters))}

        for i in range(len(clusters)): 
            nstart[i] = new_start(game.start, clusters[i])
            reduced_target[i] = reduced_target(game.board.targets, clusters[i]) #separating every targets between the corresponding clusters
            new_game = Game(
                game.grid,
                nstart[i][0],
                reduced_target[i],
                game.turn_count - len(nstart[i][1], game.radius),
            ) #creating a new game and graph for each cluster
            points += run(new_game)

        return points

    for turn in trange(game.turn_count):
        for baloon in game.baloons:
            if baloon.alive:
                fly = True
                if baloon.pos[1] == -1:
                    for b in game.baloons:
                        if b.pos[1] != -1 and game.in_range(b.pos2d, baloon.pos2d):
                            fly = False
                if fly:
                    if baloon.target == baloon.pos2d:
                        coords_for_weight[weight_board[baloon.target]].append(
                            baloon.target
                        )
                        baloon.target = None
                    if baloon.target == None:
                        weight, target, path = get_target_and_path(
                            coords_for_weight, baloon.pos, game
                        )

                        # Set
                        baloon.current_path = turn_path_to_actions(path)
                        baloon.target = target

            baloon.tick()

        game.push_baloons()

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

        if show_visu:
            from src.visualisateur import visu_creation

            visu_creation(game)

    print(f"Score: {points}")
    print(f"Instructions: {[b.path for b in game.baloons]}")
    return [b.path for b in game.baloons]
