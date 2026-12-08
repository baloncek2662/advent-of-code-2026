"""🎄 Solution for Day 5 of Advent of Code 2026 🎄

Usage:

uv run adventofcode run 05.py
"""

import re
import itertools

import sys
sys.setrecursionlimit(5_000)

inp = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
part1_asserts = [
    (inp, 4268),
]
part2_asserts = [
    (inp, 35332647),
]

def to_oct(_: None, val: str) -> str:
    return oct(int(val))[2:]

def bksp(_: None, val: str) -> str:
    if len(val) <= 1:
        return "0"
    return val[:-1]

def append(param: str, val: str) -> str:
    val += param
    return val.removeprefix("0")

def multiply(param: str, val: str) -> str:
    return str(int(param) * int(val))

def divide(param: str, val: str) -> str:
    return str(int(int(val) / int(param)))

def repl(params: list[str], val: str) -> str:
    return val.replace(params[0], params[1])

def parse_funcs(inp: str):
    # list of tuples (func, param[s])
    funcs = [(to_oct, None), (bksp, None)]
    for cmd in re.findall(r"\[([^\]]*)\]", inp):
        if "*" in cmd:
            param = cmd.split("*")[1]
            funcs.append((multiply, param))
        elif "/" in cmd:
            param = cmd.split("/")[1]
            funcs.append((divide, param))
        elif "->" in cmd:
            params = cmd.split("->")
            funcs.append((repl, params))
        elif "oct" in cmd or "bksp" in cmd:
            continue
        else:
            funcs.append((append, cmd))
    return funcs

def part1(inp: str) -> str | int | None:
    funcs = parse_funcs(inp)
    reachable_numbers = set()
    for i in range(0, 4):
        for el in itertools.product(funcs, repeat=i):
            res = "0"
            for func, params in el:
                res = func(params, res)
            reachable_numbers.add(res)
    return sum(map(int, reachable_numbers))

def recurse(memo, funcs, value):
    if value in memo or len(value) > 4:
        return
    memo.add(value)
    for func, params in funcs:
        new_res = func(params, value)
        recurse(memo, funcs, new_res)

def part2(inp: str) -> str | int | None:
    funcs = parse_funcs(inp)
    reachable_numbers = set()
    recurse(reachable_numbers, funcs, "0")
    return sum(map(int, reachable_numbers))
