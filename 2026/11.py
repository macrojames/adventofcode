#!/usr/bin/env python3
import time
import os.path
from turtle import distance
from util import read_input_lines
import colorama
import re

colorama.init()
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], True)


def calc(acc: int, line):
    if match := re.match(r"acc = (-?\d+) - acc.*", line):
        n = int(match[1])
        fn = lambda acc: n - acc
    elif match := re.match(r"acc = acc \+ (-?\d+).*", line):
        n = int(match[1])
        fn = lambda acc: n + acc

    cond = True
    if match := re.match(r".*if acc ([<>]) (-?\d+)", line):
        if match[1]:
            cond = acc.__gt__(int(match[2])) if match[1] == ">" else acc.__lt__(int(match[2]))

    if cond:
        return fn(acc)
    return acc


def part1(data, acc=2026):
    for l in data:
        acc = calc(acc, l)
        print(f"{l} -> {acc}")
    return acc


def part2(data, acc=2026):
    for line in reversed(data):
        if match := re.match(r"acc = (-?\d+) - acc.*", line):
            # acc = n - acc_before
            # acc_before = n - acc
            n = int(match[1])
            fn = lambda acc: n - acc
        elif match := re.match(r"acc = acc \+ (-?\d+).*", line):
            # acc = n + acc_before
            # acc_before = acc - n
            n = int(match[1])
            fn = lambda acc: acc - n

        cond = True
        if match := re.match(r".*if acc ([<>]) (-?\d+)", line):
            if match[1]:
                cond = acc.__gt__(int(match[2])) if match[1] == ">" else acc.__lt__(int(match[2]))
        ...
        raise NotImplementedError

    return []


print(f"{colorama.Fore.RED}Testcases:")
data = testcases

assert part1(data) == 3545

assert sorted(part2(data)) == [
    412,
    415,
    416,
    421,
    422,
    423,
    424,
    429,
    430,
    433,
    438,
    441,
    442,
    447,
    448,
    449,
    450,
    455,
    456,
    459,
    460,
    463,
    464,
    469,
    470,
    471,
    472,
    477,
    478,
    481,
    486,
    489,
    490,
    495,
    496,
    497,
    498,
    503,
    504,
    507,
]

print(f"{colorama.Fore.GREEN}✅ successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = inputs

print("Part 1: ", part1(data))
print("Part 2: ", len(part2(data)))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")
