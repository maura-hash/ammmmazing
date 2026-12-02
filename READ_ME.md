						
						a_maze_ing.py:
						
-----------------------------------------------------------------------------------------------------------------------------------------------
|- main():
|*#checks on the correct arguments number, shows Usage if else, exits if ConfigError*
|	|- load_config(path: str) -> Config
|	|
|	|		|- read_file(path: str) -> list[str] (def in: parser.py)
|	|		|*#tries to read from the config file and returns a list of lines, raise ConfigError if OSError*
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|		|- parse_lines(lines:list[str]) -> dict[str, str] (def in: parser.py)
|	|		|*#given the list of lines, checks if they're clean and returns a raw dictionary*
|   |       | 			|- is_ignorable(line: str) -> bool
|   |       |			|*#returns True if an empty line or a comment is found*
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|   |       |			|- split_key_value(line: str) -> tuple[str, str] (def in: parser.py)
|   |       |			|*#checks if '=' is present and makes sure that spaces around it are ignored*
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|   |       |			|- check_known_key(key: str) -> None (def in: parser.py)
|   |       |			|*#raises ConfigError if an unknown key is present*
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|   |       |			|- check_duplicate(key: str, raw: dict[str, str]) (def in: parser.py)
|   |       |			|*#raises ConfigError if a key is already present*
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|		|- check_required_keys(raw: dict[str, str]) -> None (def in: parser.py)
|	|		|*#raises ConfigError if some obligatory keys are missing and creates a list of them*
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|		|- build_config(raw: dict[str, str]) -> Config (def in: parser.py)
|	|		|*#given the raw dictionary, checks if the values are in the correct range and type and builds the config* 
|	|		|			|- parse_size(key: str, value: str) -> int
|   |       |         	|*#converts width and height in int, raises ConfigError if ValueError or too low values*
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|	|	    |           |- parser_point(key: str, value: str) -> tuple[int, int] (def in: parser.py)
|   |       |	        |*#converts the entry and exit arguments in tuple, raises ConfigError if ValueError*
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|   |       |         	|- parse_bool(key: str, value: str) -> bool (def in: parser.py)
|   |       |         	|*#accepts only True or False, raises ConfigError if else*
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|   |       |         	|- parse_output(key: str, value: str) -> str (def in: parser.py)
|   |       |         	|*#controls the file name*
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|   |       |        	|- parse_seed(raw: dict[str, str]) -> int | None (def in: parser.py)
|   |       |         	|*#converts seed in int if present, raises ConfigError if ValueError*
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|   |       |         	|- check_point_in_bounds(key: str, point: tuple[int, int], width: int, height: int) -> None (def in: parser.py)
|   |       |         	|*#verifies that entry and exit are inside the greed, raises ConfigError if else*
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|   |       |         	|- check_entry_exit_different(entry: tuple[int, int], exit: tuple[int, int]) -> None (def in: parser.py)
|   |       |         	|*#verifies that entry and exit are not in the same spot, raises ConfigError if else*
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|- place_42_pattern(maze: Maze, entry: tuple[int, int], exit_: tuple[int, int], PATTERN_42) -> set[tuple[int, int]] (def in: pattern_42.py)
|	|
|	|		|- get_cell(self, x: int, y: int) -> MazeCell (def in: create_matrice.py)
|	|------------------------------------------------------------------------------------------------------------------------------------------
|	|- dfs_gen(maze: Maze, start: tuple[int, int], seed: int | None) -> None (def in: dfs_gen.py)
|	|
|	|		|- get_cell(self, x: int, y: int) -> MazeCell (def in: create_matrice.py)
|	|		|
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|		|- neighbor(self, x: int, y: int, direction: int) -> tuple[int, int] | None (def in: create_matrice.py)
|	|		|
|	|		|			|- in_bounds(self, x: int, y: int) -> bool (def in: create_matrice.py)
|	|		|			|
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|		|- destroy_wall(self, x: int, y: int, direction: int) -> None (def in: create_matrice.py)
|	|		|
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|- open_extra_walls(maze: Maze, seed: int | None, blocked: set[tuple[int, int]], p: float = 0.5,) -> None (def in: perfect_false.py)
|	|
|	|		|- get_cell(self, x: int, y: int) -> MazeCell (def in: create_matrice.py)
|	|		|- neighbor(self, x: int, y: int, direction: int) -> tuple[int, int] | None (def in: create_matrice.py)
|	|		|- destroy_wall(self, x: int, y: int, direction: int) -> None (def in: create_matrice.py)
|	|------------------------------------------------------------------------------------------------------------------------------------------
|	|- solve_bfs(maze: Maze, entry: tuple[int, int], exit: tuple[int, int]) -> str (def in: bfs_solve.py)
|	|
|	|		|- get_cell(self, x: int, y: int) -> MazeCell (def in: create_matrice.py)
|	|		|- neighbor(self, x: int, y: int, direction: int) -> tuple[int, int] | None (def in: create_matrice.py)
|	|------------------------------------------------------------------------------------------------------------------------------------------
|	|- write_output(maze: Maze, entry: tuple[int, int], exit_: tuple[int, int], path: str, output_file: str) -> None (def in: a_maze_ing.py) 
|	|
|	|		|- cell_to_hex(cell: MazeCell) -> str (def in: a_maze_ing.py)
|	|		|
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|- show(maze: Maze, entry: tuple[int, int], exit_: tuple[int, int], path: str) -> None (def in: display)
|	|
|	|		|- setup(self) -> None (def in: display)
|	|		|
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|		|- render(self) -> None (def in: display)
|	|		|
|	|		|			|- pick(colors: tuple[int, ...], index: int) -> int (def in: display)
|	|		|			|
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|	|		|			|- fill_rect(self, x: int, y: int, w: int, h: int, color: int) -> None (def in: display)
|	|		|			|
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|	|		|			|- get_cell(self, x: int, y: int) -> MazeCell (def in: create_matrice.py)
|	|		|			|- fill_pattern(self, pattern: set[tuple[int, int]], color: int) -> None (def in: display)
|	|		|			|
|	|		|			|			|- cell_origin(self, x: int, y: int) -> tuple[int, int] (def in: display)
|	|		|			|			|- fill_rect(self, x: int, y: int, w: int, h: int, color: int) -> None (def in: display)
|	|		|			|- path_cells(self) -> list[tuple[int, int]] (def in: display)
|	|		|			|
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|	|		|			|- fill_cell(self, x: int, y: int, color: int, inset: int) -> None (def in: display)
|	|		|			|
|	|		|			|----------------------------------------------------------------------------------------------------------------------
|	|		|			|- cell_origin(self, x: int, y: int) -> tuple[int, int] (def in: display)
|	|		|			|
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|		|- on_key(keycode: int, visual: Visual) -> None (def in: display)
|	|		|
|	|		|			|- on_close(visual: Visual) -> None (def in: display)
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|		|- on_close(visual: Visual) -> None (def in: display)
|	|		|
|	|		|----------------------------------------------------------------------------------------------------------------------------------
|	|		|- clean(self) -> None (def in: display)
|	|		|
-----------------------------------------------------------------------------------------------------------------------------------------------
