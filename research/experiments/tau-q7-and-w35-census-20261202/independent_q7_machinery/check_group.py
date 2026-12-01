"""Spot-check: does every element of group_q7.bin preserve the fixed spread?
Also: count spreads through a FIXED line correctly (the earlier count ignored the
fixed line and therefore counted ALL spreads = 1176).
"""
import json
import struct
from pathlib import Path

OUT = Path(__file__).resolve().parent


def read_board(p):
    toks = Path(p).read_text(encoding="utf-8").split()
    n, m = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return n, m, [vals[i * 8:(i + 1) * 8] for i in range(m)]


n, m, LINES = read_board(OUT / "board_w37.txt")
SP = [int(x) for x in (OUT / "spread_w37.txt").read_text(encoding="utf-8").split()]
isS = set(SP)
lineOf = {}
for li, L in enumerate(LINES):
    for a in range(8):
        for b in range(8):
            if a != b:
                lineOf[(L[a], L[b])] = li

raw = (OUT / "group_q7.bin").read_bytes()
cnt = struct.unpack("<i", raw[:4])[0]
perms = struct.unpack("<%dH" % (cnt * 400), raw[4:4 + cnt * 400 * 2])
print("group elements:", cnt)

bad = 0
bad_examples = []
for i in range(cnt):
    p = perms[i * 400:(i + 1) * 400]
    ok = True
    if sorted(p) != list(range(400)):
        ok = False
    else:
        for li in SP:
            img = lineOf[(p[LINES[li][0]], p[LINES[li][1]])]
            if img not in isS:
                ok = False
                break
    if not ok:
        bad += 1
        if len(bad_examples) < 5:
            bad_examples.append(i)
print(f"group elements NOT preserving the spread: {bad} / {cnt}  examples={bad_examples}")
print("=> if 0, |Stab(spread)| >= %d" % (cnt if bad == 0 else -1))
