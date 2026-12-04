#!/usr/bin/env python3
import time
import os.path
from turtle import distance
from util import read_input_lines
from itertools import product
import colorama
import re

colorama.init()
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], True)


def expand(pattern, chars=set()):
    for combo in product(chars, repeat=pattern.count("?")):
        it = iter(combo)
        yield "".join(next(it) if c == "?" else c for c in pattern)


def check_match(s, match):
    if re.match("^" + s.replace("?", "."), match * 9):
        return len(match)
    return 0


def solve(s) -> int:
    pool = set(s) - {"?"}
    if len(pool) <= 1:
        return 1
    left = next(i for i, c in enumerate(s) if c != "#")
    right = next(len(s) - i for i, c in enumerate(reversed(s)) if c != "?")
    for l in range(
        len(pool), right - left + 1
    ):  # minimal: anzahl unterschiedlicher Zeichen. Maximal: spanne zwischen erstem und letzten Zeichen
        part = s[left : left + l]
        for combo in expand(part, pool):
            if (lm := check_match(s, combo)) > 0:
                return lm
    raise RuntimeError


def part1(data):
    return sum(solve(_) for _ in data)


def part2(data):
    for l in range(2, len(data)):
        blocks = [data[0 + i : l + i] for i in range(0, len(data), l)]
        for _ in range(l):
            try:
                col = set([b[_] for b in blocks]) - {"?"}
            except IndexError:
                print("Len", l, "maybe success on column", _, col)
                return l
            if len(col) > 1:
                print("Len", l, "failed on column", _, col)
                break
        else:
            print("Len", l, "success on column", _, col)
            return l


print(f"{colorama.Fore.RED}Testcases:")
data = testcases

assert solve(data[0]) == 3
assert solve(data[1]) == 2
assert solve(data[2]) == 5
assert solve(data[3]) == 4
assert solve(data[4]) == 1
assert solve(data[5]) == 1
assert part1(data) == 16

assert part2("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r") == 16  # 512 < solution <

print(f"{colorama.Fore.GREEN}✅ successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = inputs

print("Part 1: ", part1(data))
print("Part 2: ", part2("".join(data)))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")
