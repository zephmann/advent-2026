from advent import get_input_file


def find_location_of_shovel(instructions: list[str], start_location: str) -> str:
    """Find location of `start_location` based on location instructions."""
    instructions = {
        instruction.split()[0]: instruction
        for instruction in instructions
    }

    coords: dict[str, tuple[int]] = {}

    def _find_location(_instruction):
        _parts = _instruction.split()
        _location = _parts[0]

        # if position is already found, return it's coordinates
        if _coord_tuple := coords.get(_location):
            return _coord_tuple

        # A is at X,Y
        if _parts[2] == "at":
            _x, _y = map(int, _parts[3].split(","))

        # A is X,Y from B
        elif _parts[3] == "from":
            _x, _y = _find_location(instructions[_parts[4]])
            _dx, _dy = _parts[2].split(",")
            _x += int(_dx)
            _y += int(_dy)

        # A is between B and C
        else:
            _x1, _y1 = _find_location(instructions[_parts[3]])
            _x2, _y2 = _find_location(instructions[_parts[5]])
            _x = (_x1 + _x2) // 2
            _y = (_y1 + _y2) // 2

        coords[_location] = (_x, _y)
        return _x, _y

    return _find_location(instructions[start_location])


def test_find_location_of_shovel():
    instructions = [
        'A is at 10606,13707',
        'B is +17,-161 from A',
        'C is -91,+60 from D',
        'E is at 10379,13888',
        'G is +0,-0 from H',
        'SHOVEL is between F and C',
        'F is at 9960,13817',
        'D is between E and B',
    ]
    assert find_location_of_shovel(instructions, "SHOVEL") == (10185, 13797)


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        instructions = f.read().splitlines()
        print(f"Part 1: {find_location_of_shovel(instructions, "SHOVEL")}")
        # print(f"Part 2: {find_location_of_shovel(instructions, "X")}")
