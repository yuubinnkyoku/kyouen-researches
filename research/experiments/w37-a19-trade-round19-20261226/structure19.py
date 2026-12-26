#!/usr/bin/env python3
"""Normalized a=19 nonpartial trade structure derived from the fixed local config.

Scratch adaptation of tracked round18 structure18.py to a=19.
Normalisation (round16 H8 symmetry certificate, unchanged for a=19):
  any nonpartial trade has a double point p0; ordering its A-lines maps
  (p0, A-pair ordered) to (0, {line0,line1}); the unordered R-pair is mapped
  into one of the five H-orbit representatives REPS.  Nothing else is assumed.

For a<=23 round9 gives k_p<=2.  Let r0,r1d,s1,s2 be the Gamma degrees of the
four fixed lines (0,1,r1,r2).  At a double point p with A-lines u,v, the
R-neighbours of u outside the two R-lines through p are disjoint from those
of v.  An A-line l with Gamma degree r_l meets 8+r_l R-lines (2 at each of
its r_l double points, 1 at each of its 8-r_l single points), hence
  (6+r_u)+(6+r_v) <= a-2 = 17  =>  r_u+r_v <= a-14 = 5.
So every positive Gamma degree is in {1,2,3,4} and any two same-side lines
sharing a double point have degree sum <=5.

Class counting (392 lines outside the 8 through p0): classes a0,a1,r1,r2
have 49 lines each, class none has 196.  Selected OTHER A-lines total 17:
  P a0=r0-1, a1=r1d-1, r1=6+s1, r2=6+s2, none=7-S
Selected OTHER R-lines total 17 (dual):
  N a0=6+r0, a1=6+r1d, r1=s1-1, r2=s2-1, none=7-S
where S=r0+r1d+s1+s2.  Positivity forces S<=7, and S>=4 because every fixed
line is incident with p0.  Patterns: (r0,r1d) and (s1,s2) each in
{(1,1),(1,2),(2,1),(1,3),(2,2),(3,1),(1,4),(2,3),(3,2),(4,1)} (sum<=5 from
the edge inequality at p0) and total S<=7.  This gives 1+4+10+20=35 patterns.
"""
from __future__ import annotations
import itertools, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import get_geom

A_SIZE = 19
OTHER = A_SIZE - 2  # 17 other lines per side
REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
CLASSES = ["a0", "a1", "r1", "r2", "none"]
MAX_DEG = 4
EDGE_SUM = 5  # a-14


def _patterns():
    vals = (1, 2, 3, 4)
    pairs = [(x, y) for x in vals for y in vals if x + y <= EDGE_SUM]
    out = {}
    for (r0, r1d), (s1, s2) in itertools.product(pairs, pairs):
        S = r0 + r1d + s1 + s2
        if not (4 <= S <= 7):
            continue
        name = f"D{r0}{r1d}{s1}{s2}"
        out[name] = dict(r0=r0, r1d=r1d, s1=s1, s2=s2)
    return out


PATTERNS = _patterns()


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
    return cls


def requirements(p):
    S = p["r0"] + p["r1d"] + p["s1"] + p["s2"]
    assert 4 <= S <= 7
    assert p["r0"] + p["r1d"] <= EDGE_SUM and p["s1"] + p["s2"] <= EDGE_SUM
    Pc = dict(a0=p["r0"] - 1, a1=p["r1d"] - 1, r1=6 + p["s1"], r2=6 + p["s2"], none=7 - S)
    Nc = dict(a0=6 + p["r0"], a1=6 + p["r1d"], r1=p["s1"] - 1, r2=p["s2"] - 1, none=7 - S)
    assert all(v >= 0 for v in Pc.values()) and all(v >= 0 for v in Nc.values())
    assert sum(Pc.values()) == OTHER and sum(Nc.values()) == OTHER
    return Pc, Nc


def stats(rep, pname, lines, lsets, through, meet):
    p = PATTERNS[pname]
    cls = classify(rep, lines, lsets, through, meet)
    Pc, Nc = requirements(p)
    Puniv = [l for l, c in cls.items() if Pc[c] > 0]
    Nuniv = [l for l, c in cls.items() if Nc[c] > 0]
    both = set(Puniv) & set(Nuniv)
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
                stats=stats, p=p)


if __name__ == "__main__":
    pts, lines, lsets, through, meet = load_geometry()
    print("patterns", len(PATTERNS), list(PATTERNS))
    for rep in REPS:
        cls = classify(rep, lines, lsets, through, meet)
        for pname in PATTERNS:
            s = stats(rep, pname, lines, lsets, through, meet)
            p = PATTERNS[pname]
            print(f"rep={rep} pat={pname} rdeg=({p['r0']},{p['r1d']},{p['s1']},{p['s2']}) "
                  f"|Puniv|={len(s['Puniv'])} |Nuniv|={len(s['Nuniv'])} both={len(s['both'])} "
                  f"Pc={ {c:s['Pc'][c] for c in CLASSES if s['Pc'][c]} } Nc={ {c:s['Nc'][c] for c in CLASSES if s['Nc'][c]} }")
            print("   point (fixedA,fixedR,#P,#N): count =", dict(sorted(s["stats"].items())))
