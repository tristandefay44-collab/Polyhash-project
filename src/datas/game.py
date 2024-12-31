from src.datas.baloon import Baloon
from src.datas.board import WeightBoard, WindBoard
from src.datas.types import Coordinates, FullCoordinates, Wind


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
        for baloon in self.baloons:
            if baloon.alive and baloon.pos[1] != -1:
                wind = self.board[baloon.pos]
                baloon.push(wind)
