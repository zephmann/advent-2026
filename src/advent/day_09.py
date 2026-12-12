from advent import get_input_file

SYMBOLS = {
    ".": "□",
    "#": "╳",
    "|": "│",
    "-": "─",
    "L": "└",
    "J": "┘",
    "F": "┌",
    "7": "┐",
}
REV_SYMBOLS = {y: x for x, y in SYMBOLS.items()}

TOP_BLOCKERS = ("╳", "─", "└", "┘")
LEFT_BLOCKERS = ("╳", "│", "┘", "┐")
BOTTOM_BLOCKERS = ("╳", "─", "┌", "┐")
RIGHT_BLOCKERS = ("╳", "│", "└", "┌")

# top, left, bottom, right
BLOCKER_SYMBOLS = {
    (True, True, False, False): "┌",
    (True, False, True, False): "─",
    (True, False, False, True): "┐",
    (False, True, True, False): "└",
    (False, True, False, True): "│",
    (False, False, True, True): "┘",
}

TOP_CONNECTORS = ("│", "┌", "┐")
LEFT_CONNECTORS = ("─", "┌", "└")
BOTTOM_CONNECTORS = ("│", "┘", "└")
RIGHT_CONNECTORS = ("─", "┘", "┐")

# top, left, bottom, right
# Opposite of BLOCKER_SYMBOLS?
CONNECTOR_SYMBOLS = {
    (False, False, True, True): "┌",
    (False, True, False, True): "─",
    (False, True, True, False): "┐",
    (True, False, False, True): "└",
    (True, False, True, False): "│",
    (True, True, False, False): "┘",
}

