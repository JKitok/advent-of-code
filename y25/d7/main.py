import os
from collections import defaultdict


def run(lines):
    beams = defaultdict(int)
    part1_cnt = 0
    for line in lines:
        new_beams = defaultdict(int)
        starts = [i for (i, v) in enumerate(line) if v == "S"]
        for s in starts:
            new_beams[s] += 1

        for idx, cnt in beams.items():
            if line[idx] == ".":
                new_beams[idx] += cnt
            elif line[idx] == "^":
                part1_cnt += 1
                new_beams[idx - 1] += cnt
                new_beams[idx + 1] += cnt
            else:
                raise ValueError
        beams = new_beams

    print(f"Part 1: {part1_cnt}")
    print(f"Part 2: {sum(beams.values())}")


if __name__ == "__main__":
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as fp:
        lines = fp.readlines()
    lines = [v.rstrip("\n") for v in lines]
    run(lines)
