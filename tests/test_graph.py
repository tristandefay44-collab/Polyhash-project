from src.datas.board import WeightBoard, WindBoard
from src.datas.graph import WindGraph

start = (0, 0)
grid_wind = [
    [[(0, 1), (0, 1)], [(0, 1), (0, 1)]],
    [[(-1, 0), (-1, 0)], [(-1, 0), (-1, 0)]],
]
grid_weight = [[0, 1], [1, 1]]


targets = [(1, 1)]
board = WindBoard(grid_wind, start, targets)
wboard = WeightBoard(grid_weight)


def test_graph():
    graph = WindGraph(board, wboard)

    assert len(graph.vertices) == 9  # 8 positions + start
    assert graph[(0, -1, 0)] == {(0, 0, 1)}


def test_can_be_joined():
    graph = WindGraph(board, wboard)

    assert graph.can_be_joined((0, -1, 0), (0, 1))
    assert not graph.can_be_joined((0, -1, 0), (1, 1))


def test_djikstra():
    graph = WindGraph(board, wboard)

    assert graph.djikstra((0, -1, 0), (1, 1)) is None
    assert graph.djikstra((0, -1, 0), (0, 1)) == [(0, -1, 0), (0, 0, 1)]
