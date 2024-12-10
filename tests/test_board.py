from src.datas.board import WeightBoard, WindBoard

start = (0, 0)
grid_wind = [
    [[(0, 1), (0, 1)], [(0, 1), (0, 1)]],
    [[(-1, 0), (-1, 0)], [(-1, 0), (-1, 0)]],
]

grid_weight = [[0, 1], [1, 1]]

targets = [(1, 1)]


def test_wind_board():
    board = WindBoard(grid_wind, start, targets)

    assert board[(0, 0, 0)] == (0, 1)
    assert board.start == (0, 0)
    assert board.layers == 2
    assert board.height == 2
    assert board.width == 2


def test_weight_board():
    board = WeightBoard(grid_weight)

    assert board[(0, 0)] == 0
    assert board[(0, 1)] == 1
    assert board.height == 2
    assert board.width == 2


def test_in_bound():
    board = WindBoard(grid_wind, start, targets)
    board2 = WeightBoard(grid_weight)

    assert board.is_in_bound((0, 1, 0))
    assert board2.is_in_bound((0, 0))
    assert not board.is_in_bound((-1, -2, 1))
    assert not board2.is_in_bound((-1, 1))
