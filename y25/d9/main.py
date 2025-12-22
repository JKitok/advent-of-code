import os
from itertools import combinations


def part1(coordinates):
    max_ = 0
    for c1, c2 in combinations(coordinates, 2):
        max_ = max((abs(c2[0] - c1[0]) + 1) * (abs(c2[1] - c1[1]) + 1), max_)
    return max_


def part2(coordinates):
    pass


if __name__ == "__main__":
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as fp:
        lines = fp.readlines()
    lines = [v.rstrip("\n") for v in lines]
    coordinates = [tuple(map(int, l.split(","))) for l in lines]
    print(f"Part 1: {part1(coordinates)}")
    print(f"Part 2: {part2(coordinates)}")
