import pytest

from advent import get_input_file


def generate_password_1(seed: str, password_start: int, password_length: int) -> str:
    """Generate a password from `seed`."""

    total_length = password_start + password_length

    index = 0
    while len(seed) <= total_length:
        stop_index = index + index + 1
        temp = "".join(reversed(seed[index:stop_index]))
        seed += temp
        index += 1

    index = password_start - 1
    password = seed[index:index + password_length]
    
    return password


def test_generate_password_1():
    assert generate_password_1("abcde", 60, 8) == "dceacbed"


def generate_password_2(seed: str, password_start: int, password_length: int) -> str:
    """Generate a password from `seed`."""
    len_seed = len(seed)

    password = ""
    for x in range(password_start, password_start + password_length):
        while x > len_seed:
            row = 0
            offset = 0
            x = 0

        password += seed[x]
    return password


@pytest.mark.parametrize(
    "password_start,expected",
    [
        (60, "dceacbed"), 
        # (100000000000060, "edebcaac")
    ]
)
def test_generate_password_2(password_start, expected):
    assert generate_password_2("abcde", password_start, 8) == expected


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        data = f.read().splitlines()
        seed = data[0].split()[-1]
        password_start = int(data[1].split()[-1])
        password_length = int(data[2].split()[-1])
        print(f"Part 1: {generate_password_1(seed, password_start, password_length)}")
        password_start += 100000000000000
        # print(f"Part 2: {generate_password_2(seed, password_start, password_length)}")
