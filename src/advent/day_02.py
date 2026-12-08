import pytest

from advent import get_input_file


def calculate_distance(instructions: str, max_distance: bool) -> int:
    pattern = "roygbv"
    len_pattern = len(pattern)

    if max_distance:
        instructions = sorted(
            instructions, key=lambda x: (bool(pattern.index(x)), -pattern.index(x))
        )

    index = distance = 0
    for instruction in instructions:
        index = (index + 1) % len_pattern
        distance += 1
        while pattern[index] != instruction:
            index = (index + 1) % len_pattern
            distance += 1

    return distance

# part 1
i = "obbvb"

@pytest.mark.parametrize(
    "instructions,max_distance,expected",
    [
        ("obbvb", False, 16),
        ("roygbv", False, 11),
        ("vbgyor", False, 30),
        ("vvvvvv", False, 35),
        ("rybryb", True, 32),
        ("vrvbvg", True, 33),
        ("groovyyoyo", True, 55),
        ("roygbvroygbvroygbv", True, 103),
    ]
)
def test_calculate_distance(instructions, max_distance, expected):
    assert calculate_distance(instructions, max_distance) == expected


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        instructions = f.read()
        print(f"Part 1: {calculate_distance(instructions, max_distance=False)}")
        print(f"Part 2: {calculate_distance(instructions, max_distance=True)}")
