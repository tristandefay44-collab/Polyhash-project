from src.datas.baloon import Baloon
from src.datas.board import WeightBoard, WindBoard
from src.datas.types import Coordinates, Wind


class Game:
    board: WindBoard
    turn_count: int
    radius: int

    baloons: list[Baloon]

    def __init__(
        self,
        grid: list[list[Wind]],
        start: Coordinates,
        targets: list[Coordinates],
        turn_count: int,
        radius: int,
        number_baloons: int,
    ) -> None:
        self.board = WindBoard(grid, start, targets)
        self.turn_count = turn_count
        self.radius = radius
        self.baloons = [
            Baloon(start, (self.board.layers, self.board.height, self.board.width))
            for _ in range(number_baloons)
        ]

    def in_range(self, a: Coordinates, b: Coordinates):
        xa, za = a
        xb, zb = b

        distance_normal = (xa - xb) ** 2 + (za - zb) ** 2
        if za > zb:
            distance_east_west = (xa - xb) ** 2 + (za - self.board.width - zb) ** 2
        else:
            distance_east_west = (xa - xb) ** 2 + (zb - self.board.width - za) ** 2

        return distance_normal <= self.radius**2 or distance_east_west <= self.radius**2

    def weight(self, pos: Coordinates, target_list: list[Coordinates] = None) -> int:
        """
        Get how many targets will be covered if a baloon is in the chosed position
        """
        s = 0
        if target_list is None:
            target_list = self.board.targets
        for target in target_list:
            if self.in_range(pos, target):
                s += 1
        return s

    def weight_board(self, concider_baloon: bool = False):
        total_grid = []
        targets = self.board.targets.copy()
        if concider_baloon:
            targets = []
            for target in targets:
                add = True
                for baloon in self.baloons:
                    if baloon.pos[1] != -1 and self.in_range(target, baloon):
                        add = False
                if add:
                    targets.append(target)

        for x in range(self.board.height):
            line = []
            for z in range(self.board.width):
                line.append(self.weight((x, z), targets))
            total_grid.append(line)

        return WeightBoard(total_grid)

    def weight_coords(self, concider_baloon: bool = False):
        board = self.weight_board(concider_baloon)

        pos_by_weight: dict[int, Coordinates] = dict()
        for pos, value in board:
            if value != 0:
                if pos_by_weight.get(value) is not None:
                    pos_by_weight[value].append(pos)
                else:
                    pos_by_weight[value] = [pos]

        return pos_by_weight

    def push_baloons(self):
        """
        Move the baloons according to their current position
        """
        for baloon in self.baloons:
            if baloon.alive and baloon.pos[1] != -1:
                wind = self.board[baloon.pos]
                baloon.push(wind)

    def clusters(self):
        """
        Find the clusters of targets on the target map's.
        A clusters of target is several targets which are very close or next to each other.
        Final goal is to use them to reduce path finding at a specific and interesting area.
        """
        placement = {i: 0 for i in range(self.board.width)}
        cluster_cols = []
        for t in self.board.targets: #find the colomns with target+radius in it
            for y in range(self.radius + 1):
                col = (t[1] + y) % self.board.width
                placement[col] += 1

        start, end = None, None
        for col in range(self.board.width): #find the stripes of colomns, vertical stripes of clusters, with targets in it
            if placement[col] > 0: 
                if start is None: #starting a new stripe
                    start = col
                end = col
            elif start is not None:
                cluster_cols.append([start, end])
                start, end = None, None

        if start is not None: #case where the extrem right cluster join the extrem left one
            if cluster_cols and cluster_cols[0][0] == 0:
                cluster_cols[0][0] = start
            else:
                cluster_cols.append([start, self.board.width - 1])

        final_clusters = []
        for cluster in cluster_cols: #find the stripes of rows in the stripes clusters where there is no target+radius
            ystart, yend = cluster[0], cluster[1]
            placement2 = {i: 0 for i in range(self.board.width)}
            for t in self.board.targets:
                if ystart <= t[0] <= yend: 
                    for x in range(self.radius + 1):
                        row = t[1] + x
                        if 0 <= row < self.board.height:
                            placement2[row] += 1

            xstart, xend = None, None
        for key in range(self.board.height): #reduced the vertical clusters by deleting the empty rows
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
