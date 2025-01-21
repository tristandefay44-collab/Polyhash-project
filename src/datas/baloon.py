from src.datas.types import Action, Coordinates, FullCoordinates, Wind


class Baloon:
    pos: FullCoordinates
    target: Coordinates
    current_path: list[int]

    alive: bool

    path: list[int]

    """
    Layer, Height, Width
    """
    grid_size: tuple[int, int, int]

    def __init__(self, start: Coordinates, grid_size: tuple[int, int, int]) -> None:
        self.pos = (start[0], -1, start[1])

        # Target & Path management
        self.target = None
        self.current_path = None

        self.alive = True

        self.path = []

        self.grid_size = grid_size

    @property
    def pos2d(self) -> Coordinates:
        return (self.pos[0], self.pos[2])

    def push(self, wind: Wind):
        """
        Move the baloon with wind informations
        """
        if self.pos[0] + wind[0] >= self.grid_size[1] or self.pos[0] + wind[0] < 0:
            self.alive = False
            return
        self.pos = (
            self.pos[0] + wind[0],
            self.pos[1],
            (self.pos[2] + wind[1]) % self.grid_size[2],
        )

    def control(self, action: Action):
        """
        Change layers
        """
        if self.pos[1] + action >= self.grid_size[0] or self.pos[1] + action < 0:
            self.alive = False
            self.path.append(action)
            return
        self.pos = (self.pos[0], self.pos[1] + action, self.pos[2])
        self.path.append(action)

    def tick(self):
        """
        Execute the registred path
        """
        if self.current_path is not None and len(self.current_path) != 0 and self.alive:
            self.control(self.current_path.pop(0))
        else:
            self.path.append(0)
