import copy
from dataclasses import dataclass

from advent import get_input_file

SYMBOLS = {
    ".": "·",
    "#": "╳",
    "J": "┘",
    "|": "│",
    "L": "└",
    "-": "─",
    "7": "┐",
    "F": "┌",
}
REV_SYMBOLS = {y: x for x, y in SYMBOLS.items()}
WALL_SYMBOL = "╳"
EMPTY_SYMBOL = "·"

TOP_BLOCKERS = ("╳", "┘", "└", "─")
LEFT_BLOCKERS = ("╳", "┘", "│", "┐")
BOTTOM_BLOCKERS = ("╳", "┐", "─", "┌")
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
                if cell != EMPTY_SYMBOL:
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

                # check if two edges are connectors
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


def _next_space(symbol, y, x, py, px):
    top = y - 1, x
    left = y, x - 1
    bottom = y + 1, x
    right = y, x + 1

    if symbol == "┘":
        y1, x1 = top
        y2, x2 = left
    elif symbol == "│":
        y1, x1 = top
        y2, x2 = bottom
    elif symbol == "└":
        y1, x1 = top
        y2, x2 = right
    elif symbol == "┐":
        y1, x1 = left
        y2, x2 = bottom
    elif symbol == "─":
        y1, x1 = left
        y2, x2 = right
    elif symbol == "┌":
        y1, x1 = bottom
        y2, x2 = right

    if y1 == py and x1 == px:
        return y2, x2, y, x
    else:
        return y1, x1, y, x


def solve_board_2(board):
    global DEBUG
    DEBUG = True

    board = [[SYMBOLS[x] for x in row] for row in board]

    temp_board = copy.deepcopy(board)

    max_row = len(board) - 1
    max_col = len(board[0]) - 1

    @dataclass
    class Cell:
        symbol_index: int
        x: int
        y: int
        px: int
        py: int
        is_in_board: bool

    def _is_valid_connector(_next_symbol, _prev_symbol, _x, _y):
        if _next_symbol == WALL_SYMBOL:
            return False
        
        _top_is_blocked = _y == 0 or board[_y - 1][_x] in TOP_BLOCKERS
        _left_is_blocked = _x == 0 or board[_y][_x - 1] in LEFT_BLOCKERS
        _bottom_is_blocked = _y == max_row or board[_y + 1][_x] in BOTTOM_BLOCKERS
        _right_is_blocked = _x == max_col or board[_y][_x + 1] in RIGHT_BLOCKERS

        _top_is_connector = _prev_symbol == EMPTY_SYMBOL or _prev_symbol in TOP_CONNECTORS
        _left_is_connector = _prev_symbol == EMPTY_SYMBOL or _prev_symbol in LEFT_CONNECTORS
        _bottom_is_connector = _prev_symbol == EMPTY_SYMBOL or _prev_symbol in BOTTOM_CONNECTORS
        _right_is_connector = _prev_symbol == EMPTY_SYMBOL or _prev_symbol in RIGHT_CONNECTORS

        if _next_symbol == "┘":
            return not _top_is_blocked and not _left_is_blocked and _top_is_connector and _left_is_connector
        elif _next_symbol == "│":
            return not _top_is_blocked and not _bottom_is_blocked and _top_is_connector and _bottom_is_connector
        elif _next_symbol == "└":
            return not _top_is_blocked and not _right_is_blocked and _top_is_connector and _right_is_connector
        elif _next_symbol == "┐":
            return not _left_is_blocked and not _bottom_is_blocked and _left_is_connector and _bottom_is_connector
        elif _next_symbol == "─":
            return not _left_is_blocked and not _right_is_blocked and _left_is_connector and _bottom_is_connector
        elif _next_symbol == "┌":
            return not _bottom_is_blocked and not _right_is_blocked and _bottom_is_connector and _right_is_connector
    
    num_non_walls = sum(cell != WALL_SYMBOL for row in board for cell in row)
    print(num_non_walls)

    symbols = list(REV_SYMBOLS)

    # we always know the top corner
    #         symbol index,       x, y, is already in board
    cells = [Cell(symbols.index("┌"), 0, 0, 1, 0, True)]
    py, px = 0, 0  # previous cell coordinates
    y, x = 0, 1    # next cell coordinates
    symbol = board[y][x]
    symbol_index = symbols.index(symbol)

    print()
    
    while True:
        _print_board(temp_board)

        prev_symbol = board[py][px]
        symbol = board[y][x]
        
        if symbol != EMPTY_SYMBOL:
            cells.append(Cell(symbol, x, y, px, py, True))
            y, x, py, px = _next_space(symbol, y, x, py, px)
            continue

        symbol_pushed = False
        for next_symbol in symbols[symbol_index:]:
            # symbol needs to connect to previous symbol
            if _is_valid_connector(next_symbol, prev_symbol, x, y):
                temp_board[y][x] = next_symbol

                cells.append(Cell(symbols.index(next_symbol), x, y, px, py, False))
                y, x, py, px = _next_space(next_symbol, y, x, py, px)

                symbol_pushed = True

                break
        if symbol_pushed:
            continue

        if len(cells) == num_non_walls:
            break

        cell = cells.pop()
        temp_board[cell.y][cell.x] = EMPTY_SYMBOL
        while cell.is_in_board:
            cell = cells.pop()
            temp_board[cell.y][cell.x] = EMPTY_SYMBOL
        
        symbol_index = cell.symbol_index
        y, x = cell.y, cell.x
        py, px = cell.py, cell.px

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
        
        solved_board = [
            ["F", ".", "#"],
            [".", ".", "."],
            [".", "-", "."],
        ]
        solved_board = solve_board_2(solved_board)
        print(f"Part 1: {calc_print_time(solved_board)}")


# Start
# ···╳··
# ······
# ┌···┌·
# └··┐··
# ······
# ···╳··

# Part 1
# ┌─┐╳┌┐
# └·····
# ┌··┘┌·
# └··┐··
# ┌·····
# └─┘╳└┘

# Part 2
# ┌─┐╳┌┐
# └┐│┌┘│
# ┌┘└┘┌┘
# └┐┌┐└┐
# ┌┘│└┐│
# └─┘╳└┘
