import sys

from parser import (
    Config,
    ConfigError,
    read_file,
    parse_lines,
    check_required_keys,
    build_config,
)
from create_matrice import Maze, MazeCell, N, E, S, W
from dfs_gen import dfs_gen
from bfs_solve import solve_bfs
from perfect_false import open_extra_walls
from pattern_42 import place_42_pattern


def load_config(path: str) -> Config:
    """reads the config.txt checks for errors and builds config"""
    lines = read_file(path)
    raw = parse_lines(lines)
    check_required_keys(raw)
    return build_config(raw)


def cell_to_hex(cell: MazeCell) -> str:
    """bit 0 = N, 1 = E, 2 = S, 3 = W; 1 = muro chiuso"""
    """converts the four walls of a cell into a single hex digit (one bit per wall)"""
    value = sum(cell.walls[d] << d for d in (N, E, S, W))
    return format(value, "X")


def write_output(
    maze: Maze,
    entry: tuple[int, int],
    exit_: tuple[int, int],
    path: str,
    output_file: str,
) -> None:
    """
        writes the output file:
        the maze as one hex digit per cell,
        then entry, exit and path
    """
    try:
        with open(output_file, "w") as f:
            for y in range(maze.height):
                row = "".join(
                    cell_to_hex(maze.get_cell(x, y))
                    for x in range(maze.width)
                )
                f.write(row + "\n")
            f.write("\n")
            f.write(f"{entry[0]},{entry[1]}\n")
            f.write(f"{exit_[0]},{exit_[1]}\n")
            f.write(path + "\n")
    except OSError as e:
        raise ConfigError(f"Error: cannot write '{output_file}': {e}")


def main() -> int:
    """the heart of the code"""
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

    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py <config.txt>")
        return 1

    try:
        config = load_config(sys.argv[1])

        maze = Maze(config.width, config.height)
        if config.width >= 33 and config.height >= 33:
            blocked = place_42_pattern(
                maze, config.entry, config.exit, PATTERN_42_MAXI
            )
        else:
            blocked = place_42_pattern(
                maze, config.entry, config.exit, PATTERN_42
            )
        dfs_gen(maze, config.entry, config.seed)
        if config.perfect is False:
            open_extra_walls(maze, config.seed, blocked)
        # pattern "42" (celle chiuse da marcare visited prima del dfs)
        path = solve_bfs(maze, config.entry, config.exit)
        write_output(
            maze, config.entry, config.exit, path, config.output_file
        )
    except ConfigError as e:
        print(e)
        return 1

    try:
        from display import show

        show(maze, config.entry, config.exit, path)
    except RuntimeError as e:
        print(f"Error: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
