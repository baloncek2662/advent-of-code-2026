"""🎄 Solution for Day 1 of Advent of Code 2026 🎄

Usage:

uv run adventofcode run 01.py
"""

from collections import Counter

inp = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
part1_asserts = [
    (inp, 186276),
]
part2_asserts = [
    (inp, 193050),
]


def part1(inp: str) -> str | int | None:
    input = inp.split()

    top3 = Counter(input).most_common(3)
    sum = 1
    for (v, c) in top3:
        sum *= int(v)

    return sum


def part2(inp: str) -> str | int | None:
    input = inp.split()

    bottom3 = Counter(input).most_common()[-3:]
    sum = 1
    for (v, c) in bottom3:
        sum *= int(v)

    return sum
