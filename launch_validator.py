"""
Validator entrypoint
"""

import argparse

from src.parser_ import parse_input_file
from validator.game import play
from validator.parser_ import parse_output_file


def start():
    # Parser definition
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file", type=str)
    parser.add_argument("output_file", type=str)
    parser.add_argument("--show-grid", required=False, action="store_true")
    parser.add_argument("--step-by-step", required=False, action="store_true")
    parser.add_argument("--export", required=False, action="store_true")
    args = parser.parse_args()

    input_file = args.input_file
    output_file = args.output_file
    show_grid = args.show_grid
    step_by_step = args.step_by_step
    export = args.export

    # Initiating game
    print(f"Reading file {input_file}")
    game = parse_input_file(input_file)

    print(
        f"Game created: {game.board.layers}x{game.board.height}x{game.board.width} board"
    )

    # Getting the actions to do
    actions = parse_output_file(output_file)

    # Execute the validator
    score, time = play(game, actions, show_grid, step_by_step)

    if export:
        print(f"Time passed: {time}\nScore: {score}")


if __name__ == "__main__":
    start()
