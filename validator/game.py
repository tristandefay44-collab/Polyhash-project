from time import time

from src.datas import Baloon, Board, Game


def play(game: Game, actions: list[list[int]], show_grid=False, step_by_step=False):
    start = time()

    points = 0

    for turn in range(game.turn_count):
        if show_grid:
            print(f"====== Turn {turn} ======")
        for i, baloon in enumerate(game.list_baloon):
            baloon.layer += actions[turn][i]

            if show_grid:
                _display_turn_for_ballon(game.board, i, baloon)

        game.push_baloons()

        for target in game.board.targets:
            if any(
                ballon != None
                and game.a_in_range_b(
                    ballon.pos[0], ballon.pos[1], target[0], target[1]
                )
                for ballon in game.list_baloon
            ):
                points += 1
                if show_grid:
                    print(f"{target} is being provided internet access")

    return points, time() - start


def _display_turn_for_ballon(board: Board, ballon_id: int, ballon: Baloon | None):
    # printing targets and start
    if not ballon.alive:
        return
    print(f"====== Ballon {ballon_id} ======")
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
            if (i_row, i_col) == ballon.pos:
                text += "B"
            else:
                text += " "
            text += "]"
        print(text)

    print(f"Ballon {ballon_id}, pos {ballon.pos}, y = {ballon.layer}")
