from src.datas import Game, Baloon
from src.sanatize import sanatize_line


def parse_input_file(file: str) -> Game:
    """
    Parsing function to read informations from input file
    """
    with open(file, "r") as f:
        lines = list(map(sanatize_line, f.readlines()))
    # get board sizes
    n_rows, n_colls, n_layers = map(int, lines[0].split(" "))
    # get board "metadata"
    n_targets, ballon_radius, n_ballons, turn_count = map(int, lines[1].split(" "))

    # get position of start and targets
    start = tuple(map(int, lines[2].split(" ")))
    targets = []
    for i in range(n_targets):
        targets.append(tuple(map(int, lines[3 + i].split(" "))))
    # create the list of baloons
    list_baloon = []
    for nomber in range(n_ballons):
        list_baloon.append(Baloon(start, (0, 0), -1))
    # read board
    layers = []
    for i_layer in range(n_layers):
        rows = []
        for i_row in range(n_rows):
            rows.append(
                parse_row(lines[3 + n_targets + i_row + i_layer * n_rows], n_colls)
            )
        layers.append(rows)

    return Game(
        layers, start, targets, turn_count, ballon_radius, n_ballons, list_baloon
    )


def parse_row(line: str, n_colls: int) -> list[tuple[int, int]]:
    line_inted = list(map(int, line.split(" ")))  # interesting name,I know
    row: list[tuple[int, int]] = []
    for i_coll in range(n_colls):
        row.append((line_inted[i_coll * 2], line_inted[i_coll * 2 + 1]))
    return row


def make_output_file(file: str, result: list[list[int]]):
    with open(file, "w") as f:
        f.writelines("\n".join([" ".join(map(str, line)) for line in result]))
