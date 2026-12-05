#!/usr/bin/env python3
import time
import os.path
from util import read_input_lines
import colorama
colorama.init()
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], True)

def solve(data, depth, start=0):
    solutions = set()
    
    next_results=set([op(start) for op in data])
    new = next_results - solutions
    solutions |= new
    if depth > 1:
        for s in new:
            solutions |= solve(data, depth -1, s) 
    return solutions



def part1(data):
    return sum(solve(data, 3))

def part2(data) :
    return None


print(f"{colorama.Fore.RED}Testcases:")
data = [
    lambda x: int(str(x) + "9"),
    lambda x: x*9,
    lambda x: x//2,
    lambda x: int(str(x).replace("1", "9")),
    lambda x: int(oct(x)[2:]),
    lambda x: x//10
 ]

assert part1(data) == 4268

assert part2(data) == None

print(f"{colorama.Fore.GREEN}✅ successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = [
    lambda x: int(str(x) + "4"),
    lambda x: x*9,
    lambda x: int(str(x) + "6"),
    lambda x: x//2,
    lambda x: int(str(x).replace("1", "9")),
    lambda x: x*7,
    lambda x: int(str(x).replace("0", "9")),
    lambda x: int(oct(x)[2:]),
    lambda x: x//10
 ]

print("Part 1: ", part1(data))
print("Part 2: ", part2(data))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")

