"""Maze generation, solving and pattern placement in a single module.

The only public entry point you normally need is :class:`MazeGenerator`.
No other module of the host project is required.
"""

import random
from collections import deque

# Wall indexes. cell.walls[N] == 1 means "wall closed on the north side".
# The values are also the bit positions used by the hexadecimal output.
N, E, S, W = 0, 1, 2, 3

Point = tuple[int, int]

DELTA = {N: (0, -1), E: (1, 0), S: (0, 1), W: (-1, 0)}
OPPOSITE = {N: S, S: N, E: W, W: E}
LETTERS = {N: "N", E: "E", S: "S", W: "W"}

# "42" drawn with fully closed cells (X). Size: 7 columns x 5 rows.
PATTERN_42 = (
	"X...XXXX",
        "X......X",
        "X..XXXXX",
        "X..XX...",
        "XXXXXXXX",
        "...X....",
        "...X....",
        "...X....",
)


class MazeCell:
    """A single cell: four walls (1 = closed, 0 = open)."""

    def __init__(self) -> None:
        self.walls = [1, 1, 1, 1]
        self.visited = False


class Maze:
    """A grid of cells. Coordinates are (x, y), y grows downwards."""

    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.grid = [
            [MazeCell() for _ in range(width)] for _ in range(height)
        ]

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def get_cell(self, x: int, y: int) -> MazeCell:
        return self.grid[y][x]

    def neighbor(self, x: int, y: int, direction: int) -> Point | None:
        """Neighbour cell in that direction, None on the maze border."""
        dx, dy = DELTA[direction]
        nx, ny = x + dx, y + dy
        return (nx, ny) if self.in_bounds(nx, ny) else None

    def destroy_wall(self, x: int, y: int, direction: int) -> None:
        """Open the wall between a cell and its neighbour (both sides)."""
        n = self.neighbor(x, y, direction)
        if n is None:
            return
        self.get_cell(x, y).walls[direction] = 0
        self.get_cell(*n).walls[OPPOSITE[direction]] = 0


