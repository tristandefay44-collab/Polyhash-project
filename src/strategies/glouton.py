from math import inf
from tqdm import trange
from src.datas.graph import WindGraph
from src.datas.types import Action, Coordinates, FullCoordinates
from src.datas.game import Game
from src.datas.board import WindBoard
from src.datas.baloon import Baloon


def get_target_and_path(
    graph: WindGraph,
    current_pos: tuple[int, int, int], 
    targets,
    layers
):
    def nearest(self, current_pos, targets):
        d = {i: float('inf') for i in range(len(targets))}
        pa = {i: None for i in range(len(targets))}

        for i in range(len(targets)): 

                path = graph.dijkstra(self, current_pos, targets[i])
                if path is None :
                    pass
                else :
                    dist = len(path)  
                    if dist < d[i]:
                        d[i] = dist
                        pa[i] = path
                
        min_dist = float('inf')
        dest, path = None, None
        for i in range(len(targets)):
            if d[i] < min_dist:
                min_dist = d[i]
                dest = targets[i]
                path = pa[i]

        if dest is None:
            raise ValueError("Aucune cible atteignable.")

        return dest, path

    # Get a target and its path
    i = -1
    path = None
    target: FullCoordinates = (0, 0, 0)
    while path == None or len(path) == 1:
        i += 1
        target, path = nearest(graph, current_pos, targets)
        path = graph.dijkstra(current_pos, target)
    print(f"Path selected: {turn_path_to_actions(path)}")
    return target, path


def turn_path_to_actions(path: list[FullCoordinates]) -> list[Action]:
    actions = []
    for i, v in enumerate(path[1:]):
        actions.append(v[1] - path[i][1])
    return actions


def run(game: Game, show_visu: bool = False) -> list[list[Action]]:

    wind_graph = WindGraph(game.board)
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
                        baloon.target = None
                    if baloon.target == None:
                        target, path = get_target_and_path(
                        wind_graph, baloon.pos, game.board.targets, game.board.layers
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
