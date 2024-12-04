from math import sqrt
from src.datas import Board


class Graph:
    vertices: list[tuple[int, int, int]] = []  # alors, ça veut dire sommets
    edges: list[tuple[tuple[int, int, int], tuple[int, int, int]]] = []
    dict_edges: dict[tuple[int, int, int], set[tuple[int, int, int]]] = {}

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
                                try:
                                    self.dict_edges[(x, y + i, z)].add(dest)
                                except Exception:
                                    self.dict_edges[(x, y + i, z)] = {dest}

    def is_connexe(self):
        visited = [self.edges[0][0], self.edges[0][1]]
        waiting_room = []
        edges = self.edges
        while True:
            change = False
            for j in edges:
                if j[0] in visited and j[1] not in visited:
                    visited.append(j[1])
                    change = True
                elif j[1] not in visited and j[0] not in visited:
                    waiting_room.append(j)
            if not change:
                break
            edges = waiting_room
            waiting_room = []
        return visited == self.vertices

    def can_be_joined(self, start: tuple[int, int, int], target: tuple[int, int, int]):
        visited = [start]
        waiting_room = [start]
        while True:
            if waiting_room == []:
                return False
            sommet = waiting_room.pop(0)
            if sommet == target:
                return True
            visited.append(sommet)
            for neighbourgh in self.dict_edges[sommet]:
                if neighbourgh not in visited:
                    waiting_room.append(neighbourgh)
                    change = True
            if not change:
                break
        return False

    def path(self, start: tuple[int, int, int], target: tuple[int, int, int]):
        xt = target[0]
        yt = target[1]
        zt = target[2]
        pathing = [start]
        movement = []
        if not self.can_be_joined(start, target):
            return None
        else:
            x = start[0]
            y = start[1]
            z = start[2]
            while (x, y, z) != (xt, yt, zt):
                distance_neighbour_target = []
                dist_point_target = sqrt((x - xt) ** 2 + (y - yt) ** 2 + (z - zt) ** 2)
                neighbours = list(self.dict_edges[(x, y, z)])
                for j in range(len(neighbours)):
                    if self.can_be_joined(start=neighbours[j], target=target):
                        dist_point_target = sqrt(
                            (neighbours[j][0] - xt) ** 2
                            + (neighbours[j][1] - yt) ** 2
                            + (neighbours[j][2] - zt) ** 2
                        )
                        distance_neighbour_target.append(dist_point_target)
                next_dist = min(distance_neighbour_target)
                for i in range(len(distance_neighbour_target)):
                    if distance_neighbour_target[i] == next_dist:
                        if (x, y, z) != (xt, yt, zt):
                            pathing.append(neighbours[i])
                        else:
                            pathing.append(neighbours[i][0],neighbours[i][2])
                        movement.append(y - neighbours[i][1])
                        x = neighbours[i][0]
                        y = neighbours[i][1]
                        z = neighbours[i][2]
        return pathing, movement
