import math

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

    # a b c d e   a   c   b   e   d   c   c   a   e   d   e   b   c   a   e   c   d   e   b   
    # 0 1 2 3 4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22  23
    #             0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18
    #             0   2   1   4   3   2   6   5   4   3   8   7   6   5   4  10   9   8   7
    #           0,0 1,0 1,1 2,0 2,1 2,2 3,0 3,1 3,2 3,3 4,0 4,1 4,2 4,3 4,4 5,0 5,1 5,2 5,3

    #   c   a   a   c   c   d   e   b   c   d   e   a   c   c   d   e   b   b   e   d   e   a
    #  24  25  26  27  28  29  30  31  32  33  34  35  36  37  38  39  40  41  42  43  44  45
    #  19  20  21  22  23  24  25  26  27  28  29  30  31  32  33  34  35  36  37  38  39  40
    #   6   5  12  11  10   9   8   7   6  14  13  12  11  10   9   8   7  16  15  14  13  12
    # 5,4 5,5 6,0 6,1 6,2 6,3 6,4 6,5 6,6 7,0 7,1 7,2 7,3 7,4 7,5 7,6 7,7 8,0 8,1 8,2 8,3 8,4
    
    #   c   c   d   e   a   c   b   e   d   e   a   c   c  [d   c    e    a    c    b    e    d]   e    a    c    c
    #  46  47  48  49  50  51  52  53  54  55  56  57  58  59  60   61   62   63   64   65   66   67   68   69   70
    #  41  42  43  44  45  46  47  48  49  50  51  52  53  54  55   56   57   58   59   60   61   62   63   64   65
    #  11  10   9   8  18  17  16  15  14  13  12  11  10   9  20   19   18   17   16   15   14   13   12   11   10
    # 8,5 8,6 8,7 8,8 9,0 9,1 9,2 9,3 9,4 9,5 9,6 9,7 9,8 9,9 10,0 10,1 10,2 10,3 10,4 10,5 10,6 10,7 10,8 10,9 10,10

    #   0
    # 0,0
    #   2   1
    # 1,0 1,1
    #   4   3   2
    # 2,0 2,1 2,2
    #   6   5   4   3
    # 3,0 3,1 3,2 3,3
    #   8   7   6   5   4
    # 4,0 4,1 4,2 4,3 4,4
    # (row, offset)
    # x = 2*row - offset

    len_seed = len(seed)

    password_start -= 1

    password = ""
    for x in range(password_start, password_start + password_length):
        while x >= len_seed:
            lx = x - len_seed

            # find triangular number
            row = (int(math.sqrt(8*lx + 1)) - 1) // 2

            # find offset
            # calc actual triangular number
            # and subtract from x
            offset = (row * (row+1)) // 2
            offset = lx - offset

            # find number from pattern
            x = (2 * row) - offset

        password += seed[x]
    return password


@pytest.mark.parametrize(
    "password_start,expected",
    [
        (60, "dceacbed"), 
        (100000000000060, "edebcaac")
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
        # seed = "abcde"
        # password_start = 60
        # password_length = 8
        print(f"Part 2: {generate_password_2(seed, password_start, password_length)}")
