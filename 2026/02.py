#!/usr/bin/env python3
import time
import os.path
from turtle import distance
from util import read_input_lines
import colorama
colorama.init()
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], True)

way='roygbvroygbv'

def part1(data) -> int:
    n = 0
    current = 0
    for step, p in enumerate(data):
        new = way.index(p, current+1)
        distance = new - current
        n += distance
        current = new % 6
    
    return n

def part2(data) -> int:
    program = {c: data.count(c) for c in set(data)}
    n, current = 0, 0
    for i in range(len(data)):
        pool = program.keys()
        pick = next(c for c in way[current+6:current:-1] if c in pool)
        new = way.index(pick, current+1)
        distance = new - current
        n += distance
        current = new % 6
        program[pick] -= 1
        if program[pick] == 0: del program[pick]
    return n


print(f"{colorama.Fore.RED}Testcases:")

assert part1('obbvb') == 16
assert part1('roygbv') == 11
assert part1('vbgyor') == 30
assert part1('vvvvvv') == 35

assert part2('rybryb') == 32
assert part2('vrvbvg') == 33
assert part2('groovyyoyo') == 55
assert part2('roygbvroygbvroygbv') == 103

print(f"{colorama.Fore.RED}✅ successful!")

print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()
data = inputs[0]
print("Part 1: ", part1(data))
print("Part 2: ", part2(data))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")

