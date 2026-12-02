import os
from typing import Any

from create_matrice import Maze, N, E, S, W

# Colori in formato 0xAARRGGBB.
# Ogni tupla e' una "palette": premendo C si passa al colore successivo
# di TUTTE le tuple insieme (stesso indice = stessa combinazione).
# Tutte le tuple devono avere lo stesso numero di elementi.
BACKGROUND_COLORS = (0xFF000000, 0xFFFDF0D5, 0xFF808080, 0xFFB0D0C7)
WALL_COLORS = (0xFFFF69B4, 0xFF669BBC, 0xFFFFFFFF, 0xFF39766E)
PATH_COLORS = (0xFFFFD700, 0xFFC1121F, 0xFF000000, 0xFFB65E4A)
ENTRY_COLORS = (0xFFE2B1B1, 0xFF003049, 0xFFBFD1E5, 0xFF526B80)
EXIT_COLORS = (0xFFE2C2FF, 0xFFF7B1B0, 0xFF4A4E69, 0xFFE4D1A7)
PATTERN_COLORS = (0xFF69DBF2, 0xFF780000, 0xFF542344, 0xFFE8BDB0)
# il terzo e' il piu' carino
ESC = 65307
KEY_P = 112
KEY_C = 99

DIRECTIONS = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}


def pick(colors: tuple[int, ...], index: int) -> int:
    """Sceglie un colore dalla palette (il modulo evita index fuori range)."""
    return colors[index % len(colors)]


