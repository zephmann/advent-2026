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
                    tree_map[y][x + offset] == "#"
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


# def num_rotated_tree_squares(tree_map):
#     """Count the number of tree squares, including rotated squares, in the provided map."""


# @pytest.mark.parametrize(
#     "tree_map,expected", [([".#...", "....#", ".....", "#....", "...#."], 1)]
# )
# def test_num_rotated_tree_squares(tree_map, expected):
#     assert num_rotated_tree_squares(tree_map) == expected


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        tree_map = f.readlines()
        print(f"Part 1: {num_tree_squares(tree_map)}")
        # print(f"Part 2: {num_rotated_tree_squares(tree_map)}")
