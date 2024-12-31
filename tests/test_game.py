from src.datas.game import Game

start = (0, 0)
grid_wind = [
    [[(0, 1), (0, 1)], [(0, 1), (0, 1)]],
    [[(-1, 0), (-1, 0)], [(-1, 0), (-1, 0)]],
]

targets = [(1, 1)]

turn_count = 4
baloons = 5
radius = 1


def test_game():
    game = Game(grid_wind, start, targets, turn_count, radius, baloons)

    assert len(game.baloons) == 5


def test_in_range():
    game = Game(grid_wind, start, targets, turn_count, radius, baloons)

    assert not game.in_range((0, 0), (1, 1))
    assert game.in_range((0, 1), (1, 1))


def test_weight():
    game = Game(grid_wind, start, targets, turn_count, radius, baloons)

    assert game.weight((1, 1)) == 1


def test_weight_board():
    game = Game(grid_wind, start, targets, turn_count, radius, baloons)

    assert game.weight_board()[(1, 0)] == 1


def test_weight_coords():
    game = Game(grid_wind, start, targets, turn_count, radius, baloons)
    pos_by_weight = game.weight_coords()

    assert sorted(pos_by_weight[1]) == sorted([(1, 0), (0, 1), (1, 1)])


def test_push_baloons():
    game = Game(grid_wind, start, targets, turn_count, radius, baloons)
    for baloon in game.baloons:
        baloon.control(1)

    game.push_baloons()

    assert all(baloon.pos == (0, 0, 1) for baloon in game.baloons)
