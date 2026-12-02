#!/usr/bin/env python3
import time
import os.path
from turtle import distance
from util import read_input_lines
import colorama
colorama.init()
start_timer = time.time()
SAMPLE = os.environ.get("SAMPLE", "True") == "True"
DEBUG = True
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], SAMPLE)
if SAMPLE: print(colorama.Fore.RED + "SAMPLE MODE")
else: print(colorama.Fore.GREEN + "SOLUTION MODE")
way= 'roygbvroygbv'

def part1() -> int:
    program = inputs[0]
    n = 0
    current = 0
    for step, p in enumerate(program):
        new = way.index(p, current+1)
        distance = new - current
        n += distance
        current = new % 6
    
    return n

def part2() -> int:
    program = {c: inputs[0].count(c) for c in set(inputs[0])}
    n, current = 0, 0
    for i in range(len(inputs[0])):
        pool = program.keys()
        pick = next(c for c in way[current+6:current:-1] if c in pool)
        new = way.index(pick, current+1)
        distance = new - current
        n += distance
        current = new % 6
        program[pick] -= 1
        if program[pick] == 0: del program[pick]
    return n

print("Part 1: ", part1())
print("Part 2: ", part2())

print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")