class MazeGenerator:
    """Generate a maze, optionally with a "42" pattern, and solve it.

    Args:
        width: number of columns (> 0).
        height: number of rows (> 0).
        entry: (x, y) of the entry cell.
        exit_: (x, y) of the exit cell. Default: bottom-right corner.
        seed: integer seed. Same seed and parameters give the same maze.
            None means a different random maze every time.
        perfect: True for a single path between any two cells, False to
            also open some extra walls (creating loops).
        pattern_42: draw the "42" pattern with closed cells when the
            maze is large enough.

    After :meth:`generate` these attributes are available:
        maze: the :class:`Maze` structure.
        solution: shortest path from entry to exit as a string of
            "N", "E", "S", "W" letters ("" if there is none).
        pattern_cells: set of (x, y) cells that form the "42".
        pattern_error: why the pattern was skipped, or None.
    """

    def __init__(
        self,
        width: int,
        height: int,
        entry: Point = (0, 0),
        exit_: Point | None = None,
        seed: int | None = None,
        perfect: bool = True,
        pattern_42: bool = True,
    ) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("width and height must be greater than 0")
        if exit_ is None:
            exit_ = (width - 1, height - 1)
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit_
        self.seed = seed
        self.perfect = perfect
        self.pattern_42 = pattern_42
        self._check_point("entry", entry)
        self._check_point("exit", exit_)
        if entry == exit_:
            raise ValueError("entry and exit must be different")

        self.maze = Maze(width, height)
        self.solution = ""
        self.pattern_cells: set[Point] = set()
        self.pattern_error: str | None = None

    # ---------- public API ----------
    def generate(self) -> Maze:
        """Build a new maze (and its solution) and return it."""
        rand = random.Random(self.seed)
        self.maze = Maze(self.width, self.height)
        self.pattern_cells = set()
        self.pattern_error = None
        if self.pattern_42:
            self._place_pattern()
        self._carve(rand)
        if not self.perfect:
            self._open_extra_walls(rand)
        self.solution = self._solve()
        return self.maze

    def solution_cells(self) -> list[Point]:
        """The solution as a list of (x, y) cells, entry to exit."""
        if not self.solution:
            return []
        step = {LETTERS[d]: DELTA[d] for d in DELTA}
        x, y = self.entry
        cells = [(x, y)]
        for letter in self.solution:
            dx, dy = step[letter]
            x, y = x + dx, y + dy
            cells.append((x, y))
        return cells

    def hex_rows(self) -> list[str]:
        """One hex digit per cell: bit 0=N, 1=E, 2=S, 3=W (1 = closed)."""
        rows = []
        for y in range(self.height):
            row = ""
            for x in range(self.width):
                walls = self.maze.get_cell(x, y).walls
                value = sum(walls[d] << d for d in (N, E, S, W))
                row += format(value, "X")
            rows.append(row)
        return rows

    # ---------- internals ----------
    def _check_point(self, name: str, point: Point) -> None:
        x, y = point
        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError(
                f"{name} {point} is outside the maze "
                f"({self.width}x{self.height})"
            )

    def _place_pattern(self) -> None:
        """Mark the "42" cells as visited so carving never opens them."""
        ph, pw = len(PATTERN_42), len(PATTERN_42[0])
        if self.width < pw + 2 or self.height < ph + 2:
            self.pattern_error = "maze too small for the 42 pattern"
            return
        # top-right corner, one cell away from the border
        x0, y0 = self.width - pw - 1, 1
        cells = {
            (x0 + dx, y0 + dy)
            for dy, row in enumerate(PATTERN_42)
            for dx, c in enumerate(row)
            if c == "X"
        }
        if self.entry in cells or self.exit in cells:
            self.pattern_error = "entry or exit inside the 42 pattern"
            return
        for x, y in cells:
            self.maze.get_cell(x, y).visited = True
        self.pattern_cells = cells

    def _carve(self, rand: random.Random) -> None:
        """Depth-first search (iterative) opening walls as it goes."""
        maze = self.maze
        sx, sy = self.entry
        maze.get_cell(sx, sy).visited = True
        stack = [self.entry]
        while stack:
            x, y = stack[-1]
            options: list[tuple[int, Point]] = []
            for d in (N, E, S, W):
                n = maze.neighbor(x, y, d)
                if n is not None and not maze.get_cell(*n).visited:
                    options.append((d, n))
            if options:
                d, (nx, ny) = rand.choice(options)
                maze.destroy_wall(x, y, d)
                maze.get_cell(nx, ny).visited = True
                stack.append((nx, ny))
            else:
                stack.pop()

    def _open_extra_walls(self, rand: random.Random) -> None:
        """Turn some dead ends into loops (used when perfect=False)."""
        maze = self.maze
        for y in range(self.height):
            for x in range(self.width):
                if (x, y) in self.pattern_cells:
                    continue
                walls = maze.get_cell(x, y).walls
                if sum(walls) != 3:
                    continue  # not a dead end, or not chosen
                options = []
                for d in (N, E, S, W):
                    n = maze.neighbor(x, y, d)
                    if walls[d] and n is not None:
                        if n not in self.pattern_cells:
                            options.append((d, n))
                if not options:
                    continue
                # prefer opening towards another dead end
                dead = [
                    o for o in options
                    if sum(maze.get_cell(*o[1]).walls) == 3
                ]
                d, _ = rand.choice(dead or options)
                maze.destroy_wall(x, y, d)

    def _solve(self) -> str:
        """Breadth-first search: shortest path as N/E/S/W letters."""
        maze = self.maze
        parent: dict[Point, tuple[Point, int] | None] = {self.entry: None}
        queue = deque([self.entry])
        while queue:
            x, y = queue.popleft()
            if (x, y) == self.exit:
                break
            for d in (N, E, S, W):
                if maze.get_cell(x, y).walls[d]:
                    continue
                n = maze.neighbor(x, y, d)
                if n is None or n in parent:
                    continue
                parent[n] = ((x, y), d)
                queue.append(n)
        if self.exit not in parent:
            return ""
        steps: list[str] = []
        cell = self.exit
        while True:
            step = parent[cell]
            if step is None:
                break
            cell, d = step
            steps.append(LETTERS[d])
        return "".join(reversed(steps))
