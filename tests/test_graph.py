from src.datas.board import WindBoard
from src.datas.graph import WindGraph

start = (0, 0)
grid_wind = [
    [[(0, 1), (0, 1)], [(0, 1), (0, 1)]],
    [[(-1, 0), (-1, 0)], [(-1, 0), (-1, 0)]],
]


targets = [(1, 1)]
board = WindBoard(grid_wind, start, targets)


def test_graph():
    graph = WindGraph(board)

    assert len(graph.vertices) == 9  # 8 positions + start
    assert graph[(0, -1, 0)] == {(0, 0, 1)}


def test_can_be_joined():
    graph = WindGraph(board)

    assert graph.can_be_joined((0, -1, 0), (0, 1))
    assert not graph.can_be_joined((0, -1, 0), (1, 1))


def test_djikstra():
    graph = WindGraph(board)

    assert graph.djikstra((0, -1, 0), (1, 1)) is None
    assert graph.djikstra((0, -1, 0), (0, 1)) == [(0, -1, 0), (0, 0, 1)]
