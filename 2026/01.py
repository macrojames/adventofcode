#!/usr/bin/env python3
from math import prod
import time
import os.path
from util import read_input_lines
import colorama

colorama.init()
start_timer = time.time()
SAMPLE = os.environ.get("SAMPLE", "True") == "True"
DEBUG = True
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], SAMPLE)
if SAMPLE:
    print(colorama.Fore.RED + "SAMPLE MODE")
else:
    print(colorama.Fore.GREEN + "SOLUTION MODE")


def part1():
    storage = {}
    for num in map(int, inputs):
        try:
            storage[num] += 1
        except KeyError:
            storage[num] = 1
    return prod([_[0] for _ in sorted(storage.items(), key=lambda k: -k[1])[:3]])


def part2():
    storage = {}
    for num in map(int, inputs):
        try:
            storage[num] += 1
        except KeyError:
            storage[num] = 1
    return prod([_[0] for _ in sorted(storage.items(), key=lambda k: k[1])[:3]])


print("Part 1: ", part1())
print("Part 2: ", part2())

print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")
