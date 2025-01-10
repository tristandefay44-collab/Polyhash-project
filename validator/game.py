from time import time

from src.datas.game import Game
from src.datas.board import WindBoard
from src.datas.baloon import Baloon


def play(game: Game, actions: list[list[int]], show_grid=False, step_by_step=False):
    start = time()

    points = 0

    for turn in range(game.turn_count):
        if show_grid:
            print(f"====== Turn {turn} ======")
        for i, baloon in enumerate(game.baloons):
            if actions[turn][i] != 0:
                baloon.control(actions[turn][i])

            if show_grid:
                pass
                # _display_turn_for_baloon(game.board, i, baloon)

        game.push_baloons()

        for target in game.board.targets:
            if any(
                baloon.alive
                and game.in_range(baloon.pos2d, target)
                and baloon.pos[1] != -1
                for baloon in game.baloons
            ):
                points += 1
                if show_grid:
                    print(f"{target} is being provided internet access")

        if show_grid:
            from src.visualisateur import visu_creation

            visu_creation(game)

    return points, time() - start


def _display_turn_for_baloon(board: WindBoard, baloon_id: int, baloon: Baloon | None):
    # printing targets and start
    if not baloon.alive:
        return
    print(f"====== baloon {baloon_id} ======")
    for i_row in range(board.height):
        text = ""
        for i_col in range(board.width):
            text += "["
            if board.start == (i_row, i_col):
                text += "S"
            else:
                text += " "
            if (i_row, i_col) in board.targets:
                text += "T"
            else:
                text += " "
            if (i_row, i_col) == baloon.pos2d:
                text += "B"
            else:
                text += " "
            text += "]"
        print(text)

    print(f"baloon {baloon_id}, pos {baloon.pos}")
