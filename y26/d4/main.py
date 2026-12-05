import copy
import itertools
import os


def part1(lines):
    sum_ = 0
    for line in lines:
        N = len(line)
        unique = "".join(v for v in set(line) if v != "?")
        if not unique:
            sum_ += 1
            continue
        possible = ["".join(v) for v in itertools.product(unique, repeat=len(unique))]
        while True:
            found = False
            for instr in possible:
                if all(
                    (a == "?" or a == b) for (a, b) in zip(line, itertools.cycle(instr))
                ):
                    found = True
                    break

            if found:
                sum_ += len(possible[0])
                break
            elif len(possible[0]) == N - 1:
                sum_ += N
                break
            else:
                new_possible = []
                for v in unique:
                    new_possible.extend((v + p) for p in possible)
                possible = new_possible
    return sum_


def check(i, line):
    instr = ["?"] * i
    for seq in itertools.batched(line, i):
        for j in range(min(len(seq), len(instr))):
            if seq[j] != "?":
                if instr[j] == "?":
                    instr[j] = seq[j]
                elif instr[j] == seq[j]:
                    continue
                else:
                    return False
    return True


def part2(lines):
    line = "".join(lines)
    for i in range(1, len(line)):
        if check(i, line):
            return i


if __name__ == "__main__":
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as fp:
        lines = fp.readlines()
        lines = [line.strip() for line in lines]

    print(f"Part 1: {part1(copy.deepcopy(lines))}")
    print(f"Part 2: {part2(copy.deepcopy(lines))}")
