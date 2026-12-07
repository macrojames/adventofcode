#!/usr/bin/env python3
from pydoc import resolve
import queue
import time
import os.path
import re
from util import read_input_lines
import colorama
from collections import deque
from z3 import Real, Int, Solver, Or, sat

colorama.init()
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], True)

def parse(data):
    index = {}

    def node(name):
        return index.setdefault(name, {"pos": None, "between": [], "deltas": []})

    for line in data:
        if m := re.match(r"([A-Z]+) is at (\d+),(\d+)", line):
            pos = (int(m[2]), int(m[3]))
            n = node(m[1])
            n["pos"] = pos
        elif m := re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            node(m[1])["between"].append((m[2], m[3]))
            node(m[2])
            node(m[3])
        elif m := re.match(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
            dx, dy = int(m[2]), int(m[3])
            node(m[1])["deltas"].append((m[4], dx, dy))
            node(m[4])["deltas"].append((m[1], -dx, -dy)) 
        else:
            raise LookupError(line)
    return index


def solve(data, target):

    x = {n: Real(f"{n}_x") for n in data}
    y = {n: Real(f"{n}_y") for n in data}

    s = Solver()
    for n, node in data.items():
        if node["pos"] is not None:
            px, py = node["pos"]
            s.add(x[n] == px, y[n] == py)
        for ref, dx, dy in node["deltas"]:
            s.add(x[n] == x[ref] + dx, y[n] == y[ref] + dy)
        for a, b in node["between"]:
            s.add(2 * x[n] == x[a] + x[b], 2 * y[n] == y[a] + y[b])
    if s.check() != sat:
        raise ValueError("Regel nicht richtig definiert")
    m = s.model()
    tx = m.eval(x[target], model_completion=True).as_long()
    ty = m.eval(y[target], model_completion=True).as_long()

    return tx, ty

def part1(data):
    return solve(data, "SHOVEL")

def part2(data) :
    return solve(data, "X")


print(f"{colorama.Fore.RED}Testcases:")


data = parse(testcases)

assert part1(data) == (10185,13797)

print(f"{colorama.Fore.GREEN}✅ successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = parse(inputs)

print("Part 1: ", part1(data))
print("Part 2: ", part2(data))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")


