#!/usr/bin/env python3
import time
import os.path
from turtle import distance
from util import read_grids
import colorama

colorama.init()
inputs = read_grids(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_grids(os.path.splitext(os.path.basename(__file__))[0], True)


def connectable(grid, a, delta, fixed=False):
    dy, dx = delta
    by, bx = a[0] + dy, a[1] + dx
    if not 0 <= by < len(grid):
        return False  # y out of bounds
    if not 0 <= bx < len(grid[0]):
        return False  # x out of bounds
    if grid[by][bx] == "#":
        return False  # free space
    if not fixed and grid[by][bx] == ".":
        return True  # free space
    if abs(dy) + abs(dx) != 1:
        raise ValueError("Check unsupported")
    if (
        (dy == -1 and grid[by][bx] in ["|", "7", "F"])
        or (dy == 1 and grid[by][bx] in ["|", "J", "L"])
        or (dx == -1 and grid[by][bx] in ["-", "L", "F"])
        or (dx == 1 and grid[by][bx] in ["-", "J", "7"])
    ):
        return True
    return False


def fill_generation(grid: list[list[str]]):
    any_change = False
    for y, row in enumerate(grid):
        for x, dot in enumerate(row):
            new = ""
            if dot != ".":
                continue
            options = set([d for d in [(0, 1), (1, 0), (0, -1), (-1, 0)] if connectable(grid, (y, x), d)])
            if len(options) <= 1:
                continue
            if len(options) >= 3:
                # Part 1: Wenn es mehr als 2 Optionen gibt, nehmen wir alle . weg und schauen ob es dann noch definiert ist.
                # Der Case F + . wäre bei 2 options,  F + . + . is unterbestimmt. F + L + . ist ausreichend definiert für P1, weil keine T oder + erlaubt sind.
                options = set([(y1, x1) for y1, x1 in options if grid[y + y1][x + x1] != "."])

            if len(options) == 2:
                if options == {(0, 1), (0, -1)}:
                    new = "-"
                elif options == {(1, 0), (-1, 0)}:
                    new = "|"
                elif options == {(1, 0), (0, 1)}:
                    new = "F"
                elif options == {(1, 0), (0, -1)}:
                    new = "7"
                elif options == {(-1, 0), (0, 1)}:
                    new = "L"
                elif options == {(-1, 0), (0, -1)}:
                    new = "J"
                else:
                    raise ValueError(f"What?{options}")
            if new != "":
                any_change = True
                grid[y][x] = new
    return any_change, grid


def score(grid):
    cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    s = 0
    for y, row in enumerate(grid):
        for x, dot in enumerate(row):
            s += (1 + y + x * 1000) * cost.get(dot, 0)
    return s


def print_grid(data):
    print("\n".join("".join(_) for _ in data))


def part1(data):
    any_change = True
    while any_change:
        any_change, data = fill_generation(data)

    # grid complete?!
    print_grid(data)
    return score(data)


def part2(data):
    return None


print(f"{colorama.Fore.RED}Testcases:")
data = testcases

assert part1(data[0]) == 50104
assert part1(data[1]) == 290521
assert part1(data[2]) == 1853455

assert part2(data[1]) == 662985
assert part2(data[2]) == 2663193

print(f"{colorama.Fore.GREEN}✅ successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = inputs[0]

print("Part 1: ", part1(data))
print("Part 2: ", part2(data))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")
