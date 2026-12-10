from .create_matrice import Maze


def place_42_pattern(
    maze: Maze,
    entry: tuple[int, int],
    exit_: tuple[int, int],
    PATTERN_42: tuple[str, ...],
) -> set[tuple[int, int]]:
    """
    computes the cells of the "42" pattern inside the maze,
    keeping closed its set of cells
    """
    ph, pw = len(PATTERN_42), len(PATTERN_42[0])
    if maze.width < pw + 2 or maze.height < ph + 2:
        print("Error: maze too small for the 42 pattern, skipping it")
        return set()
    x0, y0 = maze.width - pw - 1, 1
    cells = {
        (x0 + dx, y0 + dy)
        for dy, row in enumerate(PATTERN_42)
        for dx, c in enumerate(row)
        if c == "X"
    }
    if entry in cells or exit_ in cells:
        print("Error: ENTRY/EXIT inside the 42 pattern, skipping it")
        return set()
    for x, y in cells:
        maze.get_cell(x, y).visited = True
    return cells
