from random import randint

from src.datas.game import Game


def strategie(game: Game) -> list[list[int]]:
    result = []
    for _ in range(game.baloons):
        result.append([randint(-1, 1) for _ in range(game.turn_count)])
    print(result)
    return result
