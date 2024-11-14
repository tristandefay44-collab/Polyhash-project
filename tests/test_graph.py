from src.graph import Graph
from src.datas import Board


def test_graph():
    board = Board(
        [
            [[(0, 1), (0, 1)], [(0, 1), (0, 1)]],
            [[(-1, 0), (-1, 0)], [(-1, 0), (-1, 0)]],
        ],
        (0, 0),
        [(1, 1)],
    )
    graph = Graph(board)

    assert graph.vertices == [(0, 0), (0, 1), (1, 0), (1, 1)]
    assert graph.edges == [
        ((0, 0), (0, 1)),
        ((0, 1), (0, 0)),
        ((1, 0), (1, 1)),
        ((1, 0), (0, 0)),
        ((1, 1), (1, 0)),
        ((1, 1), (0, 1)),
    ]
