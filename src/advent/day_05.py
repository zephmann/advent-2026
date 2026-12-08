from itertools import product

import pytest

from advent import get_input_file


def _apply_button_press(button, x):
    # [9]
    if button.isdigit():
        x = int(str(x) + str(button))
    # [*9]
    elif button.startswith("*"):
        x = x * int(button[-1])
    # [/9]
    elif button.startswith("/"):
        x = x // int(button[-1])
    # [1->9]
    elif "->" in button:
        x = int(str(x).replace(button[0], button[-1]))
    # [oct]
    elif button == "oct":
        x = int(oct(x)[2:])
    # [bksp]
    else:
        x = int(str(x)[:-1] or 0)

    return x


def calc_microwave_sum_part_1(buttons: str) -> int:
    """
    Calculate sum of microwave digits for given set of buttons,
    limited to combinations of no more than 3 buttons.
    
    """
    # remove brackets
    buttons = buttons[1:-1].split("] [")

    max_perm_length = 3

    nums = set()
    for i in range(max_perm_length):
        for perm in product(buttons, repeat=i+1):
            x = 0
            for button in perm:
                x = _apply_button_press(button, x)
            nums.add(x)
    
    return sum(nums)


def test_calc_microwave_sum_part_1():
    buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert calc_microwave_sum_part_1(buttons) == 4268


def calc_microwave_sum_part_2(buttons: str) -> int:
    """
    Calculate sum of microwave digits for given set of buttons,
    with unlimited length combinations.
    
    """
    # remove brackets
    buttons = buttons[1:-1].split("] [")

    max_num_digits = 4

    nums_to_check = {0}
    nums_seen = set()
    while nums_to_check:
        x = nums_to_check.pop()

        if x in nums_seen or len(str(x)) > max_num_digits:
            continue
        nums_seen.add(x)

        for button in buttons:
            nums_to_check.add(_apply_button_press(button, x))
    
    return sum(nums_seen)


def test_calc_microwave_sum_part_2():
    buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert calc_microwave_sum_part_2(buttons) == 35332647


def test_calc_microwave_sum_part_2_max_digits():
    buttons = "[4096] [*2]"
    assert calc_microwave_sum_part_2(buttons) == 12288


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        buttons = f.read()
        print(f"Part 1: {calc_microwave_sum_part_1(buttons)}")
        print(f"Part 2: {calc_microwave_sum_part_2(buttons)}")
