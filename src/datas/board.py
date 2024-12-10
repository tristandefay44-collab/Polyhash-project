from src.datas.types import Coordinates, FullCoordinates, Wind


class WindBoard:
    board: dict[FullCoordinates, Wind] = dict()
    layers: int
    height: int = 0
    width: int = 0

    start: Coordinates

    targets: list[Coordinates]

    def __init__(
        self,
        grid: list[list[list[Wind]]],
        start: tuple[int, int],
        targets: list[Coordinates],
    ) -> None:
        self.start = start
        self.targets = targets

        self.layers = len(grid)
        for y, layer in enumerate(grid):
            self.height = len(layer)
            for x, line in enumerate(layer):
                self.width = len(line)
                for z, wind in enumerate(line):
                    self.board[(x, y, z)] = wind

    def __getitem__(self, pos: FullCoordinates):
        return self.board[pos]

    def __setitem__(self, pos: FullCoordinates, value: Wind):
        self.board[pos] = value

    def is_in_bound(self, pos: FullCoordinates):
        return (
            pos[0] >= 0
            and pos[1] >= 0
            and pos[2] >= 0
            and pos[0] < self.height
            and pos[1] < self.layers
            and pos[2] < self.width
        )

    def __iter__(self):
        for p, t in self.board.items():
            yield p, t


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

    def __getitem__(self, pos: FullCoordinates):
        return self.board[pos]

    def __setitem__(self, pos: FullCoordinates, value: Wind):
        self.board[pos] = value

    def is_in_bound(self, pos: FullCoordinates):
        return (
            pos[0] >= 0 and pos[1] >= 0 and pos[0] < self.height and pos[1] < self.width
        )

    def __iter__(self):
        for p, t in self.board.items():
            yield p, t

    def find_all(self, value: int):
        return [pos for pos, val in self if val == value]
