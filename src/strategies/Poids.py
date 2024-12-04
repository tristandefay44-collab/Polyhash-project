from src.datas import Game, Baloon
from src.graph import Graph
def strategie(game: Game) -> list[list[int]]:
    nb_tour=0
    index=0
    map_weight= dict(sorted(game.weight_list().copy().items(), key=lambda t: t[0],reverse=True))
    graph=Graph(game.board)
    for _ in range(game.n_ballons):
        game.list_baloon.append(Baloon(game.board.start,game.board.start,-1,0))

    while nb_tour<game.turn_count:
        current_baloon=game.list_baloon[index]

        if current_baloon.target== game.board.start: #initialisation des cibles des ballons
            first_weight = next(iter(map_weight.keys()))
            first_target = next(iter(map_weight.values()))
            current_baloon.target=first_target[0]
            current_baloon.weight=first_weight
            map_weight[next(iter(map_weight.keys()))].pop(0)
            if len(map_weight[next(iter(map_weight.keys()))])==0:
                del map_weight[next(iter(map_weight.keys()))]
            current_baloon.layer=0
            current_baloon.total_path.append(1)
            current_baloon.path=graph.path((current_baloon.pos[0],current_baloon.layer,current_baloon.pos[1]),current_baloon.target)[1]
            

        elif current_baloon.pos==current_baloon.target:
            first_weight = next(iter(map_weight.keys()))
            first_target = next(iter(map_weight.values()))
            weight_tmp=current_baloon.weight
            target_tmp=current_baloon.target
            current_baloon.target=first_target[0]
            current_baloon.weight=first_weight
            if weight_tmp in map_weight.keys():
                map_weight[weight_tmp].append(target_tmp)
            else :
                map_weight[weight_tmp]=first_target
            print(current_baloon)
            print(current_baloon.target)
            current_baloon.path=graph.path((current_baloon.pos[0],current_baloon.layer,current_baloon.pos[1]),current_baloon.target)[1]
            print(current_baloon.path)
        if nb_tour!=0:
            current_baloon.layer += current_baloon.path[0]
            current_baloon.total_path.append(current_baloon.path.pop(0))
        
        index+=1
        if index==game.n_ballons:
            nb_tour+=1 
            """print(game.list_baloon[0])
            print(game.list_baloon[0].target)
            print(game.list_baloon[0].total_path)"""
            game.push_baloons()
            index=0
    liste_instructe=[]
    for i in game.list_baloon:
        liste_instructe.append(i.total_path)
    return liste_instructe