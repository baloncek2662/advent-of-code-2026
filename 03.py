"""🎄 Solution for Day 3 of Advent of Code 2026 🎄

Usage:

uv run adventofcode run 03.py
"""

inp = """#...#
.....
.....
.....
#...#
"""
inp2 = """#.#.#
.....
#.#.#
.....
#.#.#
"""
inp3 = """.#...
....#
.....
#....
...#.
"""
inp35 = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""
inp4 = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""
part1_asserts = [
    (inp, 1),
    (inp2, 5),
]
part2_asserts = [
    (inp3, 1),
    (inp35, 6),
    (inp4, 6),
]

def is_tree(grid, row, col):
    grid_len = len(grid)
    if row < 0 or col < 0 or row >= grid_len or col >= grid_len:
        return False
    return grid[row][col] == "#"

def squares_topleft(grid: list[str], row: int, col: int):
    if not is_tree(grid, row, col):
        return False
    grid_len = len(grid)
    cnt = 0
    for side_len in range(1, min(grid_len - col, grid_len - row)):
        if is_tree(grid, row + side_len, col) and is_tree(grid, row, col + side_len) and is_tree(grid, row + side_len, col + side_len):
            cnt += 1
    return cnt

def part1(inp: str) -> str | int | None:
    grid = inp.splitlines()
    result = 0
    for i, line in enumerate(grid):
        for j in range(len(line)):
            result += squares_topleft(grid, i, j)

    return result

def squares_topleft_rotated(grid: list[str], row: int, col: int):
    if not is_tree(grid, row, col):
        return False
    grid_len = len(grid)
    cnt = 0

    # look for candidates, start in same row, but not in same column!
    for next_row in range(row, grid_len):
        for next_col in range(col + 1, grid_len):
            if not is_tree(grid, next_row, next_col):
                continue

            dr = next_row - row
            dc = next_col - col
            clockwise_dirs = [(dr, dc), (dc, -dr), (-dr, -dc)]
            new_row, new_col = row, col
            for step_row, step_col in clockwise_dirs:
                new_row += step_row
                new_col += step_col
                if not is_tree(grid, new_row, new_col):
                    break
            else:
                cnt += 1

    return cnt

# def squares_topleft_rotated(grid: list[str], row: int, col: int):
#     if not is_tree(grid, row, col):
#         return False
#     grid_len = len(grid)
#     cnt = 0
#     # how far back we slide each tree in comparison, to make sure we consider all rotations
#     # -1 for the classic range, -1 cause last one is already at best the top right corner
#     for slide_back in range(0, grid_len - 2):
#         cnt += squares_topleft(grid, )
#     return 0

def part2(inp: str) -> str | int | None:
    grid = inp.splitlines()
    result = 0
    for i, line in enumerate(grid):
        for j in range(len(line)):
            result += squares_topleft_rotated(grid, i, j)

    return result
