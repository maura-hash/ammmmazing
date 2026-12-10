import random
from .create_matrice import Maze, N, E, S, W


def dfs_gen(maze: Maze, start: tuple[int, int], seed: int | None) -> None:
    """carves a perfect maze with a backtracking DFS using a seed"""
    rand_num = random.Random(seed)
    sx, sy = start
    maze.get_cell(sx, sy).visited = True
    stack = [start]
    while stack:
        x, y = stack[-1]
        options: list[tuple[int, tuple[int, int]]] = []
        for direction in (N, E, S, W):
            n = maze.neighbor(x, y, direction)
            if n is not None and not maze.get_cell(*n).visited:
                options.append((direction, n))
        if options:
            direction, (nx, ny) = rand_num.choice(options)
            maze.destroy_wall(x, y, direction)
            maze.get_cell(nx, ny).visited = True
            stack.append((nx, ny))
        else:
            stack.pop()
