import argparse
from importlib import import_module

from aoc.input import get_input


def run(year: int, day: int) -> None:
    module = import_module(f"solutions.y{year}.day{day:02d}")
    data = get_input(year, day)
    print(f"Teil 1: {module.part1(data)}")
    print(f"Teil 2: {module.part2(data)}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run an Advent of Code solution."
    )
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, choices=range(1, 26))
    args = parser.parse_args()
    run(args.year, args.day)


if __name__ == "__main__":
    main()
