"""🎄 Solution for Day 4 of Advent of Code 2026 🎄

Usage:

uv run adventofcode run 04.py
"""

inp = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""
part1_asserts = [
    (inp, 16),
]
inp2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""
part2_asserts = [
    (inp2, 16),
]

COLORS = "roygbv"


def replace_questions(seq: str, combos: list[str]):
    if not "?" in seq:
        combos.append(seq)
        return
    for c in COLORS:
        replace_questions(seq.replace("?", c, 1), combos)

def shortest_seq(barcode: str):
    for seq_len in range(1, len(barcode)):
        seq = barcode[:seq_len]
        chunks = [barcode[i: i + seq_len] for i in range(0, len(barcode), seq_len)]
        combos = []
        replace_questions(seq, combos)
        for new_seq in combos:
            for chunk in chunks:
                chunk_combos = []
                replace_questions(chunk, chunk_combos)
                chunk_matches = False
                for c in chunk_combos:
                    if new_seq.startswith(c):
                        chunk_matches = True
                        break
                if chunk_matches:
                    continue
                break
            # if we never broke out, we always found matches in eachc hunk
            else:
                return seq_len
    return len(barcode)


def part1(inp: str) -> str | int | None:
    cnt = 0
    for barcode in inp.splitlines():
        cnt += shortest_seq(barcode)
    return cnt


def match_chunks(barcode_len, seq, chunks, ix):
    if len(seq) * ix >= barcode_len:
        return True
    chunk_combos = []
    replace_questions(chunks[ix], chunk_combos)
    for c in chunk_combos:
        if seq.startswith(c):
            return match_chunks(barcode_len, seq, chunks, ix + 1)
    return False


def part2(inp: str) -> str | int | None:
    barcode = ""
    for line in inp.splitlines():
        barcode += line
    for seq_len in range(1, len(barcode)):
        seq = barcode[:seq_len]
        chunks = [barcode[i: i + seq_len] for i in range(0, len(barcode), seq_len)]
        # for each letter in chunks, check if it mathches the same index on the seq
        for chunk in chunks:
            for i, letter in enumerate(chunk):
                if letter == "?" or letter == seq[i]:
                    continue
                # letters dont match, but if seq has ? on this index, we can replace it with the chunk's letter
                if seq[i] != "?":
                    break
                seq = seq[:i] + letter + seq[i + 1:]
            else:
                # chunk was okay, on to the next, unless there is no next?
                continue
            break
        else:
            return seq_len

    return len(barcode)
