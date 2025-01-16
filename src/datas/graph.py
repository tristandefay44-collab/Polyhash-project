from math import inf
from src.datas.types import Coordinates, FullCoordinates
from src.datas.board import WeightBoard, WindBoard


class WindGraph:
    edges: dict[FullCoordinates, set[FullCoordinates]] = dict()

    def __init__(self, board: WindBoard, r: bool = True):
        for pos, wind in board:
            dest = (
                pos[0] + wind[0],
                pos[1],
                (pos[2] + wind[1]) % board.width if r else (pos[2] + wind[1]),
            )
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
        wind = board[(x, 0, z)]
        dest = (x + wind[0], 0, (z + wind[1]) % board.width if r else (z + wind[1]))
        self.edges[(x, -1, z)] = {dest}

    def __getitem__(self, pos: FullCoordinates):
        if not self.edges.get(pos):
            return set()
        return self.edges[pos]

    @property
    def vertices(self) -> set[FullCoordinates]:
        return set(self.edges.keys())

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

    dijkstra_know_paths: dict[
        tuple[FullCoordinates, Coordinates], list[FullCoordinates]
    ] = dict()

    def dijkstra(
        self, start: FullCoordinates, end: Coordinates
    ) -> list[FullCoordinates]:
        if not self.can_be_joined(start, end):
            return None

        if self.dijkstra_know_paths.get((start, end)):
            return self.dijkstra_know_paths[(start, end)]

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
                    d = dist[current] + 1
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

        self.dijkstra_know_paths[(start, end)] = path
        return path
    
    def clusters(self):
        placement = {i: 0 for i in range(self.board.width)}
        cluster_cols = []
        for t in self.targets:
            for y in range(self.radius + 1):
                col = (t[1] + y) % self.board.width
                placement[col] += 1

        start, end = None, None
        for key in range(self.board.width):
            if placement[key] > 0:
                if start is None:
                    start = key
                end = key
            elif start is not None: 
                cluster_cols.append([start, end])
                start, end = None, None

        if start is not None:
            if cluster_cols and cluster_cols[0][0] == 0: 
                cluster_cols[0][0] = start
            else: 
                cluster_cols.append([start, self.board.width - 1])

        final_clusters = []
        for key in cluster_cols:
            ystart,yend=key[0],key[1]
            placement2 = {i: 0 for i in range(self.board.width)}
            for t in self.targets:
                if ystart <= t[0] <= yend :
                    for x in range(self.radius + 1):
                        row = t[1] + x
                        if 0 <= row < self.board.height:
                            placement2[row] += 1

            xstart, xend = None, None
        for key in range(self.board.height):
            if placement2[key] > 0:
                if xstart is None:
                    xstart = key
                xend = key
            elif xstart is not None:
                final_clusters.append([[xstart, xend], [ystart, yend]])
                xstart, xend = None, None

        if xstart is not None:
            final_clusters.append([[xstart, xend], [ystart, yend]])

        return final_clusters
