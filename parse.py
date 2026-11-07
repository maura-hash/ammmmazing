import sys


class ConfigError(Exception):
    """in teoria basta scriverla cosi' serve a prendere tutti gli errori"""


def trying_to_read() -> str | None:
    if len(sys.argv) == 2:
        try:
            print(f"Accessing file {sys.argv[1]}")
            with open(sys.argv[1], "r") as file:
                im_reading = file.read()
                return im_reading
        except OSError as e:
            raise ConfigError("ERROR file could not be read")
    else:
        return None


def get_config() -> dict[str, str]:
    content = trying_to_read()
    if not content:
        return print("Usage python3 a_maze_ing <confing.txt>")
    content_dict = {}
    content = content.split("\n")
    for con in content:
        con = con.split("=", 1)
        content_dict[con[0]] = con[1]
    return content_dict


def value_in_between(ref, min, max):
    return ref >= min and ref <= max


def parsing() -> None:
    content_dict = get_config()
    big_rules = [
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "OUTPUT_FILE",
        "PERFECT",
    ]
    for key in big_rules:
        if key not in content_dict:
            raise ConfigError(f"Key {key} is missing")
        elif not content_dict[key].strip():
            raise ConfigError(f"Value from {key} is missing")

    """come posso far stampare tutti gli errori?"""
    try:
        width = int(content_dict["WIDTH"])
    except (ValueError, KeyError):
        raise ConfigError(f"WIDTH must be an integer: {width}")
    if not value_in_between(width, 2, 15):
        raise ConfigError(f"WIDTH not in range: {width}")

    try:
        height = int(content_dict["HEIGHT"])
    except (ValueError, KeyError):
        raise ConfigError(f"HEIGHT must be an integer: {height}")
    if not value_in_between(height, 2, 15):
        raise ConfigError(f"HEIGHT not in range: {height}")

    # faccio split dei 2 valori perche' mi serve che siano int
    # poi controllo se sono validi
    try:
        entry1, entry2 = content_dict["ENTRY"].split(",")
        entry = (int(entry1), int(entry2))
    except (ValueError, KeyError):
        raise ConfigError(f"ENTRY must be 2 integers <1,1>")
    if not (0 <= entry[0] < width and 0 <= entry[1] < height):
        raise ConfigError("ENTRY out of bounds")

    try:
        exit1, exit2 = content_dict["EXIT"].split(",")
        exit = (int(exit1), int(exit2))
    except (ValueError, KeyError):
        raise ConfigError(f"EXIT must be 2 integers <1,1>:")
    if not (0 <= exit[0] < width and 0 <= exit[1] < height):
        raise ConfigError("EXIT out of bounds")

    try:
        output, ext = content_dict["OUTPUT_FILE"].split(".")
        if not ext == "txt":
            raise ConfigError("OUTPUT_FILE usage <file.txt> ttt")
    except (ValueError, KeyError):
        raise ConfigError("OUTPUT_FILE usage <file.txt>")

    value = content_dict["PERFECT"].strip().lower()
    if value not in ("true", "false"):
        raise ConfigError("PERFECT must be true or false")

    content_dict["WIDTH"] = int(content_dict["WIDTH"])
    content_dict["HEIGHT"] = int(content_dict["HEIGHT"])
    content_dict["ENTRY"] = entry
    content_dict["EXIT"] = exit
    #content_dict["PERFECT"] = value == "true"
    return content_dict  # TUTTO IL DIZIONARIO E' PARSATO E CONTROLLATO


if __name__ == "__main__":
    try:
        parsed_dict = parsing()
    except ConfigError as e:
        print(f"Config error: {e}")
        sys.exit(1)
    print(parsed_dict)
