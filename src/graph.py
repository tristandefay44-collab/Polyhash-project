from math import sqrt
from src.datas import Board


class Graph:
    vertices: list[tuple[int, int, int]] = []  # alors, ça veut dire sommets
    edges: list[tuple[tuple[int, int, int], tuple[int, int, int]]] = []
    dict_edges: dict[tuple[int,int,int],list[tuple[int,int,int]]] ={}
    def __init__(self, board: Board):
        for x in range(board.height):
            for z in range(board.width):
                for y in range(board.n_layers):
                    self.vertices.append((x, y, z))
                    self.dict_edges[(x,y,z)]=[]
                    wind = board.wind_for_coords(x, y, z)
                    dest = (x + wind[0], y, (z + wind[1]) % board.width)
                    if board.coordinates_on_board(dest[0], dest[2]):
                        for i in [-1, 0, 1]:
                            if y + i >= 0 and y + i < board.n_layers:
                                self.edges.append(((x, y + i, z), dest))
                                self.dict_edges[x,y,z].append(dest)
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

    def can_be_joined(self,start:tuple[int, int, int], target:tuple[int, int, int]):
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

    def better_can_be_join(self,start: tuple[int,int,int],target: tuple[int,int,int]):
        visited=[start]
        waiting_room=[start]
        dict=self.dict_edges.copy()
        while True:
            if waiting_room==[]:
                return False
            sommet=waiting_room.pop(0)
            if sommet==target:
                return True
            visited.append(sommet)
            for neighbourgh in dict[sommet]:
                if neighbourgh not in visited:
                    waiting_room.append(neighbourgh)
                    change=True
            if not change:
                break
        return False

# première fct : path (pas d'optimisation, juste essayer d'atteindre la cible) teste si 
# qu'est-ce qui rapproche le plus entre monter descendre ou prendre le vent direct
# choisit l'option la plus "rapprochante" 


    def path(self, target: tuple[int, int, int], start: tuple[int, int, int]): # basé sur l'algorithme de rien parce que flûte
        v = self.vertices
        e = self.edges
        xt = target[0]
        yt = target[1]
        zt = target[2]
        roof = 100
        pa = [(start[0],start[1]+1,start[2])]
        if not self.can_be_joined(target, start):
            return None
        else:
            x = start[0]
            y = start[1]
            z = start[2]
            while (x, y, z) != (xt, yt, zt):
                di = [10000000000,100000000,1000000000]
                p = [(),(),()]
                if y == 1 :
                    vy = [0,1]
                    for i in range(len(vy)):
                        y = y + vy[i]
                        da = sqrt((x - xt)**2 + (y - yt)**2 + (z - zt)**2)
                        n = self.dict_edges[(x,y,z)]
                        for i in range(len(n)):
                            if self.can_be_joined(start=n[i],target=target):
                                d = sqrt((n[i][0] - xt)**2 + (n[i][1] - yt)**2 + (n[i][2] - zt)**2)
                                if d < di[i]:
                                    di[i] = d
                                    p[i] = (n[i])
                            else:
                                pass
                elif y == roof:
                    vy = [0,-1]
                    for i in range(len(vy)):
                        y = y + vy[i]
                        da = sqrt((x - xt)**2 + (y - yt)**2 + (z - zt)**2)
                        n = self.dict_edges[(x,y,z)]
                        for i in range(len(n)):
                            if self.can_be_joined(start=n[i],target=target):
                                d = sqrt((n[i][0] - xt)**2 + (n[i][1] - yt)**2 + (n[i][2] - zt)**2)
                                if d < di[i]:
                                    di[i] = d
                                    p[i] = (n[i])
                            else:
                                pass
                else:
                    vy = [0,-1,1]
                    for i in range(len(vy)):
                        y = y + vy[i]
                        da = sqrt((x - xt)**2 + (y - yt)**2 + (z - zt)**2)
                        n = self.dict_edges[(x,y,z)]
                        for i in range(len(n)):
                            if self.can_be_joined(start=n[i],target=target):
                                d = sqrt((n[i][0] - xt)**2 + (n[i][1] - yt)**2 + (n[i][2] - zt)**2)
                                if d < di[i]:
                                    di[i] = d
                                    p[i] = (n[i])
                            else:
                                pass
                da = min(di)
                for i in range(3):
                    if di[i] == da:
                        pa.append(p[i])
                        x = p[i][0]
                        y = p[i][1]
                        z = p[i][2]
        return pa