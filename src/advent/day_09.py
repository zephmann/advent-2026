import copy
import time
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

MOVING_UP = 0
MOVING_LEFT = 1
MOVING_DOWN = 2
MOVING_RIGHT = 3
NEXT_DIRECTION = {
    "┘": {MOVING_DOWN: MOVING_LEFT, MOVING_RIGHT: MOVING_UP},
    "│": {MOVING_UP: MOVING_UP, MOVING_DOWN: MOVING_DOWN},
    "└": {MOVING_LEFT: MOVING_UP, MOVING_DOWN: MOVING_RIGHT},
    "┐": {MOVING_UP: MOVING_LEFT, MOVING_RIGHT: MOVING_DOWN},
    "─": {MOVING_LEFT: MOVING_LEFT, MOVING_RIGHT: MOVING_RIGHT},
    "┌": {MOVING_UP: MOVING_RIGHT, MOVING_LEFT: MOVING_DOWN},
}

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


def solve_board_2(board):
    global DEBUG
    DEBUG = True

    board = [[SYMBOLS[x] for x in row] for row in board]

    max_row = len(board) - 1
    max_col = len(board[0]) - 1

    @dataclass
    class Cell:
        symbol: str
        x: int
        y: int
        symbol_index: int
        is_in_board: bool
        direction: int

        def __repr__(self):
            return f"{self.symbol} {self.y} {self.x} {self.symbol_index} {self.is_in_board} {self.direction}"

    def _is_valid_connector(_ny, _nx, _direction):
        if _direction == MOVING_UP:
            return _ny > 0 and board[_ny - 1][_nx] not in TOP_BLOCKERS
        if _direction == MOVING_LEFT:
            return _nx > 0 and board[_ny][_nx - 1] not in LEFT_BLOCKERS
        if _direction == MOVING_DOWN:
            return _ny < max_col and board[_ny + 1][_nx] not in BOTTOM_BLOCKERS
        return _nx < max_row and board[_ny][_nx + 1] not in RIGHT_BLOCKERS
    
    num_non_walls = sum(cell != WALL_SYMBOL for row in board for cell in row)
    print(num_non_walls)

    symbols = list(REV_SYMBOLS)

    # 0 moving up, 1 moving left, 2 moving down, 3 moving right
    # TOP_CONNECTORS = ("│", "┌", "┐")
    # LEFT_CONNECTORS = ("─", "┌", "└")
    # BOTTOM_CONNECTORS = ("│", "┘", "└")
    # RIGHT_CONNECTORS = ("─", "┘", "┐")
    connectors = [
        list(reversed(TOP_CONNECTORS)),
        list(reversed(LEFT_CONNECTORS)),
        list(reversed(BOTTOM_CONNECTORS)),
        list(reversed(RIGHT_CONNECTORS)),
    ]

    # we always know the top corner
    symbol = "┌"
    y, x = 0, 0
    symbol_index = 0
    is_in_board = True
    direction = MOVING_RIGHT

    cells = [Cell(symbol, x, y, symbol_index, is_in_board, direction)]

    prev_symbol_index = -1

    print()
    
    while True:
        for cell in cells:
            print(cell)
        print()
        _print_board(board)
        time.sleep(0.25)

        cell = cells[-1]

        # get next symbol from x, y, direction
        # moving up 
        if cell.direction == 0:
            ny, nx = cell.y - 1, cell.x
        # moving left
        elif cell.direction == 1:
            ny, nx = cell.y, cell.x - 1
        # moving down
        elif cell.direction == 2:
            ny, nx = cell.y + 1, cell.x
        # moving right
        else:
            ny, nx = cell.y, cell.x + 1

        # we made it back to the start
        # check if we visited the whole board
        if nx == 0 and ny == 0:
            if len(cells) == num_non_walls:
                break

            # pop until we hit the previous space that was empty
            cell = cells.pop()  # current cell is invalid
            if not cell.is_in_board:
                board[cell.y][cell.x] = EMPTY_SYMBOL
            while cells[-1].is_in_board:
                cell = cells.pop()  # cell is in the board
            cell = cells.pop()
            board[cell.y][cell.x] = EMPTY_SYMBOL
            prev_symbol_index = cell.symbol_index

            continue

        next_symbol = board[ny][nx]

        # if next_symbol
        if next_symbol != EMPTY_SYMBOL:
            # assume next direction will be a valid location
            next_direction = NEXT_DIRECTION[next_symbol][cell.direction]
            if not _is_valid_connector(ny, nx, next_direction):
                # pop until we hit the previous space that was empty
                cell = cells.pop()  # current cell is invalid
                if not cell.is_in_board:
                    board[cell.y][cell.x] = EMPTY_SYMBOL
                while cells[-1].is_in_board:
                    cell = cells.pop()  # cell is in the board
                cell = cells.pop()
                board[cell.y][cell.x] = EMPTY_SYMBOL
                prev_symbol_index = cell.symbol_index
            
            else:
                cells.append(Cell(next_symbol, nx, ny, 0, True, next_direction))
                prev_symbol_index = -1
            
            continue

        cell_pushed = False
        next_index = prev_symbol_index + 1
        next_connectors = connectors[cell.direction]
        for next_symbol in next_connectors[next_index:]:
            next_direction = NEXT_DIRECTION[next_symbol][cell.direction]
            # next spot isn't a wall or a blocker
            if not _is_valid_connector(ny, nx, next_direction):
                next_index += 1
                continue

            board[ny][nx] = next_symbol
            cells.append(Cell(next_symbol, nx, ny, next_index, False, next_direction))
            prev_symbol_index = -1
            cell_pushed = True
            break

        if cell_pushed:
            continue

        # we ran out of options
        # pop until we hit the previous space that was empty
        cell = cells.pop()  # current cell is invalid
        if not cell.is_in_board:
            board[cell.y][cell.x] = EMPTY_SYMBOL
        while cells[-1].is_in_board:
            cell = cells.pop()  # cell is in the board
        cell = cells.pop()
        board[cell.y][cell.x] = EMPTY_SYMBOL
        prev_symbol_index = cell.symbol_index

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
        
        # solved_board = [
        #     ["F", ".", "#"],
        #     [".", ".", "."],
        #     [".", "-", "."],
        # ]
        # solved_board = [
        #     ["F", "7", "#"],
        #     ["|", "L", "7"],
        #     ["L", "-", "J"],
        # ]
        solved_board = [
            ["F", "-", "7", "#", "F", "7"],
            ["L", ".", ".", ".", ".", "."],
            ["F", ".", ".", "J", "F", "."],
            ["L", ".", ".", "7", ".", "."],
            ["F", ".", ".", ".", ".", "."],
            ["L", "-", "J", "#", "L", "J"],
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
