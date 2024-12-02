from pytest import mark
from src.graph import Graph
from src.datas import Board

BOARD = Board(
    [
        [[(0, 1), (0, 1)], [(0, 1), (0, 1)]],
        [[(-1, 0), (-1, 0)], [(-1, 0), (-1, 0)]],
    ],
    (0, 0),
    [(1, 1)],
)

GRAPH = Graph(BOARD)


@mark.parametrize(
    ("graph", "expected"),
    [
        (
            GRAPH,
            [
                (0, 0, 0),
                (0, 1, 0),
                (0, 0, 1),
                (0, 1, 1),
                (1, 0, 0),
                (1, 1, 0),
                (1, 0, 1),
                (1, 1, 1),
            ],
        ),
    ],
)
def test_graph_vertices(graph: Graph, expected):
    assert sorted(graph.vertices) == sorted(expected)


@mark.parametrize(
    ("graph", "expected"),
    [
        (
            GRAPH,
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
            ],
        ),
    ],
)
def test_graph_edges(graph: Graph, expected):
    assert sorted(graph.edges) == sorted(expected)


@mark.parametrize(
    ("graph", "expected"),
    [
        (
            GRAPH,
            {
                (0, 0, 0): {(0, 0, 1)},
                (0, 1, 0): {(0, 0, 1)},
                (0, 0, 1): {(0, 0, 0)},
                (0, 1, 1): {(0, 0, 0)},
                (1, 0, 0): {(1, 0, 1), (0, 1, 0)},
                (1, 1, 0): {(1, 0, 1), (0, 1, 0)},
                (1, 0, 1): {(1, 0, 0), (0, 1, 1)},
                (1, 1, 1): {(1, 0, 0), (0, 1, 1)},
            },
        ),
    ],
)
def test_neighbours(graph, expected):
    assert graph.dict_edges == expected


@mark.parametrize(
    ("graph", "pointa", "pointb", "expected"),
    [
        (GRAPH, (0, 0, 0), (1, 1, 1), False),
        (GRAPH, (1, 1, 1), (0, 1, 1), True),
        (GRAPH, (1, 1, 1), (1, 0, 0), True),
    ],
)
def test_is_connexe(graph, pointa, pointb, expected):
    assert graph.can_be_joined(pointa, pointb) == expected


@mark.parametrize(
    ("graph", "pointa", "pointb", "expected"),
    [
        (GRAPH, (0, 0, 0), (0, 1, 1), None),
        (GRAPH, (1, 1, 1), (1, 0, 0), ([(1, 1, 1), (1, 0, 0)],[1])),
        (GRAPH, (1, 1, 1), (1, 0, 1), ([(1, 1, 1), (1, 0, 0), (1, 0, 1)], [1, 0])),
    ],
)
def test_path(graph, pointa, pointb, expected):
    assert graph.path(pointa, pointb) == expected
