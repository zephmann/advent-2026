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
                "1-2,6", "2-3,7", "3-4,8", "4-5,9", "5-10", "6-7,11", "7-8,12", "8-9,13", "9-10,14", "10-15",
                "11-12,16", "12-13,17", "13-14,18", "14-15,19", "15-20", "16-17,21", "17-18,22", "18-19,23",
                "19-20,24", "20-25", "21-22", "22-23", "23-24", "24-25",
            ],
            "13"
        ),
    ]
)
def test_calc_microwave_sum_part_1(instructions, expected):
    assert find_lighting_center(instructions) == expected


def find_light_coords(instructions, light_id):
    connections = {}
    for instruction in instructions:
        base, ends = instruction.split("-")
        for end in ends.split(","):
            connections.setdefault(base, set()).add(end)
            connections.setdefault(end, set()).add(base)

    # find all points exactly `corner_to_center_length` away
    points = [("1", 0)]
    dists_from_1 = {}
    while points:
        base, cur_dist = points.pop(0)
        
        prev_dist = dists_from_1.get(base)
        if prev_dist is not None and cur_dist >= prev_dist:
            continue
        
        dists_from_1[base] = cur_dist
        
        for end in connections[base]:
            points.append((end, cur_dist + 1))    

    points = [("2", 0)]
    dists_from_2 = {}
    while points:
        base, cur_dist = points.pop(0)
        
        prev_dist = dists_from_2.get(base)
        if prev_dist is not None and cur_dist >= prev_dist:
            continue
        
        dists_from_2[base] = cur_dist
        
        for end in connections[base]:
            points.append((end, cur_dist + 1)) 

    points = [("3", 0)]
    dists_from_3 = {}
    while points:
        base, cur_dist = points.pop(0)
        
        prev_dist = dists_from_3.get(base)
        if prev_dist is not None and cur_dist >= prev_dist:
            continue
        
        dists_from_3[base] = cur_dist
        
        for end in connections[base]:
            points.append((end, cur_dist + 1)) 

    dist_1 = dists_from_1[light_id]
    # x1, y1 = 11, 20
    x1, y1 = 47, 30
    coords_1 = set()
    for dx in range(dist_1 + 1):
        dy = dist_1 - dx
        coords_1.add((x1 + dx, y1 + dy))
        coords_1.add((x1 - dx, y1 + dy))
        coords_1.add((x1 + dx, y1 - dy))
        coords_1.add((x1 - dx, y1 - dy))
    
    dist_2 = dists_from_2[light_id]
    # x2, y2 = 10, 22
    x2, y2 = 29, 59
    coords_2 = set()
    for dx in range(dist_2 + 1):
        dy = dist_2 - dx
        coords_2.add((x2 + dx, y2 + dy))
        coords_2.add((x2 - dx, y2 + dy))
        coords_2.add((x2 + dx, y2 - dy))
        coords_2.add((x2 - dx, y2 - dy))

    dist_3 = dists_from_3[light_id]
    # x3, y3 = 12, 20
    x3, y3 = 56, 35
    coords_3 = set()
    for dx in range(dist_3 + 1):
        dy = dist_3 - dx
        coords_3.add((x3 + dx, y3 + dy))
        coords_3.add((x3 - dx, y3 + dy))
        coords_3.add((x3 + dx, y3 - dy))
        coords_3.add((x3 - dx, y3 - dy))

    coords = coords_1 & coords_2 & coords_3

    for coord in coords:
        print(abs(coord[0] - x1) + abs(coord[1] - y1))
        print(abs(coord[0] - x2) + abs(coord[1] - y2))
        print(abs(coord[0] - x3) + abs(coord[1] - y3))
        print("")

    if len(coords) > 1:
        raise RuntimeError("Failed to find coordinates")

    return coords.pop()



if __name__ == "__main__":
    with open(get_input_file(__file__)) as f:
        instructions = f.read().splitlines()
        # print(f"Part 1: {find_lighting_center(instructions)}")
        # instructions = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
        # print(f"Part 2: {find_light_coords(instructions)}")
        print(f"Part 2: {find_light_coords(instructions, '2026')}")
