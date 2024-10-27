import argparse

from src.parser_ import parse_input_file
from validator.game import play
from validator.parser_ import parse_output_file


def start():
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

    print(f"Reading file {input_file}")
    game = parse_input_file(input_file)
    print(
        f"Game created: {len(game.board.layers)}x{len(game.board.layers[0])}x{len(game.board.layers[0][0])} board"
    )
    if show_grid:
        game.board.print_board()
    actions = parse_output_file(output_file)

    score, time = play(game, actions, show_grid, step_by_step)

    if export:
        with open("outputs/stats/run", "w") as f:
            f.write(f"Time passed: {time}\nScore: {score}")


if __name__ == "__main__":
    start()
