from src.datas.baloon import Baloon


def test_baloon():
    baloon = Baloon((0, 0), (2, 2, 2))
    assert baloon.pos == (0, -1, 0)
    assert baloon.pos2d == (0, 0)
    assert baloon.alive


def test_control():
    baloon = Baloon((0, 0), (2, 2, 2))

    baloon.control(1)
    assert baloon.pos == (0, 0, 0) and baloon.alive

    baloon.control(1)
    assert baloon.pos == (0, 1, 0) and baloon.alive

    baloon.control(-1)
    assert baloon.pos == (0, 0, 0) and baloon.alive

    baloon.control(1)
    baloon.control(1)
    assert not baloon.alive


def test_push():
    baloon = Baloon((0, 0), (2, 2, 2))
    baloon.control(1)

    baloon.push((1, 1))
    assert baloon.pos == (1, 0, 1) and baloon.alive

    baloon.push((1, 0))
    assert not baloon.alive
