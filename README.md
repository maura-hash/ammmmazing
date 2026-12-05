# Call graph

Each node is a function. Its children are the functions it calls.
The file in brackets is where the function is defined.

```text
main()
|  # checks the number of arguments, shows Usage if wrong, exits on ConfigError and then:
|
|- load_config(path: str) -> Config
|  |  # reads the config.txt, checks for errors and builds config
|  |
|  |- read_file(path: str) -> list[str]  (parser.py)
|  |  # tries to read the config file, raises ConfigError on OSError
|  |
|  |- parse_lines(lines: list[str]) -> dict[str, str]  (parser.py)
|  |  # checks that the lines are clean and returns a raw dictionary
|  |  |
|  |  |- is_ignorable(line: str) -> bool  (parser.py)
|  |  |  # True for an empty line or a comment
|  |  |
|  |  |- split_key_value(line: str) -> tuple[str, str]  (parser.py)
|  |  |  # checks that '=' is present and ignores the spaces around it
|  |  |
|  |  |- check_known_key(key: str) -> None  (parser.py)
|  |  |  # raises ConfigError on an unknown key
|  |  |
|  |  |- check_duplicate(key: str, raw: dict[str, str]) -> None  (parser.py)
|  |  |  # raises ConfigError if the key is already present
|  |  
|  |- check_required_keys(raw: dict[str, str]) -> None  (parser.py)
|  |  # raises ConfigError listing the missing mandatory keys
|  |
|  |- build_config(raw: dict[str, str]) -> Config  (parser.py)
|  |  # checks that values have the right type and range, builds the Config
|  |  |
|  |  |- parse_size(key: str, value: str) -> int  (parser.py)
|  |  |  # converts width and height to int, raises ConfigError if invalid or too low
|  |  |
|  |  |- parse_point(key: str, value: str) -> tuple[int, int]  (parser.py)
|  |  |  # converts entry and exit to a tuple, raises ConfigError if invalid
|  |  |
|  |  |- parse_bool(key: str, value: str) -> bool  (parser.py)
|  |  |  # accepts only True or False, raises ConfigError otherwise
|  |  |
|  |  |- parse_output(key: str, value: str) -> str  (parser.py)
|  |  |  # checks the output file name, , raises ConfigError if it's a directory
|  |  |
|  |  |- parse_seed(raw: dict[str, str]) -> int | None  (parser.py)
|  |  |  # converts the seed to int if present, raises ConfigError if invalid
|  |  |
|  |  |- check_point_in_bounds(key: str, point: tuple[int, int], width: int, height: int) -> None  (parser.py)
|  |  |  # checks that entry and exit are inside the grid, raises ConfigError otherwise
|  |  |
|  |  |- check_entry_exit_different(entry: tuple[int, int], exit: tuple[int, int]) -> None  (parser.py)
|  |  |  # checks that entry and exit are not the same cell, raises ConfigError otherwise
|  |  
|- place_42_pattern(maze: Maze, entry: tuple[int, int], exit_: tuple[int, int], PATTERN_42) -> set[tuple[int, int]]  (pattern_42.py)
|  |  # computes the cells of the "42" pattern inside the maze, keeping closed its set of cells
|  |  |
|  |  |- get_cell(self, x: int, y: int) -> MazeCell  (create_matrice.py)
|  |  |  # returns the cell at y, x, as a wrapper for x, y
|  |
|- dfs_gen(maze: Maze, start: tuple[int, int], seed: int | None) -> None  (dfs_gen.py)
|  |  # carves a perfect maze with a backtracking DFS using a seed
|  |  |
|  |  |- get_cell(self, x: int, y: int) -> MazeCell  (create_matrice.py)
|  |  |
|  |  |- neighbor(self, x: int, y: int, direction: int) -> tuple[int, int] | None  (create_matrice.py)
|  |  |  # returns the coordinates of the adjacent cell in the given direction
|  |  |
|  |  |- in_bounds(self, x: int, y: int) -> bool  (create_matrice.py)
|  |  |  # if the bool returned is True it means the coordinates are inside the grid
|  |  |
|  |  |- destroy_wall(self, x: int, y: int, direction: int) -> None  (create_matrice.py)
|  |  |  # opens the wall between a cell and its neighbor, as long as it's not on the border
|  |  |
|  |  |- get_cell(self, x: int, y: int) -> MazeCell  (create_matrice.py)
|  |  |- neighbor(self, x: int, y: int, direction: int) -> tuple[int, int] | None  (create_matrice.py)
|  |
|- open_extra_walls(maze: Maze, seed: int | None, blocked: set[tuple[int, int]], p: float = 0.5) -> None  (perfect_false.py)
|  |  # creates a non-perfect maze by eliminating dead-ends, it works on the perfect maze created by the DFS
|  |  |
|  |  |- get_cell(self, x: int, y: int) -> MazeCell  (create_matrice.py)
|  |  |- neighbor(self, x: int, y: int, direction: int) -> tuple[int, int] | None  (create_matrice.py)
|  |  |- destroy_wall(self, x: int, y: int, direction: int) -> None  (create_matrice.py)
|  |  
|- solve_bfs(maze: Maze, entry: tuple[int, int], exit: tuple[int, int]) -> str  (bfs_solve.py)
|  |  # finds the shortest path from entry to exit using a BFS
|  |  |
|  |  |- get_cell(self, x: int, y: int) -> MazeCell  (create_matrice.py)
|  |  |- neighbor(self, x: int, y: int, direction: int) -> tuple[int, int] | None  (create_matrice.py)
|  |
|- write_output(maze: Maze, entry: tuple[int, int], exit_: tuple[int, int], path: str, output_file: str) -> None  (a_maze_ing.py)
|  |  # writes the output file: the maze as one hex digit per cell, then entry, exit and path
|  |  |
|  |  |- cell_to_hex(cell: MazeCell) -> str  (a_maze_ing.py)
|  |  |  # converts the four walls of a cell into a single hex digit (one bit per wall)
|  |
|- show(maze: Maze, entry: tuple[int, int], exit_: tuple[int, int], path: str) -> None  (display.py)
|  |  # opens the MLX window, draws the maze and runs the event loop, cleans on exit
|  |  |
|  |  |- setup(self) -> None  (display.py)
|  |  |  # initializes MLX, creates the window and the image buffer, raises RuntimeError if the display is not available
|  |  |
|  |  |- render(self) -> None  (display.py)
|  |  |  # redraws everything in the image and shows the image in the window
|  |  |
|  |  |- pick(colors: tuple[int, ...], index: int) -> int  (display.py)
|  |  |  # returns the color as an index inside a palette
|  |  |
|  |  |- fill_rect(self, x: int, y: int, w: int, h: int, color: int) -> None  (display.py)
|  |  |  # paints a rectangle by writing the bytes straight into the image buffer
|  |  |
|  |  |- get_cell(self, x: int, y: int) -> MazeCell  (create_matrice.py)
|  |  |- fill_pattern(self, pattern: set[tuple[int, int]], color: int) -> None  (display.py)
|  |  |  |  # paints the cells of the "42" as one solid block, with no lines between them
|  |  |  |
|  |  |  |- cell_origin(self, x: int, y: int) -> tuple[int, int]  (display.py)
|  |  |  |- fill_rect(self, x: int, y: int, w: int, h: int, color: int) -> None  (display.py)
|  |  |- path_cells(self) -> list[tuple[int, int]]  (display.py)
|  |  |    # turns the path string (e.g. "EESS") into the list of cells it crosses
|  |  |
|  |  |- fill_cell(self, x: int, y: int, color: int, inset: int) -> None  (display.py)
|  |  |    # paints a cell with a color, leaving a margin of `inset` pixels
|  |  |
|  |  |- cell_origin(self, x: int, y: int) -> tuple[int, int]  (display.py)
|  |  |    # returns the top-left pixel of the cell (x, y)
|  |  
|  |- on_key(keycode: int, visual: Visual) -> None  (display.py)
|  |  |  # handles the keys: ESC quits, P shows or hides the path, C changes the palette
|  |  |
|  |  |- on_close(visual: Visual) -> None  (display.py)
|  |- on_close(visual: Visual) -> None  (display.py)
|  |     # stops the MLX loop, so the program can exit
|  |
|  |- clean(self) -> None  (display.py)
|  |  |  # destroys the image and the window and releases MLX
```
