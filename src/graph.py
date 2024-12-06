from math import sqrt
import math
from src.datas import Board


class Graph:
    vertices: list[tuple[int, int, int]] = []  # alors, ça veut dire sommets
    neighbours_of: dict[tuple[int, int, int], set[tuple[int, int, int]]] = {}

    def __init__(self, board: Board):
        for x in range(board.height):
            for z in range(board.width):
                for y in range(board.n_layers):
                    self.vertices.append((x, y, z))
                    wind = board.wind_for_coords(x, y, z)
                    dest = (x + wind[0], y, (z + wind[1]) % board.width)
                    for i in [-1, 0, 1]:
                        if y + i >= 0 and y + i < board.n_layers:
                            if board.coordinates_on_board(dest[0], dest[2]):
                                try:
                                    self.neighbours_of[(x, y + i, z)].add(dest)
                                except Exception:
                                    self.neighbours_of[(x, y + i, z)] = {dest}
                            else:
                                try:
                                    _ = self.neighbours_of[(x, y + i, z)]
                                except Exception:
                                    self.neighbours_of[(x, y + i, z)] = set()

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

    def can_be_joined(self, start: tuple[int, int, int], target: tuple[int, int]):
        visited = [start]
        waiting_room = [start]
        while True:
            if waiting_room == []:
                return False
            sommet = waiting_room.pop(0)
            if sommet[0] == target[0] and sommet[2] == target[1]:
                return True
            visited.append(sommet)
            for neighbourgh in self.neighbours_of[sommet]:
                if neighbourgh not in visited:
                    waiting_room.append(neighbourgh)
                    change = True
            if not change:
                break
        return False

    """
    def path(self, start: tuple[int, int, int], target: tuple[int, int]):
        xt = target[0]
        zt = target[1]
        pathing = [start]
        movement = []
        if not self.can_be_joined(start, target):
            return None
        else:
            x = start[0]
            y = start[1]
            z = start[2]
            while (x, z) != (xt, zt):
                distance_neighbour_target = []
                dist_point_target = sqrt((x - xt) ** 2 + (z - zt) ** 2)
                neighbours = list(self.neighbours_of[(x, y, z)])
                for j in range(len(neighbours)):
                    if (
                        self.can_be_joined(start=neighbours[j], target=target)
                        and self.neighbours_of[neighbours[j]] != []
                    ):
                        dist_point_target = sqrt(
                            (neighbours[j][0] - xt) ** 2 + (neighbours[j][2] - zt) ** 2
                        )
                        distance_neighbour_target.append(dist_point_target)
                next_dist = min(distance_neighbour_target)
                for i in range(len(distance_neighbour_target)):
                    if distance_neighbour_target[i] == next_dist:
                        pathing.append(neighbours[i])
                        movement.append(neighbours[i][1] - y)
                        x = neighbours[i][0]
                        y = neighbours[i][1]
                        z = neighbours[i][2]
        return pathing, movement
    """

    def path(self, start: tuple[int, int, int], target: tuple[int, int]):
        if not self.can_be_joined(start, target):
            return []
        x_prime = set()
        dist = {start: 0}
        for vert in self.vertices:
            if vert != start:
                dist[vert] = math.inf

        current = start
        preced = {}

        while (current[0], current[2]) != target:
            x_prime.add(current)
            for x in self.neighbours_of[current]:
                if x not in x_prime:
                    if dist[current] + 1 < dist[x]:
                        dist[x] = dist[current] + 1
                        preced[x] = current

            min_dist = math.inf
            for x in self.vertices:
                if x not in x_prime:
                    if dist[x] < min_dist:
                        current = x
                        min_dist = dist[x]
        result = []
        while current != start:
            pre = preced[current]
            result.insert(0, current[1] - pre[1])
            current = pre
        return result
