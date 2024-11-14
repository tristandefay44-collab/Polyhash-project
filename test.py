print('uwu')

def shortest_path(graph: Graph,target: tuple[int, int],start: tuple[int, int]): # basé sur l'algorithme de Dijskktra
    v=graph.vertices
    e=graph.edges
    neighbours=[]
    dist={}
    explored=[target]
    for i in range(len(e)):
        if e[i][0] == start:
            neighbours.append(e[i][1])
            dist(e[i][1])=1
    for i in range(len(e)):
         

        