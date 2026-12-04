from collections import Counter
import math

def _frequencies_desc(data: str) -> list[int]:
    return Counter([int(line) for line in data.splitlines() if line.strip()]).most_common()

def part1(data: str) -> int | None:
    """Solve part 1 for the 2026 day 1 input."""
    most_3_common = [int(x[0]) for x in _frequencies_desc(data)[:3]]
    print(f"Most 3 commons: {most_3_common}")
    return math.prod(most_3_common) if most_3_common else None

def part2(data: str) -> int | None:
    """Solve part 2 for the 2026 day 1 input."""
    least_3_common = [int(x[0]) for x in _frequencies_desc(data)[-3:]]
    print(f"Least 3 commons: {least_3_common}")
    return math.prod(least_3_common) if least_3_common else None
