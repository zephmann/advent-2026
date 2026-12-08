import pytest

from advent import get_input_file


def calc_barcode_pattern_length(barcode: str) -> int:
    """Find the shortest repeating pattern in the given barcode."""
    barcode = [x if x != "?" else None for x in barcode]
    len_barcode = len(barcode)

    for len_pattern in range(1, len_barcode):
        pattern = barcode[:len_pattern]

        for j in range(len_barcode):
            pattern_letter = pattern[j % len_pattern]
            barcode_letter = barcode[j]
            if pattern_letter and barcode_letter:
                if pattern_letter != barcode_letter:
                    break
            else:
                pattern[j % len_pattern] = pattern_letter or barcode_letter
        else:
            return len_pattern

    return len_barcode


@pytest.mark.parametrize(
    "barcode,expected",
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
        ("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16),
    ]
)
def test_calc_barcode_pattern_length(barcode, expected):
    assert calc_barcode_pattern_length(barcode) == expected


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        barcodes = f.read().splitlines()

        # part 1
        count = 0
        for barcode in barcodes:
            count += calc_barcode_pattern_length(barcode)
        print(f"Part 1: {count}")

        barcode = "".join(barcodes)
        print(f"Part 2: {calc_barcode_pattern_length(barcode)}")
