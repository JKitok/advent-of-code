import os
import copy
import itertools
import functools


def part1(lines):
    values = []
    for line in lines:
        values.append(tuple(map(int, line.split(","))))

    distances = []
    for v1, v2 in itertools.combinations(values, 2):
        dsquared = (v1[0] - v2[0]) ** 2 + (v1[1] - v2[1]) ** 2 + (v1[2] - v2[2]) ** 2
        distances.append((v1, v2, dsquared))

    distances = sorted(distances, key=lambda x: x[2])
    groups = set()
    for v1, v2, _ in distances[:1000]:
        try:
            grp1 = next(g for g in groups if (v1 in g))
            if v2 in grp1:
                # Already connected, don't need to handle anymore
                continue
        except StopIteration:
            grp1 = frozenset([v1])
            groups.add(grp1)
        try:
            grp2 = next(g for g in groups if (v2 in g))
        except StopIteration:
            grp2 = frozenset([v2])
            groups.add(grp2)
        groups.remove(grp1)
        groups.remove(grp2)
        groups.add(functools.reduce(frozenset.union, [grp1, grp2]))

    lengths = sorted((len(g) for g in groups), reverse=True)
    return lengths[0] * lengths[1] * lengths[2]


def part2(lines):
    pass


if __name__ == "__main__":
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as fp:
        lines = fp.readlines()
    lines = [v.rstrip("\n") for v in lines]
    print(f"Part 1: {part1(copy.deepcopy(lines))}")
    print(f"Part 2: {part2(copy.deepcopy(lines))}")
