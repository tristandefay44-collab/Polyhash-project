from math import sqrt

from tqdm import tqdm

from src.graph import Graph


class Board:
    layers: list[list[list[tuple[int, int]]]]
    start: tuple[int, int]
    targets: list[tuple[int, int]]

    def __init__(
        self,
        layers: list[list[list[tuple[int, int]]]],
        start: tuple[int, int],
        targets: list[tuple[int, int]],
    ) -> None:
        self.layers = layers
        self.start = start
        self.targets = targets

    @property
    def n_layers(self):
        return len(self.layers)

    @property
    def height(self):
        return len(self.layers[0])

    @property
    def width(self):
        return len(self.layers[0][0])

    def print_board(self):
        # printing wind directions
        for layer in self.layers:
            for row in layer:
                print(row)
            print()

        # printing targets and start
        for i_row, row in enumerate(self.layers[0]):
            text = ""
            for i_col in range(len(row)):
                if self.start == (i_row, i_col) and (i_row, i_col) in self.targets:
                    text += "[ST] "
                elif self.start == (i_row, i_col):
                    text += "[S ] "
                elif (i_row, i_col) in self.targets:
                    text += "[ T] "
                else:
                    text += "[  ] "
            print(text)

    def coordinates_on_board(self, x: int, z: int):
        return (
            x >= 0 and x < len(self.layers[0]) and z >= 0 and z < len(self.layers[0][0])
        )

    def wind_for_coords(self, x: int, y: int, z: int) -> tuple[int, int]:
        return self.layers[y][x][z]

    def path_from_a_to_b(self, xa: int, ya: int, za: int, xb: int, zb: int):
        pass

    def nearest(self, coordonees: list[tuple[int, int]], baloon: tuple[int, int]):
        dmin = 100000
        best = -1
        for i in range(len(coordonees)):
            if (
                sqrt(
                    (coordonees[i][0] - baloon[0]) ** 2
                    + (coordonees[i][1] - baloon[1]) ** 2
                )
            ) < dmin:
                dmin = sqrt(
                    (coordonees[i][0] - baloon[0]) ** 2
                    + (coordonees[i][1] - baloon[1]) ** 2
                )
                best = i
        return coordonees[best]


class Baloon:
    def __init__(
        self,
        pos: tuple[int, int],
        target: tuple[int, int],
        layer: int,
        weight: int,
    ) -> None:
        self.pos = pos
        self.target = target
        self.layer = layer
        self.weight = weight
        self.path = []
        self.total_path = []
        self.alive = True

    def __str__(self) -> str:
        return str(self.pos) + " y=" + str(self.layer)


class Game:
    list_baloon: list[Baloon]
    turn_count: int
    baloon_radius: int

    board: Board

    def __init__(
        self,
        layers: list[tuple[int, int]],
        start: tuple[int, int],
        targets: list[tuple[int, int]],
        turn_count: int,
        baloon_radius: int,
        n_baloons: int,
    ) -> None:
        self.turn_count = turn_count
        self.baloon_radius = baloon_radius
        self.n_baloons = n_baloons
        self.list_baloon = [Baloon(start, start, -1, 0) for _ in range(n_baloons)]
        self.board = Board(layers, start, targets)

    def a_in_range_b(self, xa: int, za: int, xb: int, zb: int):
        distance_normal = (xa - xb) ** 2 + (za - zb) ** 2
        if za > zb:
            distance_east_west = (xa - xb) ** 2 + (za - self.board.width - zb) ** 2
        else:
            distance_east_west = (xa - xb) ** 2 + (zb - self.board.width - za) ** 2

        return (
            distance_normal <= self.baloon_radius**2
            or distance_east_west <= self.baloon_radius**2
        )

    def weight(self, x: int, z: int) -> int:
        s = 0
        for target in self.board.targets:
            if self.a_in_range_b(x, z, target[0], target[1]):
                s += 1
        return s

    def weight_board(self):
        total_grid = []
        for x in range(self.board.height):
            line = []
            for z in range(self.board.width):
                line.append(self.weight(x, z))
            total_grid.append(line)
        return total_grid

    def weight_board_with_bloon(self):
        if self.list_baloon == []:
            return None
        board = self.weight_board().copy()
        for baloon in self.list_baloon:
            for x in range(self.baloon_radius):
                for z in range(self.baloon_radius):
                    if self.a_in_range_b(
                        self,
                        baloon.pos[0],
                        baloon.pos[1],
                        baloon.pos[0] - x,
                        baloon.pos[1] - z,
                    ):
                        board[baloon.pos[0] - x][baloon.pos[1] - z] = 0
        return board

    def weight_list(self):
        total_grid = self.weight_board()
        target_by_weight = {}
        for i_x, x in enumerate(total_grid):
            for i_z, z in enumerate(x):
                if z != 0:
                    if target_by_weight.get(z) is not None:
                        target_by_weight[z].append((i_x, i_z))
                    else:
                        target_by_weight[z] = [(i_x, i_z)]
        return target_by_weight

    def weight_ratioed(
        self, graph: Graph, start: tuple[int, int, int]
    ) -> dict[float, (tuple[tuple[int, int], list[int]])]:
        total_grid = self.weight_board()
        print(f"Calculating map weight")
        target_by_weight = {}
        for i_x, x in enumerate(total_grid):
            for i_z, z in enumerate(x):
                if z != 0:
                    print(i_x, i_z)
                    can_be_joined = False
                    for i_y in range(self.board.n_layers):
                        if graph.can_be_joined(start, (i_x, i_y, i_z)):
                            can_be_joined = True
                    if can_be_joined:
                        print(can_be_joined)
                        path = graph.path(start, (i_x, i_z))
                        print(len(path), i_x, i_z, start)
                        if len(path) != 0:
                            z = z / len(path)
                            if target_by_weight.get(z) is not None:
                                target_by_weight[z].append(((i_x, i_z), path))
                            else:
                                target_by_weight[z] = [((i_x, i_z), path)]
        print(f"Calculated map weight")
        return target_by_weight

    def push_baloons(self):
        for baloon in filter(lambda b: b.alive, self.list_baloon):
            try:
                wind = self.board.wind_for_coords(
                    baloon.pos[0], baloon.layer, baloon.pos[1]
                )
                baloon.pos = (
                    baloon.pos[0] + wind[0],
                    (baloon.pos[1] + wind[1]) % self.board.width,
                )
            except IndexError:
                print("A baloon died")
                baloon.alive = False
