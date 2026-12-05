#!/usr/bin/env python3
import time
import os.path
from util import read_input_lines
import colorama
import sys

colorama.init()
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], True)

visited = set()


def solve(data, depth, start=0, unlimited=False):
    solutions = set()
    if unlimited and start in visited:
        return solutions
    visited.add(start)
    next_set = set()
    for result in [op(start) for op in data]:
        if result <= 9999:
            next_set.add(result)
    solutions |= next_set
    if unlimited or depth > 1:
        for s in next_set:
            solutions |= solve(data, depth - 1, s, unlimited=unlimited)
    return solutions


def part1(data):
    global visited
    visited = set()
    return sum(solve(data, 3))


def part2(data):
    global visited
    visited = set()
    sys.setrecursionlimit(10000)
    return sum(solve(data, 3, unlimited=True))


print(f"{colorama.Fore.RED}Testcases:")
data = [
    lambda x: int(str(x) + "9"),
    lambda x: x * 9,
    lambda x: x // 2,
    lambda x: int(str(x).replace("1", "9")),
    lambda x: int(oct(x)[2:]),
    lambda x: x // 10,
]

assert part1(data) == 4268
print(f"{colorama.Fore.GREEN}✅ P1 successful!")

assert part2(data) == 35332647
print(f"{colorama.Fore.GREEN}✅ P2 successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = [
    lambda x: int(str(x) + "4"),
    lambda x: x * 9,
    lambda x: int(str(x) + "6"),
    lambda x: x // 2,
    lambda x: int(str(x).replace("1", "9")),
    lambda x: x * 7,
    lambda x: int(str(x).replace("0", "9")),
    lambda x: int(oct(x)[2:]),
    lambda x: x // 10,
]

print("Part 1: ", part1(data))
print("Part 2: ", part2(data))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")
