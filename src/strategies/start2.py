from math import inf
from tqdm import trange
from src.datas.graph import WindGraph
from src.datas.types import Action, Coordinates, FullCoordinates
from src.datas.game import Game
from src.data import Board
from src.data import Baloon


def get_target_and_path(
    graph: WindGraph,
    current_pos: tuple[int, int, int],
):
    def nearest(self, current_pos, targets):
        d = []
        pa = []
        t = ()
        for i in range(len(targets)):
            d[i] = 1000000
            for j in range(self.gridsize[0]):
                t = (targets[i][0], j, targets[i][1])
                try:
                    p = graph.dijkstra(self, current_pos, t)
                except:
                    pass
                if len(p) < d[i]:
                    d[i] = len(p)
                    pa.append(p)
        min = 10000000
        for i in range(len(d)):
            if d[i] < min:
                dest = d[i]
                path = pa[i]
        return dest, path

    # Get a target and its path
    i = -1
    path = None
    target: FullCoordinates = (0, 0, 0)
    while path == None or len(path) == 1:
        i += 1
        target, path = nearest(self, current_pos, game.targets)
        path = graph.dijkstra(current_pos, target)
        if i == len(weight_dict[weight]) - 1 and (path == None or len(path) == 1):
            weight = get_max_weigth(weight_dict, weight)
            i = 0
    print(f"Weight selected: {weight} | Point selected: {weight_dict[weight][i]}")
    print(f"Path selected: {turn_path_to_actions(path)}")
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

    wind_graph = WindGraph(game.board, weight_board)
    points = 0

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
                        print("Got to target")
                        coords_for_weight[weight_board[baloon.target]].append(
                            baloon.target
                        )
                        baloon.target = None
                    if baloon.target == None:
                        weight, target, path = get_target_and_path(
                            coords_for_weight, wind_graph, baloon.pos
                        )

                        # Set
                        baloon.current_path = turn_path_to_actions(path)
                        baloon.target = target

            baloon.tick()

        game.push_baloons()

        for target in game.board.targets:
            if any(
                baloon.alive and game.in_range(baloon.pos2d, target)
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
