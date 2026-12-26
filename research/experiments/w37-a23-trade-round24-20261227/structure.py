#!/usr/bin/env python3
r"""Generalized normalized Gamma-degree / class-count structure for a=18..23.

This is the parameterized form of tracked round19 ``structure19.py`` (and
round18 ``structure18.py``), written for the round21 a=20/a=21 compact
elimination.  Nothing here asserts that a trade exists; it derives necessary
conditions for a nonpartial trade of size a with k_p<=2.

Normalization (tracked H8 certificate, unchanged for a<=23):
  any nonpartial trade has a double point p0; ordering its two A-lines maps
  (p0, ordered A-pair) to (0, {line0,line1}); the unordered R-pair through p0
  is mapped into one of the five H-orbit representatives REPS.

Derivation (for a<=23 round9 gives k_p<=2):
  Let r0,r1d be the Gamma_A degrees of fixed A-lines 0,1 and s1,s2 the Gamma_R
  degrees of fixed R-lines r1,r2 (the two REPS entries).  All four fixed lines
  pass through the double point p0, so each degree is >=1.

  (1) Edge inequality.  At a double point p with A-lines u,v and R-lines x,y,
      u meets 8+r_u R-lines in total: x,y at p, two at each of its other r_u-1
      double points, and one at each of its 8-r_u single points.  The R-lines
      meeting u at points other than p (6+r_u of them) are disjoint from the
      6+r_v R-lines meeting v outside p: an R-line meeting u and v away from p
      together with u,v would be a triangle of pairwise intersecting lines in
      the generalized quadrangle W(3,7), impossible (GQ has no triangles).  No
      R-line passes through p except x,y because k_p=2.  Hence
          2 + (6+r_u) + (6+r_v) <= a, i.e. r_u+r_v <= a-14.
      In particular r0+r1d <= a-14 and s1+s2 <= a-14.  If a selected line l
      has positive Gamma degree, it shares a double point with a selected
      line l' of degree >=1, so r_l <= a-15 as well.  Therefore
          1 <= r_l <= a-15,   edge sum <= a-14.

  (2) Classes.  The 392 lines not through p0 are partitioned by which fixed
      line they meet: a0,a1,r1,r2 each have 49 lines and none has 196.  A line
      not through p0 meets at most one of the four fixed lines (two fixed
      lines already meet at p0 and W(3,7) has no triangles).

  (3) Exact selected counts per class.  Let P=A\{0,1}, N=R\{r1,r2}; each has
      OTHER=a-2 lines.  Write Pc[c],Nc[c] for their counts in class c.
        r0  = 1 (line1 at p0) + Pc[a0]                  => Pc[a0] = r0-1
        r1d = 1 (line0 at p0) + Pc[a1]                  => Pc[a1] = r1d-1
        s1  = 1 (r2 at p0)    + Nc[r1]                  => Nc[r1] = s1-1
        s2  = 1 (r1 at p0)    + Nc[r2]                  => Nc[r2] = s2-1
      Summing point multiplicities over a fixed R-line r with R-Gamma degree
      s: from the R-side 8+s (r itself plus its s other R-neighbours); from
      the A-side 2+Pc[r-class] (line0,line1 at p0 plus P-lines meeting r).
      Hence Pc[r1] = 6+s1, Pc[r2] = 6+s2.  Dually, over fixed A-line 0 or 1:
          2+Nc[a0] = 8+r0  => Nc[a0] = 6+r0,
          2+Nc[a1] = 8+r1d => Nc[a1] = 6+r1d.
      With S = r0+r1d+s1+s2 the remaining none counts follow from the totals:
          Pc[none] = Nc[none] = (a-2) - (10+S) = a-12-S.
      So
          Pc: a0=r0-1, a1=r1d-1, r1=6+s1, r2=6+s2, none=a-12-S
          Nc: a0=6+r0, a1=6+r1d, r1=s1-1, r2=s2-1, none=a-12-S.
      Both totals are a-2; Pc[r1],Pc[r2],Nc[a0],Nc[a1] are automatically
      positive; nonnegativity of none gives S<=a-12, and positivity of the
      four fixed degrees gives S>=4.  Zero counts are allowed exactly for
      P{a0,a1,none}, N{r1,r2,none}; in particular none=0 when S=a-12.

  (4) Pattern enumeration.  Positive integer tuples (r0,r1d,s1,s2) with
      r0+r1d<=a-14, s1+s2<=a-14 and 4<=S<=a-12.  Counts:
        a=18: 15 (S<=6), a=19: 35 (S<=7), a=20: 70 (S<=8),
        a=21: 126 (S<=9); S-distribution 1,4,10,20,35,56 for S=4..9.
      At a=20 the largest entry is 5 (=a-15) and the largest pair sum 6
      (=a-14); at a=21 they are 6 and 7.  The a=19 and a=18 specialisations
      reproduce tracked round19/round18 pattern sets and statistics exactly.
"""
from __future__ import annotations
import itertools
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
from common import get_geom  # noqa: E402

REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
CLASSES = ["a0", "a1", "r1", "r2", "none"]
CAPS = {"a0": 49, "a1": 49, "r1": 49, "r2": 49, "none": 196}
MIN_S = 4


