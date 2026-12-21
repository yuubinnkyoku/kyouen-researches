"""Structural analysis of a near-miss for the 3-ovoid problem, plus independent re-check.

Usage: python analyze.py <sa_result.json> [<more.json> ...]
Recomputes everything from the point set against the raw board (no CSP machinery),
so it doubles as an independent verifier of the witness.
"""
import json
import sys
import os
import itertools
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.join(HERE, "..", "..", "tau-q7-and-w35-census-20261202", "w37_board.txt")
SPREAD = os.path.join(HERE, "..", "..", "tau-q7-and-w35-census-20261202",
                      "independent_q7_machinery", "spread_w37.txt")


def load():
    with open(BOARD) as f:
        t = f.read().split()
    vals = list(map(int, t[2:]))
    lines = [tuple(vals[i * 8:(i + 1) * 8]) for i in range(400)]
    with open(SPREAD) as f:
        cls = [lines[int(x)] for x in f.read().split()]
    return lines, cls


def analyze(S, lines, cls, name):
    h = Counter(len(S & set(L)) for L in lines)
    bad = [(li, len(S & set(L))) for li, L in enumerate(lines) if len(S & set(L)) != 3]
    print(f"\n=== {name}: |S| = {len(S)}")
    print("  line histogram {points-on-line: count}:", dict(sorted(h.items())))
    print("  #bad lines:", len(bad), " total deviation:", sum(abs(d - 3) for _, d in bad))
    print("  per-class sizes:", dict(sorted(Counter(len(S & set(C)) for C in cls).items())))
    # which classes are touched by bad lines?
    cid = {}
    for i, C in enumerate(cls):
        for p in C:
            cid[p] = i
    badcls = Counter()
    for li, d in bad:
        for p in lines[li]:
            badcls[cid[p]] += 1
    print("  #classes appearing in bad lines:", len(badcls),
          " multiplicity histogram:", dict(sorted(Counter(badcls.values()).items())))
    # are the bad lines concurrent?
    pts = Counter()
    for li, d in bad:
        for p in lines[li]:
            pts[p] += 1
    top = pts.most_common(3)
    print("  most frequent point on bad lines:", top)
    # do the bad lines form a spread of a subspace / a pencil?
    inter = None
    for li, d in bad:
        s = set(lines[li])
        inter = s if inter is None else (inter & s)
    print("  common intersection of all bad lines:", sorted(inter) if inter else sorted(inter or []))
    return dict(size=len(S), hist=dict(sorted(h.items())), nbad=len(bad),
                dev=sum(abs(d - 3) for _, d in bad),
                bad_sizes=sorted(Counter(d for _, d in bad).items()),
                nclasses_bad=len(badcls), bad=[(li, d) for li, d in bad])


if __name__ == "__main__":
    lines, cls = load()
    for path in sys.argv[1:]:
        d = json.load(open(path))
        if "points" not in d:
            print(path, "no points"); continue
        S = set(d["points"])
        r = analyze(S, lines, cls, os.path.basename(path) + f" (best dev {d.get('best')})")
        if r["hist"] == {3: 400} and r["size"] == 150:
            print("  *** 3-OVOID WITNESS ***")
