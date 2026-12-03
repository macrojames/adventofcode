#!/usr/bin/env python3
import time
import os.path
from turtle import distance
from util import read_grids, grid_to_set
import colorama

colorama.init()
inputs = read_grids(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_grids(os.path.splitext(os.path.basename(__file__))[0], True)


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def delta(a, b):
    return b[0] - a[0], b[1] - a[1]


def add(a, delta):
    return (a[0] + delta[0], a[1] + delta[1])


def rotate(delta):
    return (delta[1], -delta[0])


def part1(data):
    squares = set()
    for y, x in data:
        same_row = {(cy, cx) for cy, cx in data if cy == y and cx > x}
        for cy, cx in same_row:
            delta = cx - x
            if (y + delta, x) in data and (y + delta, x + delta) in data:
                squares.add(((y, x), (cy, cx), (y + delta, x), (y + delta, x + delta)))
    return len(squares)


def part2(data):
    squares = set()
    for y, x in data:
        right_block = {(cy, cx) for cy, cx in data if cy >= y and cy <= (y + x) and cx > x}
        # optimize. max_y = x ?
        for cy, cx in right_block:
            d = delta((y, x), (cy, cx))
            dy, dx = add((cy, cx), rotate(d))
            if (dy, dx) in data:
                ey, ex = add((dy, dx), rotate(rotate(d)))
                if (ey, ex) in data:
                    squares.add(((y, x), (cy, cx), (dy, dx), (ey, ex)))
    return len(squares)


print(f"{colorama.Fore.RED}Testcases:")
data = testcases

assert part1(grid_to_set(testcases[0])) == 1
assert part1(grid_to_set(testcases[1])) == 1
assert part1(grid_to_set(testcases[2])) == 1
assert part1(grid_to_set(testcases[3])) == 1
assert part1(grid_to_set(testcases[4])) == 2
assert part1(grid_to_set(testcases[5])) == 2
assert part1(grid_to_set(testcases[6])) == 2
assert part1(grid_to_set(testcases[7])) == 2
assert part1(grid_to_set(testcases[8])) == 5
assert part1(grid_to_set(testcases[9])) == 30

assert part2(grid_to_set(testcases[10])) == 1
assert part2(grid_to_set(testcases[11])) == 1
assert part2(grid_to_set(testcases[12])) == 1
assert part2(grid_to_set(testcases[13])) == 1
assert part2(grid_to_set(testcases[14])) == 6
assert part2(grid_to_set(testcases[15])) == 6
assert part2(grid_to_set(testcases[16])) == 5
assert part2(grid_to_set(testcases[17])) == 196


print(f"{colorama.Fore.GREEN}✅ successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = inputs

print("Part 1: ", part1(grid_to_set(inputs[0])))
print("Part 2: ", part2(grid_to_set(inputs[0])))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")
