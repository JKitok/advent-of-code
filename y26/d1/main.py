import copy
import math
import os
from collections import Counter


def part1(lines):
    counter = Counter(lines)
    return math.prod(int(k.strip()) for (k, _) in counter.most_common(3))


def part2(lines):
    counter = Counter(lines)
    return math.prod(int(k.strip()) for (k, _) in counter.most_common()[-3:])


if __name__ == "__main__":
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as fp:
        lines = fp.readlines()

    print(f"Part 1: {part1(copy.deepcopy(lines))}")
    print(f"Part 2: {part2(copy.deepcopy(lines))}")
