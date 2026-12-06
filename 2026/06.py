#!/usr/bin/env python3
import time
import os.path
from turtle import distance
from util import read_input_lines
import colorama

colorama.init()
inputs = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], False)
testcases = read_input_lines(os.path.splitext(os.path.basename(__file__))[0], True)


def convert(data) -> list[set]:
    connections = []
    for row in data:
        a, bs = row.split("-")
        for b in bs.split(","):
            connections.append({int(a), int(b)})
    return connections


def neighbor_search(data, node) -> set:
    connections = [_ for _ in data if node in _]
    return set().union(*connections) - {node}


def solve(data):
    high = max(set().union(*data))
    index = {x: neighbor_search(data, x) for x in range(1, high + 1)}
    index = {k: v for k, v in index.items() if len(v)}
    dim = int(len(index.keys()) ** 0.5)
    vertex = [x for x, n in index.items() if len(n) == 2]
    edge = {x for x, n in index.items() if len(n) == 3}
    inner = set(index.keys()) - set(vertex) - set(edge)

    reachable = inner | edge
    for start in vertex:
        visited = set()
        nex = {start}
        for i in range(dim - 1):
            pending = set(nex)
            nex = set()
            while pending:
                c = pending.pop()
                visited.add(c)
                nex |= index[c] - visited
        reachable &= set(nex)
    return reachable.pop()


def part1(data):
    return solve(data)


def part2(data):
    return None


print(f"{colorama.Fore.RED}Testcases:")
data = convert(testcases)

assert part1(data) == 6

assert part2(data) == None

print(f"{colorama.Fore.GREEN}✅ successful!")
print(f"{colorama.Fore.GREEN}Solution:")
start_timer = time.time()

data = convert(inputs)

print("Part 1: ", part1(data))
print("Part 2: ", part2(data))
print(f"{colorama.Fore.BLUE}Time elapsed: {round(time.time() - start_timer, 3)}s")
