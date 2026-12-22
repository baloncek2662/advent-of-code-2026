"""🎄 Solution for Day 8 of Advent of Code 2026 🎄

Usage:

uv run adventofcode run 08.py
"""

inp = """Seed: abcde
Password start: 60
Password length: 8
"""
part1_asserts = [
    (inp, "dceacbed"),
]
part2_asserts = [
    (inp, "edebcaac"),
]


def part1(inp: str) -> str | int | None:
    seed, start, length = [line.split(": ")[1] for line in inp.splitlines()]
    start = int(start)
    length = int(length)
    password = seed
    step = 0
    while len(password) < start + length:
        copy = password[step:step * 2 + 1]
        password += copy[::-1]
        step += 1
    return password[start-1:start-1+length]


def part2(inp: str) -> str | int | None:
    seed, start, length = [line.split(": ")[1] for line in inp.splitlines()]
    start = int(start)
    # start = int(start) + 100000000000000
    length = int(length)
    password = seed
    step = 0
    sum = len(seed)
    while sum < start + length:
        step += 1
        sum += step
    print("aaa", step)
    copies = []
    for i in range(step):
        copy = password[i:i * 2 + 1]
        copy_rev = copy[::-1]
        copies.append(copy_rev)
        password += copy_rev

    # relevant_password_part = copies[-2] + copies[-1]
    # print(copies[-2], copies[-1] )
    chars_cnt_before_last_step = sum - step # 60, but we go 1 back coz it starts with the 60th which is in the secondlast el
    secondlast_chars_cnt = chars_cnt_before_last_step - start + 1
    last_chars_cnt = length - secondlast_chars_cnt
#     print(secondlast_chars_cnt, last_chars_cnt)
#     print(copies[-2][len(copies[-2])- secondlast_chars_cnt])
#
#     print(copies[-1][:last_chars_cnt])
    # last_chars_cnt = length - second_last_chars_cnt # 8 - 2 = 6
    # print(second_last_chars_cnt , last_chars_cnt)
    # print(password[:sum-step])

    return copies[-2][len(copies[-2])- secondlast_chars_cnt] + copies[-1][:last_chars_cnt]


# Step 11:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
#           ^^^^^^^^^^^                                       vvvvvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc

# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
