import copy
import os

import numpy as np


def part1(array):
    num = 0
    N, M = array.shape
    for i in range(N):
        for j in range(M):
            for corner in range(1, min(N - i, M - j)):
                if (
                    array[i, j]
                    == array[i + corner, j]
                    == array[i, j + corner]
                    == array[i + corner, j + corner]
                    == "#"
                ):
                    num += 1
    return num


def part2(array):
    num = 0
    N, M = array.shape
    for i in range(N):
        for j in range(M):
            for corner in range(1, min(N - i, M - j)):
                for rot_num in range(corner):
                    if (
                        array[i + rot_num, j]
                        == array[i + corner, j + rot_num]
                        == array[i, j + corner - rot_num]
                        == array[i + corner - rot_num, j + corner]
                        == "#"
                    ):
                        num += 1
    return num


if __name__ == "__main__":
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as fp:
        lines = fp.readlines()
    grid = np.array([list(line.strip()) for line in lines])

    print(f"Part 1: {part1(copy.deepcopy(grid))}")
    print(f"Part 2: {part2(copy.deepcopy(grid))}")
