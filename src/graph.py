from src.datas import Board


class Graph:
    vertices: list[tuple[int, int]] = []  # alors, ça veut dire sommets
    edges: list[tuple[tuple[int, int], tuple[int, int]]] = []

    def __init__(self, board: Board):
        for x in range(board.height):
            for z in range(board.width):
                self.vertices.append((x, z))
                for y in range(board.n_layers):
                    wind = board.wind_for_coords(x, y, z)
                    dest = (x + wind[0], (z + wind[1]) % board.width)
                    if board.coordinates_on_board(dest[0], dest[1]):
                        self.edges.append(((x, z), dest))
