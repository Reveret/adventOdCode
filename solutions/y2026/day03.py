from collections import Counter
import math
import numpy as np

"""

"""
def trees(data: str) -> tuple[list, set]:
    # print(f"Data: {data}")
    data = data.strip().replace('\n', '').replace(' ', '')
    # print(f"Data: {data}")
    dim = int(math.sqrt(len(data)))
    # print(f"Dim: {dim}")
    rows = [list() for x in range(int(dim))]
    colums = [set() for x in range(int(dim))]

    for i, x in enumerate(data):
        if x == '#':
            rows[i // dim].append(i % int(dim))
            colums[i % dim].add(i // int(dim))

    return rows, colums

def part1(data: str) -> int | None:
    """Solve part 1 for the 2026 day 3 input."""

    rows, colums = trees(data)
    # print(f"Rows: {rows}, Colums: {colums}")

    count = 0
    for i_row in range(len(rows)):
        for i_a, a in enumerate(rows[i_row][:-1]):
            for i_b, b in enumerate(rows[i_row][i_a+1:]):
                rowDistance = b - a
                exist_in_col_a = (i_row + rowDistance) in colums[a]
                exist_in_col_b = (i_row + rowDistance) in colums[b]
                if exist_in_col_a and exist_in_col_b:
                    count += 1

    return count


def i_to_coord(i: int, dim: int) -> np.ndarray:
    return np.array([i % dim, i // dim])

def coord_to_i(x: int, y: int, dim: int) -> int:
    return y * dim + x

def part2(data: str) -> int | None:
    """Solve part 2 for the 2026 day 3 input."""

    data = data.strip().replace('\n', '').replace(' ', '')
    dim = int(math.sqrt(len(data)))
    # print(f"Dim: {dim}")

    count = 0
    for i1, a in enumerate(data):
        if a == '#':
            a = i_to_coord(i1, dim)

            # search for the next trees
            for i2, b in enumerate(data[i1+1:]):
                if b == '#':    # Next Tree

                    b = i_to_coord(i2 + i1 + 1, dim)
                    AB = b-a    # Vector from A to B

                    c = np.array([a[0] - AB[1], a[1] + AB[0]])  # Point c
                    d = c + AB  # Point d
                    # print(f"Tree 1: ({a}), Tree 2: ({b}), Tree 3: ({c}), Tree 4: ({d})")

                    check_tree_c = 0 <= c[0] < dim and 0 <= c[1] < dim and data[coord_to_i(c[0], c[1], dim)] == '#'
                    check_tree_d = 0 <= d[0] < dim and 0 <= d[1] < dim and data[coord_to_i(d[0], d[1], dim)] == '#'

                    if check_tree_c and check_tree_d:
                        # print(f"Tree 1: ({a}), Tree 2: ({b}), Tree 3: ({c}), Tree 4: ({d})")
                        count += 1

    return count // 2  # Each square is counted twice
