"""64-Maze Blitz solver: bidirectional bit-parallel BFS.

Each maze becomes one big integer bitmask of its open cells. Rows are
joined with a '#' separator, so the stride is C+1 and a horizontal shift
can never wrap into the next row: the separator bit is 0 in the open
mask, and so is every wall. One BFS layer is then four shifts and a few
AND/OR operations on the whole grid at once, executed in C:

    frontier = ((f << 1) | (f >> 1) | (f << stride) | (f >> stride)) & unseen

`unseen` holds the open cells not yet reached from that side, so the
expansion needs no separate wall test and visited bookkeeping is one
XOR per layer. Searching from both S and E, alternating one layer at a
time, halves the layer count on open grids and ends almost immediately
when one endpoint is boxed into a small pocket: that side's frontier
dies while the other would still be flooding the whole maze.

Meeting rule: when side A's new frontier first touches side B's visited
set, the answer is da + db exactly. The previous A frontier did not
touch B's visited set, so every cell of the new frontier is at distance
at least db from E, and the touching cell is at distance at most db.

Parsing is also bulk work: bytes.translate maps '#' to '0' and every
other byte to '1', then int(blob, 2) builds the mask in C. S and E are
found by index() on the joined blob; bit position of character p in a
blob of length n is n - 1 - p, because int(..., 2) reads the first
character as the most significant bit.
"""

import os

# '#' -> '0', every other byte -> '1'
_TABLE = bytes(48 if i == 35 else 49 for i in range(256))


def solve(rows, cols, table=_TABLE):
    blob = b"#".join(rows)
    open_mask = int(blob.translate(table), 2)
    top = len(blob) - 1
    stride = cols + 1

    fa = 1 << (top - blob.index(83))   # frontier from S
    fb = 1 << (top - blob.index(69))   # frontier from E
    unseen_a = open_mask ^ fa
    unseen_b = open_mask ^ fb
    visited_a = fa
    visited_b = fb
    da = db = 0

    while fa and fb:
        da += 1
        fa = ((fa << 1) | (fa >> 1) | (fa << stride) | (fa >> stride)) & unseen_a
        if fa & visited_b:
            return da + db
        unseen_a ^= fa
        visited_a |= fa
        if not fa:
            break
        db += 1
        fb = ((fb << 1) | (fb >> 1) | (fb << stride) | (fb >> stride)) & unseen_b
        if fb & visited_a:
            return da + db
        unseen_b ^= fb
        visited_b |= fb
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        lines = fh.read().split(b"\n")

    total = int(lines[0])
    answers = []
    i = 1
    for _ in range(total):
        head = lines[i].split()
        i += 1
        rows_n = int(head[0])
        cols = int(head[1])
        answers.append(str(solve(lines[i:i + rows_n], cols)))
        i += rows_n

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