class Visual:
    def __init__(
        self,
        maze: Maze,
        entry: tuple[int, int],
        exit_: tuple[int, int],
        path: str,
    ) -> None:
        self.maze = maze
        self.entry = entry
        self.exit = exit_
        self.path = path
        self.show_path = False
        self.color_index = 0

        # dimensione di una cella, scelta in modo che stia nello schermo
        self.cell = max(4, min(1800 // maze.width, 1000 // maze.height))
        self.thick = 4 if self.cell >= 10 else 1
        self.img_w = maze.width * self.cell + self.thick
        self.img_h = maze.height * self.cell + self.thick

        self.mlx: Any = None
        self.mlx_ptr: Any = None
        self.win: Any = None
        self.img: Any = None
        self.data: Any = None
        self.bpp = 32
        self.line = 0
        self.fmt = 0

    # ---------- setup / cleanup ----------
    def setup(self) -> None:
        from mlx import Mlx  # [ignore]

        if not os.environ.get("DISPLAY"):
            raise RuntimeError("no X display (DISPLAY is not set)")
        self.mlx = Mlx()
        self.mlx_ptr = self.mlx.mlx_init()
        if not self.mlx_ptr:
            raise RuntimeError("can't connect to the display")
        self.win = self.mlx.mlx_new_window(
            self.mlx_ptr, self.img_w, self.img_h, "A-Maze-ing"
        )
        if not self.win:
            raise RuntimeError("can't create the window")
        self.img = self.mlx.mlx_new_image(
            self.mlx_ptr, self.img_w, self.img_h
        )
        self.data, self.bpp, self.line, self.fmt = (
            self.mlx.mlx_get_data_addr(self.img)
        )

    def clean(self) -> None:
        if self.img:
            self.mlx.mlx_destroy_image(self.mlx_ptr, self.img)
            self.img = None
        if self.win:
            self.mlx.mlx_destroy_window(self.mlx_ptr, self.win)
            self.win = None
        if self.mlx_ptr:
            self.mlx.mlx_release(self.mlx_ptr)
            self.mlx_ptr = None

    # ---------- disegno ----------
    def fill_rect(
        self, x: int, y: int, w: int, h: int, color: int
    ) -> None:
        """Riempie un rettangolo scrivendo direttamente nel buffer."""
        step = self.bpp // 8
        order = "little" if self.fmt == 0 else "big"
        row = color.to_bytes(4, order) * w  # [ignore]
        for py in range(y, y + h):
            start = py * self.line + x * step
            self.data[start : start + w * step] = row

    def cell_origin(self, x: int, y: int) -> tuple[int, int]:
        return x * self.cell, y * self.cell

    def fill_cell(self, x: int, y: int, color: int, inset: int) -> None:
        ox, oy = self.cell_origin(x, y)
        size = self.cell - 2 * inset
        self.fill_rect(ox + inset, oy + inset, size, size, color)

    def fill_pattern(
        self, pattern: set[tuple[int, int]], color: int
    ) -> None:
        """Colora il logo 42 come un blocco unico, senza righe di sfondo."""
        t = self.thick
        for x, y in pattern:
            ox, oy = self.cell_origin(x, y)
            self.fill_rect(ox, oy, self.cell, self.cell, color)
            right = (x + 1, y) in pattern
            down = (x, y + 1) in pattern
            if right:  # striscia tra questa cella e quella a destra
                self.fill_rect(ox + self.cell, oy, t, self.cell, color)
            if down:  # striscia tra questa cella e quella sotto
                self.fill_rect(ox, oy + self.cell, self.cell, t, color)
            if right and down and (x + 1, y + 1) in pattern:
                self.fill_rect(ox + self.cell, oy + self.cell, t, t, color)

    def path_cells(self) -> list[tuple[int, int]]:
        x, y = self.entry
        cells = [(x, y)]
        for letter in self.path:
            dx, dy = DIRECTIONS[letter]
            x, y = x + dx, y + dy
            cells.append((x, y))
        return cells

    def render(self) -> None:
        i = self.color_index
        wall_color = pick(WALL_COLORS, i)

        # 0) sfondo
        self.fill_rect(
            0, 0, self.img_w, self.img_h, pick(BACKGROUND_COLORS, i)
        )

        # 1) colori delle celle
        # celle del "42" = quelle con tutti e 4 i muri chiusi
        pattern = {
            (x, y)
            for y in range(self.maze.height)
            for x in range(self.maze.width)
            if all(self.maze.get_cell(x, y).walls)
        }
        self.fill_pattern(pattern, pick(PATTERN_COLORS, i))
        if self.show_path:
            for x, y in self.path_cells():
                self.fill_cell(x, y, pick(PATH_COLORS, i), self.cell // 3)
        self.fill_cell(*self.entry, pick(ENTRY_COLORS, i), self.thick + 1)
        self.fill_cell(*self.exit, pick(EXIT_COLORS, i), self.thick + 1)

        # 2) muri sopra (le celle del 42 non disegnano i loro muri:
        #    il contorno lo disegnano le celle libere vicine)
        t = self.thick
        for y in range(self.maze.height):
            for x in range(self.maze.width):
                if (x, y) in pattern:
                    continue
                walls = self.maze.get_cell(x, y).walls
                ox, oy = self.cell_origin(x, y)
                if walls[N]:
                    self.fill_rect(ox, oy, self.cell + t, t, wall_color)
                if walls[S]:
                    self.fill_rect(
                        ox, oy + self.cell, self.cell + t, t, wall_color
                    )
                if walls[W]:
                    self.fill_rect(ox, oy, t, self.cell + t, wall_color)
                if walls[E]:
                    self.fill_rect(
                        ox + self.cell, oy, t, self.cell + t, wall_color
                    )

        self.mlx.mlx_put_image_to_window(
            self.mlx_ptr, self.win, self.img, 0, 0
        )


# ---------- callback ----------
def on_close(visual: Visual) -> None:
    visual.mlx.mlx_loop_exit(visual.mlx_ptr)


def on_key(keycode: int, visual: Visual) -> None:
    if keycode == ESC:
        on_close(visual)
    elif keycode == KEY_P:
        visual.show_path = not visual.show_path
        visual.render()
    elif keycode == KEY_C:
        # cambia insieme sfondo, muri, entry, exit, path e logo 42
        visual.color_index += 1
        visual.render()


def show(
    maze: Maze,
    entry: tuple[int, int],
    exit_: tuple[int, int],
    path: str,
) -> None:
    visual = Visual(maze, entry, exit_, path)
    try:
        visual.setup()
        visual.render()
        visual.mlx.mlx_key_hook(visual.win, on_key, visual)
        visual.mlx.mlx_hook(visual.win, 33, 0, on_close, visual)
        visual.mlx.mlx_loop(visual.mlx_ptr)
    finally:
        visual.clean()
