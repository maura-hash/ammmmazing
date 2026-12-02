import sys
from parser import (
    Config,
    read_file,
    parse_lines,
    check_required_keys,
    build_config,
)

N, E, S, W = 0, 1, 2, 3
DELTA = {N: (0, -1), E: (1, 0), S: (0, 1), W: (-1, 0)}  # dx, dy
OPPOSITE = {N: S, S: N, E: W, W: E}


class MazeCell:
    def __init__(self) -> None:
        self.walls = [
            1,
            1,
            1,
            1,
        ]  # 1 = muro presente, 0 = muro assente / abbattuto
        self.visited = False


class Maze:
    def __init__(self, width: int, height: int) -> None:
        self.width = width  # numero colonne
        self.height = height  # numero righe
        # grid[y][x] = MazeCell diversa per ogni posizione
        #
        self.grid = [
            [MazeCell() for _ in range(width)] for _ in range(height)
        ]
        # crea la matrice con i valori di width e height

    # dentro i bordi
    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    # ritorna informazione sulla singola cella
    # Wrapper per evitare di invertire x e y:
    # fuori da qui ragioni in (x, y), qui dentro viene girato in [y][x].
    def get_cell(self, x: int, y: int) -> MazeCell:
        return self.grid[y][x]

    def neighbor(
        self, x: int, y: int, direction: int
    ) -> tuple[int, int] | None:
        dx, dy = DELTA[direction]
        nx, ny = x + dx, y + dy
        # Se la vicina è fuori dalla griglia restituisce None
        # (vuol dire che quel lato è il bordo del labirinto).
        return (nx, ny) if self.in_bounds(nx, ny) else None

    def destroy_wall(self, x: int, y: int, direction: int) -> None:
        n = self.neighbor(x, y, direction)
        if n is None:
            return  # siamo sul bordo esterno che non puo essere rotto

        self.get_cell(x, y).walls[direction] = 0
        # *n spachetta la tupla (nx, ny)
        self.get_cell(*n).walls[OPPOSITE[direction]] = 0


# CARICA IL CONFIG------
def load_config(path: str) -> Config:
    lines = read_file(path)  # legge il file
    raw = parse_lines(lines)  # dizionari del config.txt
    check_required_keys(raw)  # chiave mancante???
    return build_config(raw)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 matrice.py <config.txt>")
        sys.exit


if __name__ == "__main__":
    # Il valore restituito da main() diventa il codice di uscita del programma:
    # 0 = tutto ok, 1 = errore.
    sys.exit(main())
