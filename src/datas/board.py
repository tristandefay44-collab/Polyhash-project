from math import sqrt
from src.datas.types import Coordinates, FullCoordinates, Wind


class WindBoard:
    board: dict[FullCoordinates, Wind] = dict()
    layers: int
    height: int = 0
    width: int = 0

    min_x: int
    min_z: int

    start: Coordinates

    targets: list[Coordinates]

    def __init__(
        self,
        grid: list[list[list[Wind]]],
        start: tuple[int, int],
        targets: list[Coordinates],
        min_x: int = 0,
        min_z: int = 0,
    ) -> None:
        self.start = start
        self.targets = targets

        self.min_x = min_x
        self.min_z = min_z

        self.layers = len(grid)
        for y, layer in enumerate(grid):
            self.height = len(layer) + min_x
            for x, line in enumerate(layer):
                self.width = len(line) + min_z
                for z, wind in enumerate(line):
                    self.board[(x, y, z)] = wind

    def __getitem__(self, pos: FullCoordinates):
        return self.board[pos]

    def __setitem__(self, pos: FullCoordinates, value: Wind):
        self.board[pos] = value

    def is_in_bound(self, pos: FullCoordinates):
        return (
            pos[0] >= self.min_x
            and pos[1] >= 0
            and pos[2] >= self.min_z
            and pos[0] < self.height
            and pos[1] < self.layers
            and pos[2] < self.width
        )

    def __iter__(self):
        for p, t in self.board.items():
            yield p, t

    def reduce(self, a: Coordinates, b: Coordinates) -> "WindBoard":
        """
        Create a sub board only reduced to the rectangle from point A to B
        """
        xa, za = a
        xb, zb = b

        if xa > xb:
            xa, xb = xb, xa

        if abs(za - zb) > self.width:
            if za > zb:
                zb, za = za, zb
            else:
                za, zb = zb, za
        else:
            if za > zb:
                za, zb = zb, za
            else:
                zb, za = za, zb

        new_grid = []
        for y in range(self.layers):
            layer = []
            for x in range(xa, xb + 1):
                line = []
                for z in range(za, za + abs(za - zb) + 1):
                    line.append(self[(x, y, z % self.width)])
                layer.append(line)
            new_grid.append(layer)

        return WindBoard(new_grid, self.start, None, xa, za)


class WeightBoard:
    board: dict[Coordinates, int] = dict()
    height: int
    width: int = 0

    def __init__(
        self,
        grid: list[list[int]],
    ) -> None:

        self.height = len(grid)
        for x, line in enumerate(grid):
            self.width = len(line)
            for y, weight in enumerate(line):
                self.board[(x, y)] = weight

    def __getitem__(self, pos: Coordinates):
        return self.board[pos]

    def __setitem__(self, pos: Coordinates, value: Wind):
        self.board[pos] = value

    def is_in_bound(self, pos: Coordinates):
        return (
            pos[0] >= 0 and pos[1] >= 0 and pos[0] < self.height and pos[1] < self.width
        )

    def __iter__(self):
        for p, t in self.board.items():
            yield p, t

    def find_all(self, value: int):
        return [pos for pos, val in self if val == value]
