import argparse
from src.output import make_output_file
from src.parser_ import parse_input_file
from src.visualisateur import excel_creation

from src.strategies.random import strategie as random
from src.strategies.basic_weight import strategie as basic_weight


def start():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file", type=str)
    parser.add_argument("output_file", type=str)
    parser.add_argument("--method", type=str, required=False, default="basic_weight")
    parser.add_argument("--coords", type=str, required=False)
    parser.add_argument("--show_grid", required=False, action="store_true")
    parser.add_argument("--make_excel", required=False, action="store_true")
    args = parser.parse_args()

    input_file = args.input_file
    output_file = args.output_file
    show_grid = args.show_grid
    make_excel = args.make_excel
    method = args.method
    coords = args.coords

    print(f"Reading file {input_file}")
    game = parse_input_file(input_file)
    print(
        f"Game created: {len(game.board.layers)}x{len(game.board.layers[0])}x{len(game.board.layers[0][0])} board"
    )
    if show_grid:
        game.board.print_board()
        print(game.weight_list())
    if make_excel:
        print(excel_creation(game, "_" + input_file[9]))
        return
    if coords is not None:
        coords = tuple(map(int, coords.split(" ")))
        print(game.board.wind_for_coords(coords[0], coords[1], coords[2]))
        return

    match method:
        case "random":
            result = random(game)
        case "basic_weight":
            result = basic_weight(game)
        case _:
            result = random(game)

    make_output_file(output_file, result)


if __name__ == "__main__":
    start()
