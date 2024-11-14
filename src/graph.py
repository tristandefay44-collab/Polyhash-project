from src.datas import Board


class Graph:
    vertices: list[tuple[int, int, int]] = []  # alors, ça veut dire sommets
    edges: list[tuple[tuple[int, int, int], tuple[int, int, int]]] = []

    def __init__(self, board: Board):
        for x in range(board.height):
            for z in range(board.width):
                for y in range(board.n_layers):
                    self.vertices.append((x, y, z))
                    wind = board.wind_for_coords(x, y, z)
                    dest = (x + wind[0], y, (z + wind[1]) % board.width)
                    if board.coordinates_on_board(dest[0], dest[2]):
                        for i in [-1, 0, 1]:
                            if y + i >= 0 and y + i < board.n_layers:
                                self.edges.append(((x, y + i, z), dest))
