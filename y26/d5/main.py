import copy
import itertools
import os
from queue import Queue


def press(num, btn):
    if "*" in btn:
        num *= int(btn.replace("*", ""))
    elif "/" in btn:
        num = num // int(btn.replace("/", ""))
    elif "->" in btn:
        orig, repl = btn.split("->")
        num = int(str(num).replace(orig, repl))
    elif btn == "oct":
        num = int(oct(num)[2:])
    elif btn == "bksp":
        num = num // 10
    else:
        num = num * 10 + int(btn)
    return num


def part1(operations):
    numbers = set()
    for buttons in itertools.product(operations, repeat=3):
        num = 0
        for btn in buttons:
            num = press(num, btn)
        numbers.add(num)
    return sum(numbers)


def part2(operations):
    numbers = set()
    q = Queue()
    q.put(0)
    while not q.empty():
        num = q.get()
        if num in numbers:
            continue
        for op in operations:
            new_num = press(num, op)
            if new_num < 10000:
                q.put(new_num)
        numbers.add(num)
    return sum(numbers)


if __name__ == "__main__":
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as fp:
        lines = fp.readlines()

    operations = [v.replace("[", "").replace("]", "") for v in lines[0].split(" ")]

    print(f"Part 1: {part1(copy.deepcopy(operations))}")
    print(f"Part 2: {part2(copy.deepcopy(operations))}")
