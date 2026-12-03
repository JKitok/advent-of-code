import os
from collections import Counter


def part1(pattern, program):
    distance = 0
    N = len(pattern)
    for next_ in program:
        idx = pattern.index(next_)
        if idx == 0:
            distance += N
        else:
            distance += idx
            pattern = pattern[idx:] + pattern[:idx]
    return distance


def part2(pattern, program):
    distance = 0
    N = len(pattern)
    counter = dict(Counter(program))
    current = pattern[0]
    while True:
        if current in counter:
            distance += counter[current] * N
            del counter[current]
        if not counter:
            return distance
        else:
            for i in reversed(range(N)):
                if pattern[i] in counter:
                    current = pattern[i]
                    distance += i
                    pattern = pattern[i:] + pattern[:i]
                    counter[current] -= 1
                    break


if __name__ == "__main__":
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as fp:
        line = fp.readlines()[0]

    print(f"Part 1: {part1('roygbv', line)}")
    print(f"Part 2: {part2('roygbv', line)}")
