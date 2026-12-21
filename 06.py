"""🎄 Solution for Day 6 of Advent of Code 2026 🎄

Usage:

uv run adventofcode run 06.py
"""

inp = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
part1_asserts = [
    (inp, "6"),
]
part2_asserts = [
    (inp, "12,22"),
]


def part1(inp: str) -> str | int | None:
    while True:
        neigh_cnts = {}
        for line in inp.split():
            left, right_str = line.split('-')
            right_list = right_str.split(',')
            neigh_cnts[left] = neigh_cnts.get(left, 0) + len(right_list)
            for el in right_list:
                neigh_cnts[el] = neigh_cnts.get(el, 0) + 1

        to_remove = [el for el in neigh_cnts if neigh_cnts[el] < 4]
        ids_left = set(neigh_cnts.keys()) - set(to_remove)
        if len(ids_left) == 1:
            return next(iter(ids_left))

        # edit inp in place:
        # if to_remove el is on the left, just delete the key, else just the 1 el on the right
        new_inp = []
        for line in inp.split():
            left, right_str = line.split('-')
            right_list = right_str.split(',')
            new_right_list: list[str] = []
            for el in right_list:
                if el in to_remove:
                    continue
                new_right_list.append(el)

            new_right_str = ','.join(new_right_list)
            if left in to_remove or len(new_right_str) == 0:
                continue

            new_inp.append(f"{left}-{new_right_str}")

        inp = "\n".join(new_inp)

    return None


def part2(inp: str) -> str | int | None:
    return "None"
