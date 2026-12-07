from collections import defaultdict

import pytest

from advent import get_input_file


def product_from_common(nums: tuple[int], most_common: bool = True) -> int:
    """Find 3 most common numbers and return their product."""
    counts = defaultdict(lambda: 0)
    for n in nums:
        counts[n] += 1

    coefficient = -1 if most_common else 1
    product = 1
    for n, _ in sorted(counts.items(), key=lambda x: x[1] * coefficient)[:3]:
        product *= n

    return product


@pytest.mark.parametrize("most_common,expected", ((True, 186276), (False, 193050)))
def test_product_from_most_common(most_common, expected):
    nums = (
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    )
    assert product_from_common(nums, most_common) == expected


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        nums = list(map(int, f.readlines()))
        print(f"Part 1: {product_from_common(nums, most_common=True)}")
        print(f"Part 2: {product_from_common(nums, most_common=False)}")
