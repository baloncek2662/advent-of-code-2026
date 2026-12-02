"""🎄 Solution for Day 2 of Advent of Code 2026 🎄

Usage:

uv run adventofcode run 02.py
"""

import sys
from collections import Counter

sys.setrecursionlimit(5_000)

inp = """obbvb"""
part1_asserts = [
    (inp, 16),
]
part2_asserts = [
    ("rybryb", 32),
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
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

def travel2(counts: Counter[str], pos: int, traveled: int):
    # always take just the one which takes you farthest
    max_dist = 0
    waypoint = ""
    for c in counts:
        if counts[c] == 0:
            continue
        new_pos = waypoints.index(c)
        dd = get_distance(new_pos, pos)
        if dd > max_dist:
            max_dist = dd
            waypoint = c
    if max_dist == 0:
        return 0
    counts[waypoint] -= 1
    new_pos = waypoints.index(waypoint)
    return travel2(counts, new_pos, traveled + max_dist) + max_dist

def part2(inp: str) -> str | int | None:
    counts = Counter(inp.strip())
    return travel2(counts, 0, 0)
