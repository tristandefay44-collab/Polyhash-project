from src.datas import Board


class Graph:
    vertices: list[tuple[int, int, int]] = []  # alors, ça veut dire sommets
    edges: list[tuple[tuple[int, int, int], tuple[int, int, int]]] = []

    def __init__(self, board: Board):
        for x in range(board.height):
            for z in range(board.width):
                for y in range(board.n_layers):
                    self.vertices.append((x, y, z))
                    wind = board.wind_for_coords(x, y, z)
                    dest = (x + wind[0], y, (z + wind[1]) % board.width)
                    if board.coordinates_on_board(dest[0], dest[2]):
                        for i in [-1, 0, 1]:
                            if y + i >= 0 and y + i < board.n_layers:
                                self.edges.append(((x, y + i, z), dest))

    def is_connexe(self):
        visited=[self.edges[0][0],self.edges[0][1]]
        waiting_room=[]
        edges=self.edges
        while True:
            change=False
            for j in edges:
                if j[0] in visited and j[1] not in visited:
                    visited.append(j[1])
                    change=True
                elif j[1] not in visited and j[0] not in visited:
                    waiting_room.append(j)
            if not change:
                break
            edges=waiting_room
            waiting_room=[]
        return visited==self.vertices

    def can_be_joined(self,start:list[tuple[int, int, int]], target:list[tuple[int, int, int]]):
        visited=[start]
        waiting_room=[]
        edges=self.edges.copy()
        while True:
            change=False
            for j in edges:
                if j[0] in visited and j[1] not in visited:
                    visited.append(j[1])
                    change=True
                elif j[1] not in visited and j[0] not in visited:
                    waiting_room.append(j)
            if target in visited:
                return True
            if not change:
                break
            edges=waiting_room
            waiting_room=[]
        
        return False


# première fct : path (pas d'optimisation, juste essayer d'atteindre la cible) teste si 
# qu'est-ce qui rapproche le plus entre monter descendre ou prendre le vent direct
# choisit l'option la plus "rapprochante" 


def path(graph: Graph, target: tuple[int, int, int], start: tuple[int, int, int]): # basé sur l'algorithme de 
    v = graph.vertices
    e = graph.edges
    xt = target[0]
    yt = target[1]
    zt = target[2]
    