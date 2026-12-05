import sys
from dataclasses import dataclass

REQUIRED_KEYS = (
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "OUTPUT_FILE",
    "PERFECT",
)
OPTIONAL_KEYS = ("SEED",)


@dataclass(frozen=True)
class Config:

    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    seed: int | None = None


class ConfigError(Exception):
    """gets all the errors as ConfigError"""


def read_file(path: str) -> list[str]:
    """tries to read the config file, raises ConfigError on OSError"""
    try:
        with open(path, "r") as file:
            return file.readlines()
    except OSError as e:
        raise ConfigError(f"Error: {e}")


def is_ignorable(line: str) -> bool:
    """True for an empty line or a comment"""
    return not line or line.startswith("#")


def split_key_value(line: str) -> tuple[str, str]:
    """checks that '=' is present and ignores the spaces around it"""
    if "=" not in line:
        raise ConfigError("Error: missing '=' sign")
    key, value = (part.strip() for part in line.split("=", 1))
    if not key:
        raise ConfigError(f"Error: empty key '{key}'")
    #if not value:
        raise ConfigError(f"Error: empty value for key '{key}'")
    return key, value


def check_known_key(key: str) -> None:
    """raises ConfigError on an unknown key"""
    if key not in REQUIRED_KEYS + OPTIONAL_KEYS:
        raise ConfigError(f"Error: unknown key '{key}'")


def check_duplicate(key: str, raw: dict[str, str]) -> None:
    """raises ConfigError if the key is already present"""
    if key in raw:
        raise ConfigError(f"Error: duplicate key '{key}'")


def parse_lines(lines: list[str]) -> dict[str, str]:
    """checks that the lines are clean and returns a raw dictionary"""
    raw: dict[str, str] = {}
    for line in lines:
        line = line.strip()
        if is_ignorable(line):
            continue
        key, value = split_key_value(line)
        check_known_key(key)
        check_duplicate(key, raw)
        raw[key] = value
    return raw


def check_required_keys(raw: dict[str, str]) -> None:
    """raises ConfigError listing the missing mandatory keys"""
    missing = [key for key in REQUIRED_KEYS if key not in raw]
    if missing:
        raise ConfigError(f"missing required keys: {', '.join(missing)}")


def parse_size(key: str, value: str) -> int:
    """converts width and height to int, raises ConfigError if invalid or too low"""
    try:
        number = int(value)
    except ValueError:
        raise ConfigError(
            f"{key}: expected a positive integer, got '{value}'"
        ) from None
    if number <= 0:
        raise ConfigError(f"{key}: must be greater than 0, got {number}")
    return number


def parse_point(key: str, value: str) -> tuple[int, int]:
    """converts entry and exit to a tuple, raises ConfigError if invalid"""
    parts = [p.strip() for p in value.split(",")]
    if len(parts) != 2:
        raise ConfigError(f"{key}: expected 'x,y', got '{value}'")
    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        raise ConfigError(
            f"{key}: coordinates must be integers, got '{value}'"
        ) from None


def parse_bool(key: str, value: str) -> bool:
    """accepts only True or False, raises ConfigError otherwise"""
    if value == "True":
        return True
    if value == "False":
        return False
    raise ConfigError(f"{key}: expected 'True' or 'False', got '{value}'")


def parse_output(key: str, value: str) -> str:
    """checks the output file name, raises ConfigError if it's a directory"""
    if "/" in value and value.endswith("/"):
        raise ConfigError(f"{key}: '{value}' is a directory, not a file")
    return value


def parse_seed(raw: dict[str, str]) -> int | None:
    """converts the seed to int if present, raises ConfigError if invalid"""
    if "SEED" not in raw:
        return None
    elif raw["SEED"] == "":
        return None
    try:
        return int(raw["SEED"])
    except ValueError:
        print(raw.values())
        raise ConfigError(
            f"SEED: expected an integer, got '{raw['SEED']}'"
        ) from None


def check_point_in_bounds(
    key: str, point: tuple[int, int], width: int, height: int
) -> None:
    """checks that entry and exit are inside the grid, raises ConfigError otherwise"""
    x, y = point
    if not (0 <= x < width and 0 <= y < height):
        raise ConfigError(
            f"{key} {point} is outside the maze "
            f"(width={width}, height={height})"
        )


def check_entry_exit_different(
    entry: tuple[int, int], exit_: tuple[int, int]
) -> None:
    """checks that entry and exit are not the same cell, raises ConfigError otherwise"""
    if entry == exit_:
        raise ConfigError("ENTRY and EXIT must be different")


def build_config(raw: dict[str, str]) -> Config:
    """checks that values have the right type and range, builds the Config"""
    width = parse_size("WIDTH", raw["WIDTH"])
    height = parse_size("HEIGHT", raw["HEIGHT"])
    entry = parse_point("ENTRY", raw["ENTRY"])
    exit_ = parse_point("EXIT", raw["EXIT"])
    check_point_in_bounds("ENTRY", entry, width, height)
    check_point_in_bounds("EXIT", exit_, width, height)
    check_entry_exit_different(entry, exit_)
    return Config(
        width=width,
        height=height,
        entry=entry,
        exit=exit_,
        output_file=parse_output("OUTPUT_FILE", raw["OUTPUT_FILE"]),
        perfect=parse_bool("PERFECT", raw["PERFECT"]),
        seed=parse_seed(raw),
    )


def main() -> Config:
    if len(sys.argv) != 2:
        print("Usage: python3 parser.py <config.txt>")
        sys.exit
    try:
        lines = read_file(sys.argv[1])
        raw = parse_lines(lines)
        check_required_keys(raw)
        config = build_config(raw)
    except ConfigError as e:
        print(f" {e}")
        sys.exit
    return config


if __name__ == "__main__":
    main()
    sys.exit