SYMBOL_PRINT_TIMES = {".": 0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

DEBUG = False


def _print_combos():
    symbols = SYMBOLS
    symbols.pop(".")
    symbols = symbols.values()
    for top in symbols:
        for bottom in symbols:
            for right in symbols:
                for left in symbols:
                    top_is_blocked = top in TOP_BLOCKERS
                    left_is_blocked = left in LEFT_BLOCKERS
                    bottom_is_blocked = bottom in BOTTOM_BLOCKERS
                    right_is_blocked = right in RIGHT_BLOCKERS

                    symbol_code = tuple(
                        map(
                            int,
                            (
                                top_is_blocked,
                                left_is_blocked,
                                bottom_is_blocked,
                                right_is_blocked,
                            ),
                        )
                    )

                    symbol = BLOCKER_SYMBOLS.get(symbol_code)
                    if symbol:
                        print(f" {top} ")
                        print(f"{left}{symbol}{right}")
                        print(f" {bottom} ")
                        print()


def _print_board(board):
    if DEBUG:
        for row in board:
            print("".join(row))
        print()


def solve_board_1(board):
    board = [[SYMBOLS[x] for x in row] for row in board]

    _print_board(board)

    max_row = len(board) - 1
    max_col = len(board[0]) - 1

    change_found = True
    while change_found:
        change_found = False
        for y, row in enumerate(board):
            for x, cell in enumerate(row):
                # skip non-empty cells
                if cell != "□":
                    continue

                if y == 5 and x == 1:
                    pass

                # check if two edges are blocked
                top_is_blocked = y == 0 or board[y - 1][x] in TOP_BLOCKERS
                left_is_blocked = x == 0 or board[y][x - 1] in LEFT_BLOCKERS
                bottom_is_blocked = y == max_row or board[y + 1][x] in BOTTOM_BLOCKERS
                right_is_blocked = x == max_col or board[y][x + 1] in RIGHT_BLOCKERS

                symbol_code = (
                    top_is_blocked,
                    left_is_blocked,
                    bottom_is_blocked,
                    right_is_blocked,
                )

                # we found a match
                symbol = BLOCKER_SYMBOLS.get(symbol_code)
                if symbol:
                    board[y][x] = symbol
                    change_found = True
                    _print_board(board)
                    continue

                # check if two edges are symbols
                top_is_connector = y > 0 and board[y - 1][x] in TOP_CONNECTORS
                left_is_connector = x > 0 and board[y][x - 1] in LEFT_CONNECTORS
                bottom_is_connector = (
                    y < max_row and board[y + 1][x] in BOTTOM_CONNECTORS
                )
                right_is_connector = x < max_col and board[y][x + 1] in RIGHT_CONNECTORS

                symbol_code = (
                    top_is_connector,
                    left_is_connector,
                    bottom_is_connector,
                    right_is_connector,
                )

                # we found a match
                symbol = CONNECTOR_SYMBOLS.get(symbol_code)
                if symbol:
                    board[y][x] = symbol
                    change_found = True
                    _print_board(board)
                    continue

        if DEBUG:
            print("pass done\n")

    return [[REV_SYMBOLS[x] for x in row] for row in board]


def solve_board_2(board):
    board = [[SYMBOLS[x] for x in row] for row in board]

    _print_board(board)

    return [[REV_SYMBOLS[x] for x in row] for row in board]


def calc_print_time(board):
    total_print_time = 0
    for y, row in enumerate(board):
        for x, cell in enumerate(row):
            time_factor = (x * 1000) + y + 1
            total_print_time += SYMBOL_PRINT_TIMES[cell] * time_factor
    return total_print_time


def test_solve_board_1():
    global DEBUG
    DEBUG = True

    board = [
        [".", ".", ".", "#", ".", "."],
        [".", ".", ".", ".", ".", "."],
        ["F", ".", ".", ".", "F", "."],
        ["L", ".", ".", "7", ".", "."],
        [".", ".", ".", ".", ".", "."],
        [".", ".", ".", "#", ".", "."],
    ]

    expected_board = [
        ["F", "-", "7", "#", "F", "7"],
        ["L", ".", ".", ".", ".", "."],
        ["F", ".", ".", "J", "F", "."],
        ["L", ".", ".", "7", ".", "."],
        ["F", ".", ".", ".", ".", "."],
        ["L", "-", "J", "#", "L", "J"],
    ]

    assert solve_board_1(board) == expected_board


def test_calc_print_time():
    board = [["F", "-", "7"], ["|", "#", "|"], ["L", "-", "J"]]
    assert calc_print_time(board) == 50104


def test_solve_and_calc_part_1():
    board = [
        [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
        [".", "|", ".", "F", ".", ".", "|", ".", ".", "."],
        [".", ".", "|", ".", ".", ".", ".", "-", ".", "."],
        [".", ".", ".", "L", ".", "F", "-", ".", ".", "J"],
        ["L", ".", ".", ".", "#", ".", ".", ".", "-", "."],
        [".", ".", ".", ".", ".", "-", ".", ".", ".", "|"],
        [".", ".", "7", "#", "L", ".", ".", "|", ".", "."],
        ["|", ".", ".", ".", ".", ".", ".", ".", ".", "."],
        [".", ".", "|", "|", ".", ".", "-", ".", "-", "."],
        [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    ]

    expected_board = [
        ["F", "7", "F", "-", ".", ".", ".", ".", ".", "7"],
        ["|", "|", "|", "F", ".", ".", "|", "L", ".", "."],
        [".", ".", "|", "|", "F", "J", "L", "-", ".", "."],
        [".", ".", ".", "L", "J", "F", "-", ".", ".", "J"],
        ["L", ".", ".", "7", "#", "L", ".", ".", "-", "7"],
        ["F", ".", ".", "J", "F", "-", ".", "F", "7", "|"],
        ["|", "F", "7", "#", "L", ".", ".", "|", "|", "|"],
        ["|", "|", "|", "F", ".", ".", ".", "J", "L", "J"],
        ["|", "|", "|", "|", ".", ".", "-", "-", "-", "7"],
        ["L", "J", "L", "J", "L", "-", "-", "-", "-", "J"],
    ]

    solved_board = solve_board_1(board)
    assert solved_board == expected_board
    assert calc_print_time(solved_board) == 1853455


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        board = [list(l) for l in f.read().splitlines()]
        solved_board = solve_board_1(board)
        print(f"Part 1: {calc_print_time(solved_board)}")
        solved_board = solve_board_2(solved_board)
        print(f"Part 1: {calc_print_time(solved_board)}")


# Start
# □□□╳□□
# □□□□□□
# ┌□□□┌□
# └□□┐□□
# □□□□□□
# □□□╳□□

# Part 1
# ┌─┐╳┌┐
# └□□□□□
# ┌□□┘┌□
# └□□┐□□
# ┌□□□□□
# └─┘╳└┘

# Part 2
# ┌─┐╳┌┐
# └┐│┌┘│
# ┌┘└┘┌┘
# └┐┌┐└┐
# ┌┘│└┐│
# └─┘╳└┘
