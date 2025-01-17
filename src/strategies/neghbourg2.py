from math import inf
from tqdm import trange
from src.datas.graph import WindGraph
from src.datas.types import Action, Coordinates, FullCoordinates
from src.datas.game import Game, Baloon

global dictionnaire,liste
dictionnaire={}

def nearest_target(baloon : Baloon,game: Game,graph: WindGraph,weighboard, dictionnaire ):
    path=None
    target=None
    ranges=0
    max_weight=0
    continu=True
    liste=[(baloon.pos)]
    liste_tampon=[]
    liste_utilise=[]
    while len(liste)>0 and ranges<30 :
        ranges+=1
        liste_tampon=[]
        current=liste.pop(0)
        for val in graph.edges[current]:
            if val not in liste_utilise:
                val2D=(val[0],val[2])
                current_weight=weighboard[val2D]
                if current_weight>max_weight and str(val2D) not in dictionnaire.keys():
                    max_weight = current_weight
                    target= val2D
                    continu=False
                else:
                    liste_tampon.append(val)
            
                if continu and len(liste_tampon)!=0: 
                    for i in liste_tampon:
                        if i not in liste:
                            liste.append(i)
                liste_utilise.append(val)
    if target is not None :
        path =graph.dijkstra(baloon.pos, target)
    elif target is None or all([v == 0 for v in path]): 
        return baloon.pos2d , [1,0,-1] , dictionnaire
    if path is not None:
        dico = deactivate(target,len(path)+game.radius,dictionnaire)
        return target, turn_path_to_actions(path) , dico
    else : 
        return baloon.pos2d , [1,0,-1] , dictionnaire

def deactivate(target,duration,dictionnaire): 
    dictionnaire[str(target)]=duration
    return dictionnaire

def activate(dictionnaire):
    dictionnaire2= dictionnaire.copy()
    for key in dictionnaire2.keys():
        if dictionnaire2[str(key)]==1:
            del dictionnaire[str(key)]
        else:
            dictionnaire[str(key)]-=1
    return dictionnaire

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
    nb_laché=0
    dictionnaire={}
    for turn in trange(game.turn_count):
        for baloon in game.baloons:
            if baloon.alive:
                print("ballon en vie")
                print(baloon.target)
                print(baloon.path)
                fly = True
                """if baloon.pos[1] == -1:
                    for b in game.baloons:
                        if b.pos[1] != -1 and game.in_range(b.pos2d, baloon.pos2d):
                            fly = False"""
                if fly:
                    if baloon.target == baloon.pos2d:
                        print("Got to target")
                        baloon.target = None

                    if baloon.target == None:
                        target, path,dictionnaire = nearest_target(baloon,game,wind_graph,weight_board,dictionnaire)
                        # Set
                        print("ballon envoyé")
                        baloon.current_path = path
                        baloon.target = target
            baloon.tick()

        game.push_baloons()
        activate(dictionnaire)
        print(dictionnaire)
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

