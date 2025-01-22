"""
Main entrypoint
"""

import argparse
from time import time
import tracemalloc
from src.output import make_output_file
from src.parser_ import parse_input_file

from src.strategies.random import strategie as random
from src.strategies.basic_weight import run as basic_weight
from src.strategies.neighbourg import run as neighbourg
from src.strategies.glouton import run as glouton
from src.strategies.neghbourg2 import run as neghbourg2
from src.strategies.basic_weight_3 import run as bw3


def start():
    # Parser definition
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file", type=str)
    parser.add_argument("output_file", type=str)
    parser.add_argument("--method", type=str, required=False, default="basic_weight")
    parser.add_argument("--show_grid", required=False, action="store_true")
    parser.add_argument("--make_excel", required=False, action="store_true")
    args = parser.parse_args()

    input_file = args.input_file
    output_file = args.output_file
    show_grid = args.show_grid
    make_excel = args.make_excel
    method = args.method

    # Initiating game
    print(f"Reading file {input_file}")
    game = parse_input_file(input_file)
    print(
        f"Game created: {game.board.layers}x{game.board.height}x{game.board.width} board"
    )
    if make_excel:
        # Export an excel representing the grid
        from src.visualisateur import excel_creation

        print(excel_creation(game, "_" + input_file[9]))
        return

    # Execute the different strategies
    match method:
        case "random":
            result = random(game)
        case "basic_weight":
            result = basic_weight(game, show_grid)
        case "neighbourg":
            result = neighbourg(game)
        case "glouton":
            result = glouton(game)
        case "neghbourg2":
            result = neghbourg2(game, show_grid)
        case "bw3":
            result = bw3(game)
        case _:
            result = random(game)

    make_output_file(output_file, result)


if __name__ == "__main__":
    tracemalloc.start()
    start_time = time()
    start()
    print(
        f"Memory peak: {tracemalloc.get_traced_memory()[1]}\nTime: {time() - start_time}s"
    )
    tracemalloc.stop()
