from math import inf
from tqdm import trange
from src.datas.graph import WindGraph
from src.datas.types import Action, Coordinates, FullCoordinates
from src.datas.game import Game, Baloon
global dictionnaire,liste

liste=[]
dictionnaire={}

def nearest_target(baloon : Baloon,game: Game,graph: WindGraph,weighboard ):
    global dictionnaire
    path=None
    ranges=0
    max_weight=0
    while path is None or ranges <6:
        ranges+=1
        for x in range(ranges*2+1):
            for z in range(ranges*2+1):
                position=(baloon.pos[0]+x-ranges,baloon.pos[2]+z-ranges)
                tot_posi=(baloon.pos[0]+x-ranges,baloon.pos[1],baloon.pos[2]+z-ranges)
                if position not in dictionnaire.keys() and weighboard.is_in_bound(position):
                    current_weight=weighboard[position]
                    if current_weight>max_weight:
                        max_weight=current_weight
                        target= position
                        print(target)
                        path=graph.djikstra(baloon.pos,position)
                    elif current_weight==max_weight:
                        path2= graph.djikstra(baloon.pos,position)  # position est que (x, z) sauf que dijkstra prend
                                                                # (x,y,z) pour le premier argument
                        if path2 is not None:
                            print(position)
                            if path is None :
                                target = position
                                path = path2
                            if len(path)> len(path2):
                                target = position
                                path = path2
    print("lààààà")
    print(path)
    deactivate(target,len(path)+game.radius)
    return target, turn_path_to_actions(path)

def deactivate(target,duration): 
    global dictionnaire
    dictionnaire[str(target)]=duration

def activate():
    global dictionnaire, liste
    dictionnaire2= dictionnaire.copy()
    for key in dictionnaire2.keys():
        if dictionnaire2[str(key)]==1:
            del dictionnaire[str(key)]
        else:
            dictionnaire[str(key)]-=1

def turn_path_to_actions(path: list[FullCoordinates]) -> list[Action]:
    actions = []
    for i, v in enumerate(path[1:]):
        actions.append(v[1] - path[i][1])
    return actions

def run(game: Game, show_visu: bool = False) -> list[list[Action]]:
    global dictionnaire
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
                        baloon.target = None

                    if baloon.target == None:
                        target, path = nearest_target(baloon,game,wind_graph,weight_board)
                        print("///////////////////////////")
                        print(dictionnaire)
                        print(target)
                        print("///////////////////////////")
                        # Set
                        baloon.current_path = path
                        baloon.target = target
            baloon.tick()

        game.push_baloons()
        activate()
        print(f"TURN {turn}")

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
