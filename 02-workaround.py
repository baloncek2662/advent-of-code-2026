"""🎄 Solution for Day 2 of Advent of Code 2026 🎄

Usage:

uv run adventofcode run 02.py
"""

from collections import Counter

inp = """obbvb"""
part1_asserts = [
    (inp, 16),
]
part2_asserts = [
    ("roygbvroygbvroygbv", 103),
]

waypoints = "roygbv"

def get_distance(new_pos, pos):
    dd = new_pos - pos
    if new_pos <= pos:
        dd += 6
    return dd

def part1(inp: str) -> str | int | None:
    distance = 0
    pos = 0
    for next in inp.strip():
        new_pos = waypoints.index(next)
        distance += get_distance(new_pos, pos)
        pos = new_pos
    return distance

def part2(inp: str) -> str | int | None:
    return 6 * len(inp.strip()) - 5
