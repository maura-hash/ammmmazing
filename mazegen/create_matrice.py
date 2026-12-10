N, E, S, W = 0, 1, 2, 3
DELTA = {N: (0, -1), E: (1, 0), S: (0, 1), W: (-1, 0)}  # dx, dy
OPPOSITE = {N: S, S: N, E: W, W: E}


class MazeCell:
    def __init__(self) -> None:
        self.walls = [
            1,
            1,
            1,
            1,
        ]
        self.visited = False


class Maze:
    def __init__(self, width: int, height: int) -> None:
        """creates the grid using width and height values"""
        self.width = width
        self.height = height
        self.grid = [
            [MazeCell() for _ in range(width)] for _ in range(height)
        ]

    def in_bounds(self, x: int, y: int) -> bool:
        """
        if the bool returned is True
        it means the coordinates are inside the grid
        """
        return 0 <= x < self.width and 0 <= y < self.height

    def get_cell(self, x: int, y: int) -> MazeCell:
        """returns the cell at y, x, as a wrapper for x, y"""
        return self.grid[y][x]

    def neighbor(
        self, x: int, y: int, direction: int
    ) -> tuple[int, int] | None:
        """
        returns the coordinates
        of the adjacent cell in the given direction
        """
        dx, dy = DELTA[direction]
        nx, ny = x + dx, y + dy
        return (nx, ny) if self.in_bounds(nx, ny) else None

    def destroy_wall(self, x: int, y: int, direction: int) -> None:
        """
        opens the wall between a cell and its neighbor,
        as long as it's not on the border
        """
        n = self.neighbor(x, y, direction)
        if n is None:
            return

        self.get_cell(x, y).walls[direction] = 0
        self.get_cell(*n).walls[OPPOSITE[direction]] = 0
