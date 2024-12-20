from math import inf
from src.datas.types import Coordinates, FullCoordinates
from src.datas.board import WeightBoard, WindBoard


class WindGraph:
    edges: dict[FullCoordinates, set[FullCoordinates]] = dict()
    weight_board: WeightBoard
    max_weight: int

    def __init__(self, board: WindBoard, wboard: WeightBoard):
        self.weight_board = wboard
        self.max = 0
        for _, v in self.weight_board:
            if self.max < v:
                self.max = v
        for pos, wind in board:
            dest = (pos[0] + wind[0], pos[1], (pos[2] + wind[1]) % board.width)
            for action in (-1, 0, 1):
                new_pos = (pos[0], pos[1] + action, pos[2])
                if board.is_in_bound(new_pos):
                    if board.is_in_bound(dest):
                        if self.edges.get(new_pos) is not None:
                            self.edges[new_pos].add(dest)
                        else:
                            self.edges[new_pos] = {dest}
                    else:
                        if self.edges.get(new_pos) is None:
                            self.edges[new_pos] = set()

        # Add the start in the graph
        x, z = board.start
        wind = board[x, 0, z]
        dest = (x + wind[0], 0, (z + wind[1]) % board.width)
        self.edges[(x, -1, z)] = {dest}

    def __getitem__(self, pos: FullCoordinates):
        return self.edges[pos]

    @property
    def vertices(self) -> set[FullCoordinates]:
        return set(self.edges.keys())

    def weight(
        self,
        a: FullCoordinates,
    ):
        return self.max - self.weight_board[(a[0], a[1])] + 1

    def can_be_joined(self, start: FullCoordinates, target: Coordinates):
        visited = {start}
        waiting_room = {start}

        while len(waiting_room) > 0:
            vertice = waiting_room.pop()
            visited.add(vertice)
            if vertice[0] == target[0] and vertice[2] == target[1]:
                return True
            else:
                for neighbour in self[vertice]:
                    if neighbour not in visited:
                        waiting_room.add(neighbour)
        return False

    djikstra_know_paths: dict[
        tuple[FullCoordinates, Coordinates], list[FullCoordinates]
    ] = dict()

    def dijkstra(
        self, start: FullCoordinates, end: Coordinates, height: int
    ) -> list[FullCoordinates]:
        dist = {node: float("inf") for node in self.vertices}
        dist[start] = 0
        queue = [start]
        backtrace = {start: None}
        while queue:
            node = queue.pop(0)
            for neigh in self[node]:
                distance = self.distance(node, neigh)
                if dist[neigh] > dist[node] + distance:
                    dist[neigh] = dist[node] + distance
                    queue.append(neigh)
                    backtrace[neigh] = node

        path = []
        current = (end[0], 0, end[1])
        for i in range(height):
            n = (end[0], i, end[1])
            if dist[n] < dist[current]:
                current = n
        while True:
            path.append(current)
            current = backtrace[current]
            if current is None:
                break
        return path[::-1], dist[end]

    def djikstra(
        self, start: FullCoordinates, end: Coordinates
    ) -> list[FullCoordinates]:
        if not self.can_be_joined(start, end):
            return None

        if self.djikstra_know_paths.get((start, end)):
            return self.djikstra_know_paths[(start, end)]

        x_prime = set()
        dist: dict[FullCoordinates, int | float] = dict()
        for vert in self.vertices:
            dist[vert] = inf
        dist[start] = 0

        current = start
        preced = {}
        while current[0] != end[0] or current[2] != end[1]:
            x_prime.add(current)
            for x in self[current]:
                if x not in x_prime:
                    d = dist[current] + self.weight(x)
                    # This make the path uses the most weightening path to go to it... it's not good at all
                    if d < dist[x]:
                        dist[x] = d
                        preced[x] = current

            min_dist = inf
            for x in self.vertices:
                if x not in x_prime:
                    if dist[x] < min_dist:
                        current = x
                        min_dist = dist[x]

        path = []
        while current != start:
            pre = preced[current]
            path.append(current)
            current = pre
        path.append(current)
        path.reverse()

        self.djikstra_know_paths[(start, end)] = path
        return path

    """def a_star(self, start: FullCoordinates, end: Coordinates
    ) -> list[FullCoordinates]:"""
