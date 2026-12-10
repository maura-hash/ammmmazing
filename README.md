_This project has been created as part of the 42 curriculum by gicinzio, dmoda

# A-Maze-ing

## Description

A-Maze-ing is a maze generator written in Python. 
- It reads a configuration file (config.txt) and generates a maze from it, which can be perfect (using DFS backtracking) or not perfect (braiding on a perfect maze). 
- Inside the maze a "42" pattern can be found as blocked cells, as long as the maze size allows it. 
- It solves the maze with BFS, showing the shortest path. 
- It then writes it to an output file in hexadecimal format and shows it in a window drawn with MiniLibX (MLX), with different palettes to choose from with interactive controls (Esc for exit, P for showing the path and C for changing color palette).

## Call graph

Each node is a function. Its children are the functions it calls.
The file in brackets is where the function is defined.

```text
main()  (a_maze_ing.py)
|  # checks the number of arguments, shows Usage if wrong, exits on ConfigError and then:
|
|- load_config(path: str) -> Config  (a_maze_ing.py)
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
|- dfs_gen(maze: Maze, start: tuple[int, iAll the code was read, tested and understood by the team before being used.nt], seed: int | None) -> None  (dfs_gen.py)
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
|  |  |- destroAll the code was read, tested and understood by the team before being used.y_wall(self, x: int, y: int, direction: int) -> None  (create_matrice.py)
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

## Instructions

### Requirements

- Python 3.10 or later
- flake8 and mypy (for make lint)
- the MLX Python wrapper

### Installation
- bash
- make install

### Execution
- bash
- make run
- python3 a_maze_ing.py my_config.txt

### Other Makefile rules

- make install	installs the dependencies
- make run	runs the program with config.txt
- make debug	runs the program under pdb
- make lint	runs flake8 and mypy
- make lint-strict	runs flake8 and mypy --strict
- make clean	removes __pycache__ and the mypy cache
- make build	builds the installable package

### Display controls
- P	show or hide the shortest path
- C 	switch to the next color palette (background, walls, path, entry, exit and "42" change together)
- ESC 	quit
- R	regenerate a new maze

### Configuration file

The configuration file is a list of KEY=VALUE lines:

Key	        Required	Format
WIDTH   	yes	        integer         (>= 3)
HEIGHT	    	yes	        integer         (>= 3)
ENTRY	    	yes	        x,y
EXIT	    	yes	        x,y
OUTPUT_FILE	yes	        file name.txt	(where the maze is written)
PERFECT	    	yes	        True or False	(perfect maze or maze with loops)
SEED	    	no	        integer	        (same seed and same parameters give the same maze)

### Parsing rules:

- empty lines and lines starting with # are ignored;
- spaces around = are ignored;
- unknown keys, duplicated keys, missing keys and empty values are errors;
- ENTRY and EXIT must be inside the maze and must be different;
- any error prints a clear message and exits with a non-zero code, without a traceback.

### Output file format

The maze is written one row per line, with one hexadecimal digit per cell. Each bit of the digit represents one wall of the cell (1 = wall closed, 0 = wall open). After the grid, the file contains the entry coordinates, the exit coordinates and the shortest path as a sequence of N, E, S, W letters.

### Algorithms

- Perfect maze: iterative DFS (recursive backtracker)
- Imperfect maze: given the perfect maze, makes it imperfect with braiding (eliminating the dead-ends)
- Solving the maze: BFS returns the shortest path (the solution is found with a breadth-first search from the entry. Each discovered cell remembers the cell it came from and the direction used, so the path is rebuilt backwards from the exit and then reversed.)


## Reusable code: mazegen

A small, dependency-free Python module that generates mazes (depth-first
search), draws an optional "42" pattern and finds the shortest solution
(breadth-first search).

### Installation

```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

### Basic example

```python
from mazegen import MazeGenerator

gen = MazeGenerator(width=20, height=15, seed=42, perfect=True, seed=1)
gen.generate()

print(gen.solution)          # e.g. "SSEENNE..." (N, E, S, W letters)
for row in gen.hex_rows():   # one hex digit per cell
    print(row)
```

### Custom parameters

```python
gen = MazeGenerator(
    width=30,             # columns
    height=20,            # rows
    entry=(0, 0),         # (x, y) of the entry
    exit_=(29, 19),       # (x, y) of the exit (default: bottom-right)
    seed=1234,            # same seed + same parameters = same maze
    perfect=False,        # True: one path only; False: adds loops
    pattern_42=True,      # draw the "42" with closed cells
)
gen.generate()
```

- Without `seed` every call to `generate()` gives a different maze.
- Invalid parameters (size <= 0, entry or exit outside the maze, entry equal
  to exit) raise `ValueError`.
- The "42" is skipped when the maze is too small (less than 9 x 7) or when
  entry/exit fall inside it. In that case `gen.pattern_error` explains why
  and the maze is still generated.

### Accessing the maze structure

After `generate()`:

| Attribute / method        | Meaning                                         |
|---------------------------|-------------------------------------------------|
| `gen.maze`                | the `Maze` object (grid of `MazeCell`)          |
| `gen.maze.width/height`   | size of the maze                                |
| `gen.maze.get_cell(x, y)` | the cell at column `x`, row `y`                 |
| `cell.walls`              | list `[N, E, S, W]`, `1` = wall, `0` = open     |
| `gen.hex_rows()`          | the maze as hex rows (bit 0=N, 1=E, 2=S, 3=W)   |
| `gen.pattern_cells`       | set of `(x, y)` cells that form the "42"        |

```python
from mazegen import N, E, S, W

cell = gen.maze.get_cell(0, 0)
if not cell.walls[E]:
    print("you can go east from the entry")
```

### Accessing a solution

```python
gen.solution          # shortest path as letters, "" if unreachable
gen.solution_cells()  # the same path as a list of (x, y) cells
```

The solution goes from `entry` to `exit` and is always the shortest one.

## Team and project management

Roles: gicinzio focused more on the MLX part, while dmoda implemented the algorythms. Still, both worked on both parts: gicinzio wrote the Makefile, create_matrice.py, pattern_42.py, display.py, standalone module and put everything together in a_maze_ing.py. dmoda wrote this README, parser.py, dfs_gen.py, perfect_false.py, bfs_solve.py, designed the 42 pattern and searched for the absolutely-non-required color palettes.

What worked well: gicinzio and dmoda have been able to work together on everything, while still focusing on onces roles. And, of course, their natural charisma and shine helped too.

What could be improved: dmoda could start waking up earlier, nothing else.

## Resources
- Maze generation algorithms (Wikipedia)
- Breadth-first search (Wikipedia)
- Python random module
- Python dataclasses module
- Python collections.deque

## Use of AI
AI (Claude) was used as a study and review aid for:
- planning the project structure and the order of the work;
- explaining the DFS and BFS algorithms with interactive presentation;
- reviewing the parser, the error handling and the type hints;
- reviewing the generation of imperfect mazes;
- the formatting of this documentation.

## License
Use this code however you want, just promise to do it with good taste.
Best regards, 
gicinzio and dmoda <3
