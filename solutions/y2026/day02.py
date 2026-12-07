from collections import Counter
import math

way: str = 'roygbv'
way_distance = {(val_a, val_b): ((-1-i_a + i_b + len(way)) % len(way)) + 1
    for i_a, val_a in enumerate(way)
    for i_b, val_b in enumerate(way)
}

def way_length(way: str) -> int:
    way = 'r' + way
    return sum(way_distance[(way[i], way[i+1])] for i in range(len(way)-1))

def part1(data: str) -> int | None:
    """Solve part 1 for the 2026 day 2 input."""
    return way_length(data)

point_distance = {val: (-1 + i) % len(way) + 1 for i, val in enumerate(way)}
def part2(data: str) -> int | None:
    """Solve part 2 for the 2026 day 2 input."""
    max_way_distance = "".join(sorted(data, key = lambda x: -point_distance[x]))
    # print(max_way_distance)
    return  way_length(max_way_distance)

