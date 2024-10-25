class Board:
    layers: list[list[tuple[int, int]]]
    start: tuple[int, int, int]
    targets: list[tuple[int, int]]

    def __init__(
        self,
        layers: list[tuple[int, int]],
        start: tuple[int, int],
        targets: list[tuple[int, int]],
    ) -> None:
        self.layers = layers
        self.start = start
        self.targets = targets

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
                if self.start == (i_row, i_col, 0) and (i_row, i_col) in self.targets:
                    text += "[ST] "
                elif self.start == (i_row, i_col, 0):
                    text += "[S ] "
                elif (i_row, i_col) in self.targets:
                    text += "[ T] "
                else:
                    text += "[  ] "
            print(text)


class Game:
    n_ballons: int
    turn_count: int
    ballon_radius: int

    board: Board

    def __init__(
        self,
        layers: list[tuple[int, int]],
        start: tuple[int, int],
        targets: list[tuple[int, int]],
        turn_count: int,
        ballon_radius: int,
        n_ballons: int,
    ) -> None:
        self.turn_count = turn_count
        self.ballon_radius = ballon_radius
        self.n_ballons = n_ballons

        self.board = Board(layers, start, targets)
