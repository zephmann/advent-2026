import copy
import math

import pytest

from advent import get_input_file


def find_lighting_center(instructions: list[str]) -> int:
    """Find the center index for the given light instructions."""

    connections = {}
    for instruction in instructions:
        base, ends = instruction.split("-")
        for end in ends.split(","):
            connections.setdefault(base, set()).add(end)
            connections.setdefault(end, set()).add(base)

    side_length = math.sqrt(len(connections))
    corner_to_center_length = side_length - 1

    # check each space, find distance to closest corner
    diag_points = None
    for base, ends in connections.items():
        if len(ends) != 2:
            continue

        # find all points exactly `corner_to_center_length` away
        points = [(base, 0)]
        dists_from_corner = {}
        while points:
            base, cur_dist = points.pop(0)
            if cur_dist > corner_to_center_length:
                continue

            prev_dist = dists_from_corner.get(base)
            if prev_dist is not None and cur_dist >= prev_dist:
                continue

            dists_from_corner[base] = cur_dist

            for end in connections[base]:
                points.append((end, cur_dist + 1))

        cur_diag_points = {
            base
            for base, dist in dists_from_corner.items()
            if dist == corner_to_center_length
        }

        if diag_points is None:
            diag_points = cur_diag_points
        else:
            diag_points.intersection_update(cur_diag_points)
        if len(diag_points) == 1:
            break

    if len(diag_points) > 1:
        raise RuntimeError("Failed to find center")

    return diag_points.pop()


@pytest.mark.parametrize(
    "instructions,expected",
    [
        (["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"], "6"),
        (
            [
                "1-2,6",
                "2-3,7",
                "3-4,8",
                "4-5,9",
                "5-10",
                "6-7,11",
                "7-8,12",
                "8-9,13",
                "9-10,14",
                "10-15",
                "11-12,16",
                "12-13,17",
                "13-14,18",
                "14-15,19",
                "15-20",
                "16-17,21",
                "17-18,22",
                "18-19,23",
                "19-20,24",
                "20-25",
                "21-22",
                "22-23",
                "23-24",
                "24-25",
            ],
            "13",
        ),
    ],
)
def test_calc_microwave_sum_part_1(instructions, expected):
    assert find_lighting_center(instructions) == expected


def find_light_coords(instructions, light_id, real_locations):
    connections = {}
    for instruction in instructions:
        base, ends = instruction.split("-")
        for end in ends.split(","):
            connections.setdefault(base, set()).add(end)
            connections.setdefault(end, set()).add(base)

    # find a corner
    for starting_corner, corner_edges in connections.items():
        if len(corner_edges) == 2:
            break

    # start positioning lights from the corner
    temp_connections = copy.deepcopy(connections)
    del(temp_connections[starting_corner])
    locations = {
        starting_corner: (0, 0),
    }
    rev_locations = {
        (0, 0): starting_corner
    }

    # pick a random edge
    light = next(iter(corner_edges))

    ring = 0
    x, y = ring+1, ring
    dx, dy = 1, 0
    while temp_connections:
        # assign the light's location
        locations[light] = (x, y)
        rev_locations[(x, y)] = light
        
        x += dx
        y += dy

        # remove the light from our copy of connections
        ends = temp_connections[light]
        del(temp_connections[light])

        for end in ends:
            if end in locations:
                continue
            # we've hit a corner
            if len(temp_connections[end]) == 2:
                light = end
                dx, dy = -dy, dx  # rotate
                break
            # we've hit another edge
            if len(temp_connections[end]) == 3:
                light = end
                break
        # whole ring is done
        else:
            # remove visited lights and find next starting corner
            for base, ends in temp_connections.items():
                if all(edge in ends for edge in corner_edges):
                    starting_corner = base
                temp_connections[base] = {
                    end for end in ends if end not in locations
                }

            corner_edges = temp_connections[starting_corner]
            
            for edge in corner_edges:
                for end in connections[edge]:
                    if end in locations and locations[end] == (ring+2, ring):
                        light = edge

            ring += 1
            locations[starting_corner] = (ring, ring)
            del(temp_connections[starting_corner])
            x, y = ring+1, ring
            dx, dy = 1, 0


    for base, location in sorted(locations.items(), key=lambda x: int(x[0])):
        print(base, location)

    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, x),
        lambda x, y: (-y, x),
        lambda x, y: (y, -x),
        lambda x, y: (-y, -x),
    ]

    for transform in transforms:
        dx, dy = None, None
        for light, real_location in real_locations.items():
            rx, ry = real_location
            x, y = locations[light]
            tx, ty = transform(x, y)
            if dx is None:
                dx = rx - tx
                dy = ry - ty
            elif (rx - tx) != dx or (ry - ty) != dy:
                break
        else:
            break
    else:
        raise RuntimeError("Failed to find transform")

    x, y = locations[light_id]
    tx, ty = transform(x, y)
    return (tx + dx, ty + dy)


def test_find_light_coords():
    instructions = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
    real_locations = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    assert find_light_coords(instructions, "7", real_locations) == (12, 22)
    


if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        instructions = f.read().splitlines()
        # print(f"Part 1: {find_lighting_center(instructions)}")
        # instructions = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
        # instructions = [
        #     "1-2,6",
        #     "2-3,7",
        #     "3-4,8",
        #     "4-5,9",
        #     "5-10",
        #     "6-7,11",
        #     "7-8,12",
        #     "8-9,13",
        #     "9-10,14",
        #     "10-15",
        #     "11-12,16",
        #     "12-13,17",
        #     "13-14,18",
        #     "14-15,19",
        #     "15-20",
        #     "16-17,21",
        #     "17-18,22",
        #     "18-19,23",
        #     "19-20,24",
        #     "20-25",
        #     "21-22",
        #     "22-23",
        #     "23-24",
        #     "24-25",
        # ]
        # real_locations = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
        # print(f"Part 2: {find_light_coords(instructions, "7", real_locations)}")
        real_locations = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
        print(f"Part 2: {find_light_coords(instructions, "2026", real_locations)}")
