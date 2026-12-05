"""mazegen: a reusable maze generator.

Quick start::

    from mazegen import MazeGenerator

    gen = MazeGenerator(width=20, height=15, seed=42)
    gen.generate()
    print(gen.solution)
"""

from .generator import (
    E,
    N,
    S,
    W,
    Maze,
    MazeCell,
    MazeGenerator,
)

__all__ = [
    "E",
    "N",
    "S",
    "W",
    "Maze",
    "MazeCell",
    "MazeGenerator",
]
__version__ = "1.0.0"
