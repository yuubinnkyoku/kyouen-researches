#!/usr/bin/env python3
"""Normalized a=17 nonpartial trade structure derived from the fixed local config.

Normalisation (verified by round16 symmetry orbit certificate):
  any a=17 nonpartial trade has a double point p0; ordering its A-lines maps
  (p0, {A-pair ordered}) to (0, {line0,line1}).  The unordered R-pair is mapped
  into one of five H-orbit representatives REPS.  Nothing else is assumed about
  the other lines.

Given fixed p0=0, A-lines 0,1, R-lines r1,r2, let r0,r1d,s1,s2 in {1,2} be the
Gamma degrees of the four fixed lines.  Edge inequality r_u+r_v<=3 and class
counting force r0+r1d+s1+s2<=5.  We enumerate the five degree patterns:
  A: (1,1,1,1)
  B: (2,1,1,1)   C: (1,2,1,1)   D: (1,1,2,1)   E: (1,1,1,2)
in the order (line0,line1,r1,r2).

Classes of the 392 non-fixed non-p0 lines by the unique fixed line they meet
outside p0: a0, a1, r1, r2 (49 each), none (196).
Required selected counts (derived and asserted below):
  P (other A-lines): a0=r0-1, a1=r1d-1, r1=6+s1, r2=6+s2, none=5-S
  N (other R-lines): a0=6+r0, a1=6+r1d, r1=s1-1, r2=s2-1, none=5-S
where S=r0+r1d+s1+s2.  Each row sums to 15.
"""
from __future__ import annotations
import itertools, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import get_geom

REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
PATTERNS = {
    "A": dict(r0=1, r1d=1, s1=1, s2=1),
    "B": dict(r0=2, r1d=1, s1=1, s2=1),
    "C": dict(r0=1, r1d=2, s1=1, s2=1),
    "D": dict(r0=1, r1d=1, s1=2, s2=1),
    "E": dict(r0=1, r1d=1, s1=1, s2=2),
}
CLASSES = ["a0", "a1", "r1", "r2", "none"]


def load_geometry():
    pts, lines, through, _ = get_geom()
    lsets = [set(L) for L in lines]
    meet = {}
    for l in range(400):
        for m in range(l + 1, 400):
            s = lsets[l] & lsets[m]
            if s:
                assert len(s) == 1
                q = next(iter(s))
                meet[l, m] = meet[m, l] = q
    return pts, lines, lsets, through, meet


def classify(rep, lines, lsets, through, meet):
    r1, r2 = rep
    assert 0 in lsets[0] and 0 in lsets[1] and 0 in lsets[r1] and 0 in lsets[r2]
    assert len({0, 1, r1, r2}) == 4
    assert {0, 1, r1, r2} <= set(through[0])
    fixed = (0, 1, r1, r2)
    cls = {}
    for l in range(400):
        if l in fixed or l in through[0]:
            assert l == 0 or l == 1 or l == r1 or l == r2 or l in through[0]
            continue
        tags = []
        for name, f in zip(("a0", "a1", "r1", "r2"), fixed):
            q = meet.get((l, f))
            if q is not None:
                assert q != 0, (l, f)
                tags.append(name)
        assert len(tags) <= 1, (l, tags)
        cls[l] = tags[0] if tags else "none"
    assert len(cls) == 392
    cnt = Counter(cls.values())
    assert cnt == Counter({"a0": 49, "a1": 49, "r1": 49, "r2": 49, "none": 196}), cnt
    # every fixed line point outside p0: 7 candidates per point in corresponding class
    return cls


def requirements(p):
    S = p["r0"] + p["r1d"] + p["s1"] + p["s2"]
    assert 4 <= S <= 5
    Pc = dict(a0=p["r0"] - 1, a1=p["r1d"] - 1, r1=6 + p["s1"], r2=6 + p["s2"], none=5 - S)
    Nc = dict(a0=6 + p["r0"], a1=6 + p["r1d"], r1=p["s1"] - 1, r2=p["s2"] - 1, none=5 - S)
    assert all(v >= 0 for v in Pc.values()) and all(v >= 0 for v in Nc.values())
    assert sum(Pc.values()) == 15 and sum(Nc.values()) == 15
    return Pc, Nc


def stats(rep, pname, lines, lsets, through, meet):
    p = PATTERNS[pname]
    cls = classify(rep, lines, lsets, through, meet)
    Pc, Nc = requirements(p)
    Puniv = [l for l, c in cls.items() if Pc[c] > 0]
    Nuniv = [m for m, c in cls.items() if Nc[c] > 0]
    both = set(Puniv) & set(Nuniv)
    # fixed point incidence
    fixed = (0, 1, rep[0], rep[1])
    fixedA = defaultdict(int); fixedR = defaultdict(int)
    for l in (0, 1):
        for q in lines[l]: fixedA[q] += 1
    for m in rep:
        for q in lines[m]: fixedR[q] += 1
    cntP = defaultdict(int); cntN = defaultdict(int)
    for l in Puniv:
        for q in lines[l]: cntP[q] += 1
    for m in Nuniv:
        for q in lines[m]: cntN[q] += 1
    stats = Counter()
    for q in range(400):
        a = fixedA[q]; r = fixedR[q]
        mp = cntP[q]; mn = cntN[q]
        stats[(a, r, mp, mn)] += 1
    return dict(Puniv=Puniv, Nuniv=Nuniv, both=both, Pc=Pc, Nc=Nc, cls=cls,
                fixedA=dict(fixedA), fixedR=dict(fixedR), cntP=dict(cntP), cntN=dict(cntN),
                stats=stats)


if __name__ == "__main__":
    pts, lines, lsets, through, meet = load_geometry()
    for rep in REPS:
        for pname in PATTERNS:
            s = stats(rep, pname, lines, lsets, through, meet)
            print(f"rep={rep} pat={pname}: |Puniv|={len(s['Puniv'])} |Nuniv|={len(s['Nuniv'])} both={len(s['both'])} "
                  f"Pc={ {c:s['Pc'][c] for c in CLASSES if s['Pc'][c]} } Nc={ {c:s['Nc'][c] for c in CLASSES if s['Nc'][c]} }")
            print("   point (fixedA,fixedR,#P,#N): count =", dict(sorted(s["stats"].items())))
