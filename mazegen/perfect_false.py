import random
from .create_matrice import Maze, N, E, S, W


def open_extra_walls(
    maze: Maze,
    seed: int | None,
    blocked: set[tuple[int, int]],
) -> None:
    """
    creates a non-perfect maze by eliminating dead-ends,
    it works on the perfect maze created by the DFS
    """
    rand = random.Random(seed)
    for y in range(maze.height):
        for x in range(maze.width):
            if (x, y) in blocked:
                continue
            walls = maze.get_cell(x, y).walls
            if sum(walls) != 3:  # non e' un vicolo cieco
                continue
            options = []
            for d in (N, E, S, W):
                n = maze.neighbor(x, y, d)
                if walls[d] and n is not None and n not in blocked:
                    options.append(d)
            if options:
                maze.destroy_wall(x, y, rand.choice(options))
