# -*- coding: utf-8 -*-
"""k=7 duality in the W_22 s=4 game (full enumeration over all C(22,7) 7-sets).

A 7-set S has all 15 single-point extensions legal iff every hexad meets S in
at most 3 points.  This script enumerates all 170,544 seven-sets and verifies:

  D1. {max hexad-intersection <= 3} and {blocking: meets every hexad} coincide,
      both of size 352 (= the heptads of K1376; = the 15-move class of the
      s=4 game census).
  D2. Equivalently, for 7-sets: (some hexad disjoint from S) iff (some hexad
      meets S in >= 4 points).

Writes output/dual7.txt.

Run: uv run --locked python dual7.py   (script-relative paths; from the
experiment dir: uv run --locked python dual7.py)
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    board = (HERE / "board_w22.txt").read_text().split()
    n, nb = int(board[0]), int(board[1])
    hexmasks = []
    i = 2
    for _ in range(nb):
        k = int(board[i]); i += 1
        m = 0
        for _ in range(k):
            m |= 1 << int(board[i]); i += 1
        hexmasks.append(m)
    assert n == 22 and nb == 77

    total = 0
    cnt_maxle3 = 0
    cnt_le3_disjoint = 0
    cnt_le3_blocking = 0
    cnt_disjoint = 0
    m = (1 << 7) - 1
    while not (m & (1 << n)):
        total += 1
        mx = 0
        dis = False
        for H in hexmasks:
            c = bin(m & H).count("1")
            if c > mx:
                mx = c
            if c == 0:
                dis = True
        if mx <= 3:
            cnt_maxle3 += 1
            if dis:
                cnt_le3_disjoint += 1
            else:
                cnt_le3_blocking += 1
        if dis:
            cnt_disjoint += 1
        c = m & -m
        r = m + c
        if r == 0:
            break
        m = r | (((r ^ m) >> 2) // c)

    ok1 = (cnt_maxle3 == 352 == cnt_le3_blocking and cnt_le3_disjoint == 0)
    ok2 = (cnt_disjoint == total - cnt_maxle3)
    ok = ok1 and ok2
    lines = [
        "7-sets total: %d (C(22,7) = 170544)" % total,
        "max hexad-intersection <= 3: %d" % cnt_maxle3,
        "  of which disjoint from some hexad: %d" % cnt_le3_disjoint,
        "  of which blocking (meet every hexad): %d" % cnt_le3_blocking,
        "7-sets disjoint from some hexad: %d" % cnt_disjoint,
        "D1 (max<=3 sets = heptads = 352): %s" % ok1,
        "D2 (disjoint <=> some hexad meets in >= 4, for 7-sets): %s" % ok2,
        "ALL_OK %s" % ok,
    ]
    (HERE.parent / "output" / "dual7.txt").write_text("\n".join(lines) + "\n",
                                                      encoding="utf-8")
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
