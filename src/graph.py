from datas import Board


class Graph:
    vertices: list[tuple[int, int]]  # alors, ça veut dire sommets
    edges: list[tuple[tuple[int, int], tuple[int, int]]]

    def __init__(self, board: Board):
        for x in range(board.height):
            for z in range(board.width):
                pass
