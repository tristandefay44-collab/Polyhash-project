from random import randint
from src.datas import Game


def strategie(game: Game) -> list[list[int]]:
    result = []
    for _ in range(game.n_ballons):
        result.append([randint(-1, 1) for _ in range(game.turn_count)])
    print(result)
    return result
