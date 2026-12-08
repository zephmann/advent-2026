import pytest

from advent import get_input_file


def num_tree_squares(tree_map: tuple[str]) -> int:
    """Count the number of tree squares in the provided map."""
    num_rows = len(tree_map)
    num_cols = len(tree_map[0])

    count = 0
    for y, row in enumerate(tree_map):
        for x, tile in enumerate(row):
            if tile != "#":
                continue
            offset = 1
            while ((y + offset) < num_rows) and ((x + offset) < num_cols):
                if (
                    tree_map[y][x + offset] == "#"  # noqa
                    and tree_map[y + offset][x] == "#"
                    and tree_map[y + offset][x + offset] == "#"
                ):
                    count += 1
                offset += 1

    return count


@pytest.mark.parametrize(
    "tree_map,expected",
    [
        (["#...#", ".....", ".....", ".....", "#...#"], 1),
        ([".#..#", ".....", ".....", ".#..#", "....."], 1),
        ([".....", ".....", ".##..", ".##..", "....."], 1),
        (["#.###", ".##.#", "##.##", ".#.#.", ".##.#"], 1),
        (["#..#", ".##.", ".##.", "#..#"], 2),
        (["#...#", ".....", "..#.#", ".....", "#.#.#"], 2),
        (
            [
                "#...#..",
                ".......",
                "..#...#",
                ".......",
                "#...#..",
                ".......",
                "..#...#",
            ],
            2,
        ),
        ([".##..", ".##.#", ".....", "#.##.", "..##."], 2),
        (["#.#.#", ".....", "#.#.#", ".....", "#.#.#"], 5),
        (["#####", "#####", "#####", "#####", "#####"], 30),
    ],
)
def test_num_tree_squares(tree_map, expected):
    assert num_tree_squares(tree_map) == expected


def num_rotated_tree_squares(tree_map: tuple[str]) -> int:
    """Count the number of tree squares, including rotated squares, in the provided map."""

    rotations = (
        ((1, 0), (0, 1)),
        ((0, -1), (1, 0)),
        ((-1, 0), (0, -1)),
    )

    num_rows = len(tree_map)
    num_cols = len(tree_map[0])

    count = 0
    for y, row in enumerate(tree_map):
        for x, tile in enumerate(row):
            if tile != "#":
                continue

            offset_y = 0
            while (y + offset_y) < num_rows:
                offset_x = 1
                while (x + offset_x) < num_cols:
                    temp_x = x
                    temp_y = y

                    for rot_x, rot_y in rotations:
                        temp_x += rot_x[0] * offset_x + rot_x[1] * offset_y
                        temp_y += rot_y[0] * offset_x + rot_y[1] * offset_y
                        if (
                            temp_x < 0
                            or temp_x >= num_rows
                            or temp_y < 0
                            or temp_y >= num_cols
                            or tree_map[temp_y][temp_x] != "#"
                        ):
                            break
                    else:
                        count += 1

                    # # 90
                    # temp_x += offset_x
                    # temp_y += offset_y
                    # try:
                    #     tile = tree_map[temp_y][temp_x]
                    # except IndexError:
                    #     tile = "."
                    # if tile != "#":
                    #     offset_x += 1
                    #     continue

                    # # 180
                    # temp_x -= offset_y
                    # temp_y += offset_x
                    # try:
                    #     tile = tree_map[temp_y][temp_x]
                    # except IndexError:
                    #     tile = "."
                    # if tile != "#":
                    #     offset_x += 1
                    #     continue

                    # # 270
                    # temp_x -= offset_x
                    # temp_y -= offset_y
                    # try:
                    #     tile = tree_map[temp_y][temp_x]
                    # except IndexError:
                    #     tile = "."
                    # if tile != "#":
                    #     offset_x += 1
                    #     continue

                    offset_x += 1

                offset_y += 1

    return count


@pytest.mark.parametrize(
    "tree_map,expected",
    [
        (["#...#", ".....", ".....", ".....", "#...#"], 1),
        ([".#...", "....#", ".....", "#....", "...#."], 1),
        (["..#..", ".....", "#...#", ".....", "..#.."], 1),
        (
            [
                "....#..",
                ".......",
                "#......",
                ".......",
                "......#",
                ".......",
                "..#....",
            ],
            1,
        ),
        (
            [
                "#..#..#",
                ".......",
                ".......",
                "#..#..#",
                ".......",
                ".......",
                "#..#..#",
            ],
            6,
        ),
        (
            [
                "..#....",
                "....#..",
                ".#....#",
                "...#...",
                "#....#.",
                "..#....",
                "....#..",
            ],
            6,
        ),
        (["#.###", ".##.#", "##.##", ".#.#.", ".##.#"], 5),
        (
            [
                "#######",
                "#######",
                "#######",
                "#######",
                "#######",
                "#######",
                "#######",
            ],
            196,
        ),
    ],
)
def test_num_rotated_tree_squares(tree_map, expected):
    assert num_rotated_tree_squares(tree_map) == expected


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        tree_map = f.read().splitlines()
        print(f"Part 1: {num_tree_squares(tree_map)}")
        print(f"Part 2: {num_rotated_tree_squares(tree_map)}")
