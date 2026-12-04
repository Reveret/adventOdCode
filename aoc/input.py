from aocd import get_data


def get_input(year: int, day: int) -> str:
    """Return the authenticated, cached Advent of Code input."""
    return get_data(year=year, day=day)