class Structure:
    """All necessary-condition data for one trade size ``a`` in 18..23."""

    def __init__(self, a):
        if not (16 <= a <= 23):
            raise ValueError(f"generalized k<=2 compact reduction requires 16<=a<=23, got {a}")
        self.a = int(a)
        self.A_SIZE = self.a
        self.OTHER = self.a - 2
        self.EDGE_SUM = self.a - 14       # a-14: r_u+r_v <= a-14
        self.MAX_DEG = self.a - 15        # a-15: positive degree cap
        self.MAX_S = self.a - 12          # a-12: S=r0+r1d+s1+s2 <= a-12
        self.MIN_S = MIN_S
        self.patterns = self._patterns()

    def _patterns(self):
        vals = range(1, self.MAX_DEG + 1)
        pairs = [(x, y) for x in vals for y in vals if x + y <= self.EDGE_SUM]
        out = {}
        for (r0, r1d), (s1, s2) in itertools.product(pairs, pairs):
            S = r0 + r1d + s1 + s2
            if not (self.MIN_S <= S <= self.MAX_S):
                continue
            name = f"D{r0}{r1d}{s1}{s2}"
            assert name not in out, name
            out[name] = dict(r0=r0, r1d=r1d, s1=s1, s2=s2)
        return out

    def requirements(self, p):
        r0, r1d, s1, s2 = p["r0"], p["r1d"], p["s1"], p["s2"]
        S = r0 + r1d + s1 + s2
        assert self.MIN_S <= S <= self.MAX_S, S
        assert r0 + r1d <= self.EDGE_SUM and s1 + s2 <= self.EDGE_SUM
        assert all(1 <= v <= self.MAX_DEG for v in (r0, r1d, s1, s2))
        none = self.MAX_S - S  # a-12-S
        Pc = dict(a0=r0 - 1, a1=r1d - 1, r1=6 + s1, r2=6 + s2, none=none)
        Nc = dict(a0=6 + r0, a1=6 + r1d, r1=s1 - 1, r2=s2 - 1, none=none)
        assert all(v >= 0 for v in Pc.values()) and all(v >= 0 for v in Nc.values())
        assert sum(Pc.values()) == self.OTHER and sum(Nc.values()) == self.OTHER
        assert all(Pc[c] <= CAPS[c] for c in CLASSES)
        assert all(Nc[c] <= CAPS[c] for c in CLASSES)
        return Pc, Nc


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
    assert cnt == Counter(CAPS), cnt
    return cls


def stats(st, rep, pname, lines, lsets, through, meet):
    """Candidate universes and exact required counts for (rep, pattern)."""
    p = st.patterns[pname]
    cls = classify(rep, lines, lsets, through, meet)
    Pc, Nc = st.requirements(p)
    Puniv = [l for l, c in cls.items() if Pc[c] > 0]
    Nuniv = [l for l, c in cls.items() if Nc[c] > 0]
    both = set(Puniv) & set(Nuniv)
    fixed = (0, 1, rep[0], rep[1])
    fixedA = defaultdict(int)
    fixedR = defaultdict(int)
    for l in (0, 1):
        for q in lines[l]:
            fixedA[q] += 1
    for m in rep:
        for q in lines[m]:
            fixedR[q] += 1
    cntP = defaultdict(int)
    cntN = defaultdict(int)
    for l in Puniv:
        for q in lines[l]:
            cntP[q] += 1
    for m in Nuniv:
        for q in lines[m]:
            cntN[q] += 1
    point_stats = Counter()
    for q in range(400):
        a = fixedA[q]
        r = fixedR[q]
        mp = cntP[q]
        mn = cntN[q]
        point_stats[(a, r, mp, mn)] += 1
    return dict(Puniv=Puniv, Nuniv=Nuniv, both=both, Pc=Pc, Nc=Nc, cls=cls,
                fixedA=dict(fixedA), fixedR=dict(fixedR), cntP=dict(cntP), cntN=dict(cntN),
                stats=point_stats, p=p, rep=tuple(rep))


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, required=True)
    ap.add_argument("--stats", action="store_true")
    args = ap.parse_args()
    st = Structure(args.a)
    print(f"a={st.a} OTHER={st.OTHER} MAX_DEG={st.MAX_DEG} EDGE_SUM={st.EDGE_SUM} "
          f"MAX_S={st.MAX_S} patterns={len(st.patterns)}")
    print("patterns", list(st.patterns))
    if args.stats:
        geom = load_geometry()
        for rep in REPS:
            for pname in st.patterns:
                s = stats(st, rep, pname, *geom[1:])
                p = st.patterns[pname]
                print(f"rep={rep} pat={pname} rdeg=({p['r0']},{p['r1d']},{p['s1']},{p['s2']}) "
                      f"|Puniv|={len(s['Puniv'])} |Nuniv|={len(s['Nuniv'])} both={len(s['both'])} "
                      f"Pc={ {c:s['Pc'][c] for c in CLASSES if s['Pc'][c]} } "
                      f"Nc={ {c:s['Nc'][c] for c in CLASSES if s['Nc'][c]} }")
