from collections import deque
from .create_matrice import Maze, N, E, S, W

LETTERS = {N: "N", E: "E", S: "S", W: "W"}


def solve_bfs(
    maze: Maze, entry: tuple[int, int], exit: tuple[int, int]
) -> str:
    """finds the shortest path from entry to exit using a BFS"""
    queue = deque([entry])
    visited_parent: dict[
        tuple[int, int], tuple[tuple[int, int], int] | None
    ] = {entry: None}
    while queue:
        x, y = queue.popleft()
        if (x, y) == exit:
            break
        for direction in (N, E, S, W):
            if maze.get_cell(x, y).walls[direction]:
                continue
            n = maze.neighbor(x, y, direction)
            if n is None or n in visited_parent:
                continue
            visited_parent[n] = ((x, y), direction)
            queue.append(n)

    if exit not in visited_parent:
        return ""

    steps: list[str] = []
    cell = exit
    while True:
        step = visited_parent[cell]
        if step is None:
            break
        cell, direction = step
        steps.append(LETTERS[direction])
    return "".join(reversed(steps))
