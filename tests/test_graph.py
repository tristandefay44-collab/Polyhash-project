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

    assert sorted(graph.vertices) == sorted(
        [
            (0, 0, 0),
            (0, 1, 0),
            (0, 0, 1),
            (0, 1, 1),
            (1, 0, 0),
            (1, 1, 0),
            (1, 0, 1),
            (1, 1, 1),
        ]
    )
    assert sorted(graph.edges) == sorted(
        [
            ((0, 0, 0), (0, 0, 1)),
            ((0, 1, 0), (0, 0, 1)),
            ((0, 0, 1), (0, 0, 0)),
            ((0, 1, 1), (0, 0, 0)),
            ((1, 0, 0), (1, 0, 1)),
            ((1, 1, 0), (1, 0, 1)),
            ((1, 0, 0), (0, 1, 0)),
            ((1, 1, 0), (0, 1, 0)),
            ((1, 0, 1), (1, 0, 0)),
            ((1, 1, 1), (1, 0, 0)),
            ((1, 0, 1), (0, 1, 1)),
            ((1, 1, 1), (0, 1, 1)),
        ]
    )

def test_is_connexe():
    board = Board(
        [
            [[(0, 1), (0, 1)], [(0, 1), (0, 1)]],
            [[(-1, 0), (-1, 0)], [(-1, 0), (-1, 0)]],
        ],
        (0, 0),
        [(1, 1)],
    )
    graph = Graph(board)

    assert not graph.can_be_joined((0, 0, 0), (1, 1, 1))
    assert graph.can_be_joined((1, 1, 1), (0, 1, 1))
    assert not graph.better_can_be_join((0, 0, 0), (1, 1, 1))
    assert graph.better_can_be_join((1, 1, 1), (0, 1, 1))

def test_path():
    board = Board(
        [
            [[(0, 1), (0, 1)], [(0, 1), (0, 1)]],
            [[(-1, 0), (-1, 0)], [(-1, 0), (-1, 0)]],
        ],
        (0, 0),
        [(1, 1)],
    )
    graph = Graph(board)
    print (graph.path((1, 1, 1), (0, 1, 1)))