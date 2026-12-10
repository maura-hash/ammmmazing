from .bfs_solve import solve_bfs
from .create_matrice import Maze
from .dfs_gen import dfs_gen
from .pattern_42 import place_42_pattern
from .perfect_false import open_extra_walls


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

PATTERN_42_MAXI = (
    "XX......XXXXXXXX",
    "XX......XXXXXXXX",
    "XX............XX",
    "XX............XX",
    "XX....XXXXXXXXXX",
    "XX....XXXXXXXXXX",
    "XX....XXXX......",
    "XX....XXXX......",
    "XXXXXXXXXXXXXXXX",
    "XXXXXXXXXXXXXXXX",
    "......XXXX......",
    "......XXXX......",
    "......XXXX......",
    "......XXXX......",
    "......XXXX......",
    "......XXXX......",
    )


class MazeGenerator:
    """Generate a maze and its shortest solution."""

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit_: tuple[int, int],
        perfect: bool = True,
        seed: int | None = None,
    ) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("width and height must be positive")
        for name, (x, y) in (("entry", entry), ("exit", exit_)):
            if not (0 <= x < width and 0 <= y < height):
                raise ValueError(f"{name} is outside the maze")
        if entry == exit_:
            raise ValueError("entry and exit must be different")

        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit_
        self.perfect = perfect
        self.seed = seed
        self.maze = Maze(width, height)
        self.blocked: set[tuple[int, int]] = set()
        self.path: str = ""

    def generate(self) -> Maze:
        """Build the maze, compute the shortest path and return the maze."""
        maze = Maze(self.width, self.height)
        if self.width >= 33 and self.height >= 33:
            self.blocked = place_42_pattern(
                maze, self.entry, self.exit, PATTERN_42_MAXI
            )
        else:
            self.blocked = place_42_pattern(
                maze, self.entry, self.exit, PATTERN_42
            )
        dfs_gen(maze, self.entry, self.seed)
        if not self.perfect:
            open_extra_walls(maze, self.seed, self.blocked)
        self.maze = maze
        self.path = solve_bfs(maze, self.entry, self.exit)
        return maze
