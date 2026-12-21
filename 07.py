"""🎄 Solution for Day 7 of Advent of Code 2026 🎄

Usage:

uv run adventofcode run 07.py
"""

from dataclasses import dataclass
from collections import deque

inp = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
part1_asserts = [
    (inp, "10185,13797"),
]
part2_asserts = [

]

@dataclass
class Instr:
    id: str
    neigh: None | list[str] = None
    pos: None | tuple[int, int] = None
    diff: None | tuple[int, int] = None

    def known_pos(self):
        return self.pos is not None

    def is_between(self):
        return self.neigh is not None and len(self.neigh) == 2

    def is_relative(self):
        return self.neigh is not None and self.diff is not None


def parse_instr(instr: str) -> Instr:
    if " is at " in instr:
        params = instr.split(" is at ")
        x, y = map(int, params[1].split(","))
        return Instr(params[0], pos=(x, y))
    elif " is between " in instr:
        params = instr.split(" is between ")
        return Instr(params[0], neigh=params[1].split(" and "))

    params = instr.split(" is ")
    diffs_str, neigh = params[1].split(" from ")
    diff_x, diff_y = map(int, diffs_str.split(","))
    return Instr(params[0], neigh=[neigh], diff=(diff_x, diff_y))


def part1(inp: str) -> str | int | None:
    instrs = {}
    for line in inp.splitlines():
        instr = parse_instr(line)
        instrs[instr.id] = instr

    # get ids needed for us to get the coordinates of shovel - NOT NEEDED
    required_ids = ["SHOVEL"]
    neighs_to_visit = deque(instrs["SHOVEL"].neigh)
    while len(neighs_to_visit) != 0:
        neigh_id = neighs_to_visit.popleft()
        neigh = instrs[neigh_id]
        if neigh.neigh is not None and neigh.id not in required_ids:
            for n in neigh.neigh:
                neighs_to_visit.append(n)
        required_ids.append(neigh.id)

    queue = deque(["SHOVEL"])
    while queue:
        el_id = queue.popleft()
        # ACTUALLY FASTER IF WE DONT CHECK!
        # if el_id not in required_ids:
        #     continue
        el = instrs[el_id]

        if not el.known_pos():
            if el.is_relative() and instrs[el.neigh[0]].known_pos():
                x = instrs[el.neigh[0]].pos[0] + el.diff[0]
                y = instrs[el.neigh[0]].pos[1] + el.diff[1]
                el.pos = (x, y)
            elif el.is_between() and instrs[el.neigh[0]].known_pos() and instrs[el.neigh[1]].known_pos():
                x = (instrs[el.neigh[0]].pos[0] + instrs[el.neigh[1]].pos[0]) / 2
                y = (instrs[el.neigh[0]].pos[1] + instrs[el.neigh[1]].pos[1]) / 2
                el.pos = (x, y)
            else:
                for n in el.neigh:
                   if not instrs[n].known_pos():
                        queue.append(instrs[n].id)
                queue.append(el_id)

        if el_id == "SHOVEL" and el.known_pos():
            return f"{int(el.pos[0])},{int(el.pos[1])}"



def part2(inp: str) -> str | int | None:
    instrs = {}
    for line in inp.splitlines():
        instr = parse_instr(line)
        instrs[instr.id] = instr


    queue = deque(["X"])
    while queue:
        el_id = queue.popleft()
        # ACTUALLY FASTER IF WE DONT CHECK!
        # if el_id not in required_ids:
        #     continue
        el = instrs[el_id]

        if not el.known_pos():
            if el.is_relative() and instrs[el.neigh[0]].known_pos():
                x = instrs[el.neigh[0]].pos[0] + el.diff[0]
                y = instrs[el.neigh[0]].pos[1] + el.diff[1]
                el.pos = (x, y)
            elif el.is_between() and instrs[el.neigh[0]].known_pos() and instrs[el.neigh[1]].known_pos():
                x = (instrs[el.neigh[0]].pos[0] + instrs[el.neigh[1]].pos[0]) / 2
                y = (instrs[el.neigh[0]].pos[1] + instrs[el.neigh[1]].pos[1]) / 2
                el.pos = (x, y)
            else:
                for n in el.neigh:
                   if not instrs[n].known_pos():
                        queue.append(instrs[n].id)
                queue.append(el_id)

        if el_id == "X" and el.known_pos():
            return f"{int(el.pos[0])},{int(el.pos[1])}"
