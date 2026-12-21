#!/usr/bin/env python3
"""enumerate_m10_s19_perm0.py — INDEPENDENT full enumeration of the maximal
safe configurations for q=6, 4x10, Sigma=19, profile [4,5,5,5], perm 0
(row0 = 4 stones, rows 1..3 = 5 stones), to be compared set-wise against the
published dump dump_m10_s19_perm0.jsonl (md5 c2d09b66271282c66f891fbce80f63d7,
2,554,680 lines, 136th host kit 9).

Semantics (from the published engine's header + E-characterization L4,
re-derived here independently):
  - q=6 violation: 6 stones on a common circle or 6 collinear. Non-horizontal
    lines meet the 4 rows in <= 4 < 6 points; horizontal rows hold <= 5
    stones here, so safety = every catalog circle (>= 6 lattice points,
    independently rebuilt: 61 circles) carries <= 5 stones.
  - Maximal (E-char, proved L4): every empty cell is row-blocked (its row
    has 5 stones) or circle-blocked (a catalog circle through the cell has
    exactly 5 stones). Rows 1,2,3 are full (5 = row cap), so maximality =
    each of the 6 empty cells of row 0 has a witness circle with exactly
    5 stones in total.

Algorithm (independent of the published engine's demand/options search):
per fix pair (row0 in C(10,4), row1 in C(10,5)) the free rows (row2, row3)
are enumerated with 252-bit bitmask set operations:
  allowed r2 = safety (circles with f=4 forbid r2 containing both their
               row-2 points) AND per-demand feasibility
               (OR over witness circles of OK2[C][NEED]);
  per r2, allowed r3 = AND over demands of DEM3[x]
               (OR over witness circles of GOOD3[t][C], t = NEED - c2)
               AND safety (s=5 circles forbid any row-3 point, s=4 forbid
               both row-3 points).
Every surviving (r2, r3) is a solution; none are missed or double-counted
(each solution has a unique (row0, row1, row2, row3)).

Outputs per-pair aggregates (count + md5 of the sorted (i2, i3) list) so the
whole 2.5M-solution set can be compared against the dump without holding it
in memory. Checkpointed: run with a pair-range so long jobs can be chunked.

Usage:
  python3 enumerate_m10_s19_perm0.py aggregate <pairs_per_chunk>   # chunk plan
  python3 enumerate_m10_s19_perm0.py enum <from> <to> <outfile>    # append
"""
import hashlib
import json
import sys
from itertools import combinations
from catalog_q6_m10 import catalog

M = 10
S4 = [sum(1 << x for x in c) for c in combinations(range(M), 4)]
S5 = [sum(1 << x for x in c) for c in combinations(range(M), 5)]
I4 = {s: i for i, s in enumerate(S4)}
I5 = {s: i for i, s in enumerate(S5)}
N4, N5 = len(S4), len(S5)
ALL5 = (1 << N5) - 1

CAT = catalog(M)
NC = len(CAT)
MM = []  # per-row column masks
for on in CAT:
    masks = [0] * 4
    for (x, y) in on:
        masks[y] |= 1 << x
    MM.append(masks)

WIT = [[C for C in range(NC) if (MM[C][0] >> x) & 1] for x in range(M)]

def pc(v):
    return bin(v).count("1")

# OK2[C][n]  (n = 1..4): 252-bit mask of r2 with c2 = pc(r2 & m2) in
# [max(0, n-2), n]  (witness still completable within row-3 capacity 2).
# SAF2[C]: r2 with c2 >= 2 (only for |m2| = 2 circles; safety when f = 4).
OK2 = [[0] * 5 for _ in range(NC)]
SAF2 = [0] * NC
for C in range(NC):
    m2 = MM[C][2]
    for n in range(1, 5):
        m = 0
        for i2, s2 in enumerate(S5):
            c2 = pc(s2 & m2)
            if max(0, n - 2) <= c2 <= n:
                m |= 1 << i2
        OK2[C][n] = m
    if pc(m2) == 2:
        m = 0
        for i2, s2 in enumerate(S5):
            if pc(s2 & m2) >= 2:
                m |= 1 << i2
        SAF2[C] = m

