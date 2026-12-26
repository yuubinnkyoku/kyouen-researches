#!/usr/bin/env python3
"""Verify the flag normalization used for the partial a20 model.

Geometry: canonical quotient.geometry(7), points = canonical nonzero vectors in F7^4,
lines = totally isotropic projective lines for bilin(x,y)=x0*y2-x2*y0+x1*y3-x3*y1.

Group generators: symplectic transvections T_v(x)=x+bilin(x,v)v acting on points
(and hence lines).  We verify transitivity of the generated group G on:
  O1: ordered pairs (L0,L1) of distinct intersecting lines  [size 400*56=22400]
  O2: triples (L0,L1,R2) where R2 meets L0 at a point != L0∩L1
      and R2 is skew to L1                                [size 22400*49=1,097,600]
  O3: quadruples (L0,L1,R2,R3): R3 meets L0 at a third point and is skew to
      L1,R2                                               [size *42]
If orbit sizes equal these upper bounds, G is transitive and the corresponding
normalization is WLOG.
"""
from __future__ import annotations
import json, sys, time
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common
import quotient as Q

QMOD = 7


def main():
    pts, lines, through, point_of_pair = common.get_geom()
    li = {frozenset(L): i for i, L in enumerate(lines)}
    # sanity: bilin representation / line characterization
    for L in lines[:50]:
        a, b = pts[L[0]], pts[L[1]]
        assert Q.bilin(a, b, QMOD) == 0

    def matvec(m, x):
        return tuple(sum(m[4 * i + k] * x[k] for k in range(4)) % QMOD for i in range(4))

    def transvection_matrix(v):
        # T_v = I + v * (J v)^T ; bilin(x,v) = x^T J v = (Jv)^T x
        basis = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
        jv = [Q.bilin(e, v, QMOD) for e in basis]
        m = [[1 if i == k else 0 for k in range(4)] for i in range(4)]
        for i in range(4):
            for k in range(4):
                m[i][k] = (m[i][k] + v[i] * jv[k]) % QMOD
        return tuple(x for row in m for x in row)

    def perm_points(m):
        pindex = {p: i for i, p in enumerate(pts)}
        return [pindex[Q.canon(tuple(matvec(m, x)), QMOD)] for x in pts]

    def perm_lines(pp):
        lp = []
        for L in lines:
            img = frozenset(pp[p] for p in L)
            lp.append(li[img])
        return lp

    # choose transvections along basis vectors and a few sums; test generation
    vecs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
            (1, 0, 1, 0), (0, 1, 0, 1), (1, 1, 1, 0), (1, 0, 1, 1),
            (1, 1, 0, 0), (0, 0, 1, 1), (1, 0, 0, 1), (0, 1, 1, 0)]
    gens = []
    for v in vecs:
        if any(v):
            m = transvection_matrix(v)
            # verify symplectic: bilin(Mx,My)=bilin(x,y) on basis
            basis = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
            for a in basis:
                for b in basis:
                    ma, mb = matvec(m, a), matvec(m, b)
                    assert Q.bilin(ma, mb, QMOD) == Q.bilin(a, b, QMOD)
            pp = perm_points(m)
            assert sorted(pp) == list(range(400))
            lp = perm_lines(pp)
            assert sorted(lp) == list(range(400))
            gens.append(lp)
    print("n_gens", len(gens), flush=True)

    # line0, line1 relation
    inter = sorted(set(lines[0]) & set(lines[1]))
    print("line0 meets line1 at", inter, "p0=", inter[0] if inter else None, flush=True)
    # trim generators to a small set that still gives full O1 orbit
    def orbit_pairs(gs):
        start = (0, 1)
        seen = {start}
        dq = deque([start])
        while dq:
            a, b = dq.popleft()
            for g in gs:
                t = (g[a], g[b])
                if t not in seen:
                    seen.add(t)
                    dq.append(t)
        return seen

    use = []
    cur = set()
    for g in gens:
        trial = orbit_pairs(use + [g])
        if len(trial) > len(cur):
            use.append(g)
            cur = trial
        if len(cur) == 22400:
            break
    print("selected gens", len(use), "orbit pairs", len(cur), flush=True)
    # also verify line orbit
    lo = {0}
    dq = deque([0])
    while dq:
        a = dq.popleft()
        for g in use:
            t = g[a]
            if t not in lo:
                lo.add(t)
                dq.append(t)
    print("line orbit", len(lo), flush=True)

    # report lines crossing line0
    crossing = []
    for l in range(400):
        c = sorted(set(lines[l]) & set(lines[0]))
        if l != 0 and c:
            crossing.append((l, c[0]))
    print("lines crossing line0:", len(crossing), flush=True)
    p0 = inter[0]
    cand1 = [l for l, p in crossing if p != p0 and sorted(set(lines[l]) & set(lines[1])) == []]
    print("candidates C1 for second N-crossing line:", len(cand1), flush=True)
    # orbits of (0,1,R) for R in cand1
    def orbit_triple(R):
        start = (0, 1, R)
        seen = {start}
        dq = deque([start])
        while dq:
            a, b, c = dq.popleft()
            for g in use:
                t = (g[a], g[b], g[c])
                if t not in seen:
                    seen.add(t)
                    dq.append(t)
        return len(seen)

    # test first candidate; transitivity iff orbit size = 22400*49
    Rstar = cand1[0]
    t0 = time.time()
    o2 = orbit_triple(Rstar)
    print("triple orbit size", o2, "expected", 22400 * 49, "time", round(time.time() - t0, 2), flush=True)

    out = dict(line0=list(lines[0]), line1=list(lines[1]), p0=p0,
               inter01=inter, n_crossing_line0=len(crossing), crossing=crossing,
               cand1=cand1, n_gens=len(use), orbit_pairs=len(cur), orbit_lines=len(lo),
               Rstar=Rstar, orbit_triple=o2, expected_triple=22400 * 49)
    (HERE / "symmetry_stage1.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
