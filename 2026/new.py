#!/usr/bin/env python3
import time
import os.path
from turtle import distance
from util import read_input_lines
import colorama
colorama.init()
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], True)

def part1(data):
    return None

def part2(data) :
    return None


print(f"{colorama.Fore.RED}Testcases:")
data = testcases

assert part1(data) == None

assert part2(data) == None

print(f"{colorama.Fore.GREEN}✅ successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = inputs

print("Part 1: ", part1(data))
print("Part 2: ", part2(data))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")

