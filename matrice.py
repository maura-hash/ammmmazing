from dataclasses import dataclass
import parse


@dataclass(frozen=True)  # frozen per evitare di cambiare i valor
class MazeConfig:

    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    # seed: int #da dove le prende chi lo sa(io no)


class Maze:
    def __init__(self, w, h):
        self.width = w
        self.height = h
        # self.grid = [for w in w for _ in range(h)]
        self.grid = [[[self.MazeCell()] * w] * h]

    class MazeCell: ...


if __name__ == "__main__":
    raw_config = parse.parsing()
    config = MazeConfig(
        width=raw_config["WIDTH"],
        height=raw_config["HEIGHT"],
        entry=raw_config["ENTRY"],
        exit=raw_config["EXIT"],
        output_file=raw_config["OUTPUT_FILE"],
        perfect=raw_config["PERFECT"],
        # eed=raw_config.get("SEED"),
    )
    print(type(config.entry))
    maze = Maze(config.width, config.height)
    """ 
    N = 0
    E = 1
    S = 2
    O = 3
    cell.walls = [1, 1, 1, 1]  # 1 se ci sta il muro, 0 se assente
    cell.walls[N] == cell.walls[0]
    #if cell.walls[N] == 0:
        ...  # muro bucato

    # maze.cells[3, 5].walls[O]
    # maze.cells[3, 5].get_wall_state(N)

    maze.destroy_wall(cell, N)
    """
