# mazegen

A small, dependency-free Python module that generates mazes (depth-first
search), draws an optional "42" pattern and finds the shortest solution
(breadth-first search).

## Installation

```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

## Basic example

```python
from mazegen import MazeGenerator

gen = MazeGenerator(width=20, height=15, seed=42)
gen.generate()

print(gen.solution)          # e.g. "SSEENNE..." (N, E, S, W letters)
for row in gen.hex_rows():   # one hex digit per cell
    print(row)
```

## Custom parameters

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

## Accessing the maze structure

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

## Accessing a solution

```python
gen.solution          # shortest path as letters, "" if unreachable
gen.solution_cells()  # the same path as a list of (x, y) cells
```

The solution goes from `entry` to `exit` and is always the shortest one.