# GOOD3[t][C] (t = 0..2): r3 with pc(r3 & m3) = t.
# BAD3[1][C]: r3 with pc(r3 & m3) >= 1 (safety when f + c2 = 5).
# BAD3[2][C]: r3 with pc(r3 & m3) >= 2 (safety when f + c2 = 4).
GOOD3 = [[0] * NC for _ in range(3)]
BAD3 = [[0] * NC for _ in range(3)]
for C in range(NC):
    m3 = MM[C][3]
    for t in range(3):
        m = 0
        for i3, s3 in enumerate(S5):
            if pc(s3 & m3) == t:
                m |= 1 << i3
        GOOD3[t][C] = m
    for t in (1, 2):
        m = 0
        for i3, s3 in enumerate(S5):
            if pc(s3 & m3) >= t:
                m |= 1 << i3
        BAD3[t][C] = m


def enum_pair(i0, i1):
    """All solutions (i2, i3) for fix pair (i0, i1); returns sorted list."""
    r0, r1 = S4[i0], S5[i1]
    f = [pc(r0 & MM[C][0]) + pc(r1 & MM[C][1]) for C in range(NC)]
    # safety on r2: circles with f = 4 need c2 <= 1
    forb2 = 0
    for C in range(NC):
        if f[C] == 4:
            forb2 |= SAF2[C]
    # demands: empty cells of row 0
    demands = []
    for x in range(M):
        if not (r0 >> x) & 1:
            wit = [(C, 5 - f[C]) for C in WIT[x] if 1 <= 5 - f[C] <= 4]
            demands.append((x, wit))
    if len(demands) != 6:
        return []  # profile guard (row0 must have 4 stones)
    feas2 = ALL5
    for (x, wit) in demands:
        m = 0
        for (C, need) in wit:
            m |= OK2[C][need]
        if m == 0:
            return []
        feas2 &= m
    cand2 = feas2 & ~forb2 & ALL5
    out = []
    while cand2:
        low = cand2 & -cand2
        i2 = low.bit_length() - 1
        cand2 ^= low
        s2 = S5[i2]
        # per-circle row-2 counts for witness circles + safety-critical ones
        c2 = {}
        dem3 = ALL5
        ok = True
        for (x, wit) in demands:
            m = 0
            for (C, need) in wit:
                v = c2.get(C)
                if v is None:
                    v = c2[C] = pc(s2 & MM[C][2])
                t = need - v
                if 0 <= t <= 2:
                    m |= GOOD3[t][C]
            if m == 0:
                ok = False
                break
            dem3 &= m
        if not ok or not dem3:
            continue
        # safety on r3: circles with f + c2 >= 4 (f >= 2 possible since
        # c2 <= 2; f=4 with c2=2 was already excluded by forb2)
        forb3 = 0
        for C in range(NC):
            if f[C] >= 2:
                v = c2.get(C)
                if v is None:
                    v = pc(s2 & MM[C][2])
                s = f[C] + v
                if s == 5:
                    forb3 |= BAD3[1][C]
                elif s == 4:
                    forb3 |= BAD3[2][C]
        cand3 = dem3 & ~forb3 & ALL5
        while cand3:
            low3 = cand3 & -cand3
            i3 = low3.bit_length() - 1
            cand3 ^= low3
            out.append((i2, i3))
    out.sort()
    return out


def run_enum(a, b, outfile):
    n = 0
    with open(outfile, "a") as fo:
        for idx in range(a, b):
            i0, i1 = idx // N5, idx % N5
            sols = enum_pair(i0, i1)
            h = hashlib.md5()
            for (i2, i3) in sols:
                h.update(f"{i2},{i3}\n".encode())
            fo.write(json.dumps({"pair": [i0, i1], "n": len(sols),
                                 "md5": h.hexdigest()}) + "\n")
            n += len(sols)
    return n


def main():
    mode = sys.argv[1]
    if mode == "enum":
        a, b = int(sys.argv[2]), int(sys.argv[3])
        n = run_enum(a, b, sys.argv[4])
        print(json.dumps({"from": a, "to": b, "solutions": n}))
    elif mode == "selftest":
        # small consistency: pair (0,0) solutions from the brute-force path
        sols = enum_pair(0, 0)
        print(json.dumps({"pair": [0, 0], "n": len(sols)}))
    elif mode == "aggregate":
        per = int(sys.argv[2])
        total = N4 * N5
        chunks = [(a, min(a + per, total)) for a in range(0, total, per)]
        print(json.dumps({"total_pairs": total, "chunks": len(chunks)}))


if __name__ == "__main__":
    main()
