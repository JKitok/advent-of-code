import os
import copy
import re
import math


def part1(lines):
    groups = [re.findall(r"(\d+|\*|\+)", v) for v in lines]
    *nums, operators = groups
    sum_ = 0
    for i, op in enumerate(operators):
        start = 0 if op == "+" else 1
        for row in nums:
            if op == "+":
                start += int(row[i])
            elif op == "*":
                start *= int(row[i])
            else:
                raise ValueError
        sum_ += start
    return sum_


def part2(lines):
    M = len(lines[0])
    sum_ = 0
    nums = []
    for i in reversed(range(M)):
        row = "".join(line[i] for line in lines).strip()
        if not row:
            continue
        nums.append(int(row.replace("*", "").replace("+", "")))
        if row.endswith("*"):
            sum_ += math.prod(nums)
            nums = []
        elif row.endswith("+"):
            sum_ += sum(nums)
            nums = []
    return sum_


if __name__ == "__main__":
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as fp:
        lines = fp.readlines()
    lines = [v.rstrip("\n") for v in lines]
    print(f"Part 1: {part1(copy.deepcopy(lines))}")
    print(f"Part 2: {part2(copy.deepcopy(lines))}")
