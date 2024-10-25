from src.datas import Game


class PositionException(Exception):
    pass


def play(game: Game, actions: list[list[int]], show_grid=False, step_by_step=False):
    ballons: dict[int, tuple[int, int, int]] = {}
    for i in range(game.n_ballons):
        ballons[i] = game.board.start

    for turn in range(game.turn_count):
        for ballon in range(game.n_ballons):
            ballons[ballon][2] += actions[turn][ballon]
            if ballons[ballon][2] < 0 or ballons[ballon][2] >= len(game.board.layers):
                raise PositionException(
                    f"Ballon {ballon} got out of the board at turn {turn}"
                )
