from dataclasses import dataclass
from src.datas import Game
from time import time


class PositionException(Exception):
    pass


@dataclass
class Ballon:
    x: int
    z: int
    y: int = -1


def play(game: Game, actions: list[list[int]], show_grid=False, step_by_step=False):
    start = time()
    ballons: dict[int, Ballon | None] = {}
    for i in range(game.n_ballons):
        ballons[i] = None

    points = 0

    for turn in range(game.turn_count):
        if show_grid:
            print(f"====== Turn {turn} ======")
        for ballon in range(game.n_ballons):
            if ballons[ballon] == None:
                if actions[turn][ballon] == 1:
                    ballons[ballon] = Ballon(*game.board.start)
            if ballons[ballon] != None:
                if ballons[ballon].y == -100:
                    continue
                else:
                    coords = ballons[ballon]
                    coords.y += actions[turn][ballon]
                    if coords.y < 0 or coords.y >= game.board.n_layers:
                        raise PositionException(f"{ballon} got out of the playground")
                    try:
                        wind = game.board.wind_for_coords(coords.x, coords.y, coords.z)
                        print(f"Wind: {wind}")
                        coords.x += wind[0]
                        coords.z = (coords.z + wind[1]) % game.board.width
                    except IndexError:
                        coords.y = -100
                        coords.x = -100
                        coords.z = -100
                    if not game.board.coordinates_on_board(coords.x, coords.z):
                        coords.y = -100
                        coords.x = -100
                        coords.z = -100

            if show_grid:
                _display_turn_for_ballon(game, ballon, ballons[ballon])

            for target in game.board.targets:
                if any(
                    ballon != None
                    and game.a_in_range_b(ballon.x, ballon.z, target[0], target[1])
                    for ballon in ballons.values()
                ):
                    points += 1
                    if show_grid:
                        print(f"{target} is being provided internet access")
        if show_grid:
            print(f"Score: {points}")
        if step_by_step:
            input()

    print(f"Score: {points}")

    return points, time() - start


def _display_turn_for_ballon(game: Game, ballon_id: int, ballon: Ballon | None):
    # printing targets and start
    if ballon == None:
        return
    print(f"====== Ballon {ballon_id} ======")
    for i_row, row in enumerate(game.board.layers[0]):
        text = ""
        for i_col in range(len(row)):
            text += "["
            if game.board.start == (i_row, i_col):
                text += "S"
            else:
                text += " "
            if (i_row, i_col) in game.board.targets:
                text += "T"
            else:
                text += " "
            if (i_row, i_col) == (ballon.x, ballon.z):
                text += "B"
            else:
                text += " "
            text += "]"
        print(text)
    if ballon.y == -100:
        print(f"Ballon {ballon_id} is out of the playground")
    else:
        print(f"Ballon {ballon_id}, x: {ballon.x}, y: {ballon.y}, z: {ballon.z}")
