#!/usr/bin/env python3
import time
import os.path
from turtle import distance
from util import read_input_lines
import colorama
import math

colorama.init()
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], True)


def generate_string(seed, steps):
    s = seed
    for i in range(steps):
        s += s[i : i + i + 1][::-1]
    return s


def solve(seed, start, length):
    # Wieviele Schritte, Gauß umkehren? (n*(n-1))/2 = start+length -> pq

    end = start + length
    affix_index = max(0, start - len(seed))
    affix_end = max(0, end - len(seed))

    parts = []
    if start < len(seed):
        parts.append(seed[start : min(end, len(seed))])  # overflow test.

    # Wie weit
    steps_min = (math.isqrt(8 * affix_index + 1) - 1) // 2
    k = (math.isqrt(8 * affix_end + 1) - 1) // 2
    steps_max = k if k * (k + 1) // 2 == affix_end else k + 1

    # Ähnlich ../2023/05.py überlappende Ranges
    for i in range(steps_min, steps_max):
        block_start = len(seed) + i * (i + 1) // 2
        block_end = block_start + i + 1
        a = max(start, block_start)  # start ist relvant wenn wir angekommen sind.
        b = min(end, block_end)
        if a >= b:
            continue
        l = a - block_start  # links
        r = b - block_start - 1  # rechts

        parts.append(solve(seed, 2 * i - r, r - l + 1)[::-1])

    return "".join(parts)


def part1(seed, start, length):
    return solve(seed, start - 1, length)


def part2(seed, start, length):
    return solve(seed, 100000000000000 + start - 1, length)


print(f"{colorama.Fore.RED}Testcases:")
data = testcases
seed, start, length = data[0].split(" ")[-1], int(data[1].split(" ")[-1]), int(data[2].split(" ")[-1])
assert part1(seed, 6, 1) == "a"
assert part1(seed, 11, 4) == "ccae"
assert part1(seed, start, length) == "dceacbed"

assert part2(seed, start, length) == "edebcaac"

print(f"{colorama.Fore.GREEN}✅ successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = inputs
seed, start, length = data[0].split(" ")[-1], int(data[1].split(" ")[-1]), int(data[2].split(" ")[-1])
print("Part 1: ", part1(seed, start, length))
print("Part 2: ", part2(seed, start, length))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")
