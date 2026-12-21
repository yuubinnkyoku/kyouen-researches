"""Independent third-party check for the parabola-zerosum Go-search claims
(commit 744e2d00: s(15)=7, s(19)=s(20)=s(21)=s(22)=8).

Zero code shared with geom.py / satsearch.go / go_search.py.

Axes:
  P2  witness verification with independent predicates:
      - safety: no 4-subset with t-sum 0 (primary)
      - safety cross-check: independent Fraction Gaussian-elimination rank
        of the generalized-circle matrix [t^2+t^4, t, t^2, 1] (4 points
        concyclic-or-collinear iff rank < 4); on the parabola collinear
        quadruples do not exist, so this must agree with the sum predicate
      - saturation: every t outside the witness completes a zero-sum
        quadruple with some 3-subset of the witness
  P3  pigeonhole bound (NEW independent proof): a saturated k-set needs
      C(k,3) >= 2n+1-k, because each outside point t needs a witness
      triple with sum -t, and distinct outside points need distinct
      sums. Rules out k=6 for all n in {15,19,20,21,22} and k=7 for
      n=21,22 without any search.
  P4  independent exhaustive DFS (lexicographic, safety pruning +
      skipped-point coverage pruning) confirming:
      - n=15 k=7: a saturated safe 7-set EXISTS (found)
      - n=19 k=7: NONE exists (exhausted, not found)
      - n=20 k=7: NONE exists (exhausted, not found)
  P5  forbidden-quad counts recomputed by brute force (715/1467/1714/1988/2289)
  P6  K2191 formula: published s(n) values for n=3..22 all equal
      4 + floor(sqrt(n-3)); thresholds at (s-4)^2+3.
"""

import itertools
import json
import math
import sys
from fractions import Fraction

PUB = "published/go_search.json"
fails = 0
nodes_total = 0


def check(name, ok, msg=""):
    global fails
    print(("OK   " if ok else "FAIL ") + name + ((" " + msg) if msg else ""), flush=True)
    if not ok:
        fails += 1


def forbidden_quads(n):
    """All zero-sum 4-subsets of [-n..n] (= concircular quadruples on the
    parabola board; collinear quadruples do not exist there)."""
    rng = list(range(-n, n + 1))
    return [q for q in itertools.combinations(rng, 4) if sum(q) == 0]


def circle_rank4_zero(q):
    """Independent geometric predicate: 4 parameter values are concyclic or
    collinear iff the generalized-circle matrix rows [t^2+t^4, t, t^2, 1]
    have rank < 4 (Fraction Gaussian elimination, exact)."""
    rows = [[Fraction(t * t + t ** 4), Fraction(t), Fraction(t * t), Fraction(1)]
            for t in q]
    rank = 0
    pivots = []
    for c in range(4):
        piv = None
        for r in range(4):
            if r not in pivots and rows[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        pivots.append(piv)
        rank += 1
        pv = rows[piv][c]
        for r in range(4):
            if r != piv and rows[r][c] != 0:
                f = rows[r][c] / pv
                rows[r] = [a - f * b for a, b in zip(rows[r], rows[piv])]
    return rank < 4


def verify_witness(n, ts):
    """safe: no zero-sum 4-subset (both predicates must agree);
    saturated: every outside t completes a zero-sum quadruple."""
    ts = sorted(ts)
    for q in itertools.combinations(ts, 4):
        if sum(q) == 0:
            return False, "unsafe: zero-sum quad %s" % (q,)
        if circle_rank4_zero(q):
            return False, "predicate disagreement (det says concircular) %s" % (q,)
    tset = set(ts)
    for t in range(-n, n + 1):
        if t in tset:
            continue
        if not any(sum(c) == -t for c in itertools.combinations(ts, 3)):
            return False, "not saturated: outside point %d uncoverable" % t
    return True, "safe+saturated"


def pigeonhole_possible(n, k):
    """Necessary counting condition for a saturated safe k-set on [-n..n]:
    each of the 2n+1-k outside points needs a distinct witness triple, and
    there are only C(k,3) triples (a triple covers at most one outside
    point because its sum fixes the covered point)."""
    return math.comb(k, 3) >= 2 * n + 1 - k


def search_saturated(n, k, find_any=True, node_cap=200_000_000):
    """Independent lexicographic DFS for a safe saturated k-set.
    Safety: adding p is unsafe iff some triple of the current set sums
    to -p. Pruning: a skipped point x (< frontier) must still be
    coverable, i.e. have a forbidden triple wholly inside the remaining
    candidate window (points >= frontier not yet excluded)."""
    rng = list(range(-n, n + 1))
    m = len(rng)
    idx = {t: i for i, t in enumerate(rng)}
    # triples[p] = list of index-triples that together with p sum to 0
    triples = [[] for _ in range(m)]
    for q in forbidden_quads(n):
        for p in q:
            rest = [x for x in q if x != p]
            triples[idx[p]].append(tuple(idx[x] for x in rest))
    # dedupe
    for p in range(m):
        triples[p] = sorted(set(triples[p]))
    trip = [ [ (1 << a) | (1 << b) | (1 << c) for (a, b, c) in triples[p] ] for p in range(m) ]
    FULL = (1 << m) - 1
    nodes = 0
    found = None
    exceeded = [False]

    def can_add(mask, p):
        for t in trip[p]:
            if mask & t == t:
                return False
        return True

    def saturated(mask):
        for p in range(m):
            if mask >> p & 1:
                continue
            if can_add(mask, p):
                return False
        return True

    sys.setrecursionlimit(10000)

    def rec(mask, start, size):
        nonlocal nodes, found
        if found is not None or exceeded[0]:
            return
        nodes += 1
        global nodes_total
        nodes_total += 1
        if nodes > node_cap:
            exceeded[0] = True
            return
        if size == k:
            if saturated(mask):
                found = mask
            return
        if size + (m - start) < k:
            return
        # skipped points below start must remain coverable
        excluded = ((1 << start) - 1) & ~mask
        for x in range(start):
            if mask >> x & 1:
                continue
            ok = False
            for t in trip[x]:
                if t & excluded == 0:
                    ok = True
                    break
            if not ok:
                return
        for nxt in range(start, m):
            if size + (m - nxt) < k:
                break
            if can_add(mask, nxt):
                rec(mask | (1 << nxt), nxt + 1, size + 1)
                if found is not None or exceeded[0]:
                    return

    rec(0, 0, 0)
    wit = None
    if found is not None:
        wit = sorted(rng[p] for p in range(m) if found >> p & 1)
    return {"found": wit is not None, "exhausted": not exceeded[0], "nodes": nodes, "witness": wit}


def main():
    pub = json.load(open(PUB))

    # ---- P1: pins ----
    import hashlib
    for fn, expect in [("published/go_search.json", "1370617982cf336002eb1c7f6e1e3e1038a62a05b4f015070b1a242ac19e675a"),
                       ("published/results.json", "783214d5ac7a2ad2e4f5775d2c8bf9a0dbb569848037129f2b2cec62a5ee4a08"),
                       ("published/extension.json", "260c1961c376fd5adfaf783050683eab0adaba00f5e2cb029d54f42b8ff88dbc")]:
        h = hashlib.sha256(open(fn, "rb").read()).hexdigest()
        check(f"P1: pin {fn.split('/')[-1]}", h == expect, h[:16])

    # ---- P5: forbidden counts ----
    for n, expect in [(15, 715), (19, 1467), (20, 1714), (21, 1988), (22, 2289)]:
        fq = forbidden_quads(n)
        got = len(fq)
        check(f"P5: forbidden({n}) == {expect}", got == expect, f"got={got}")
        # cross-check a sample of quads with the determinant
        import random
        sample = fq[:: max(1, len(fq) // 50)][:50]
        det_ok = all(circle_rank4_zero(q) for q in sample)
        # and a sample of non-quads must NOT be concircular
        nonq = []
        rng = list(range(-n, n + 1))
        for _ in range(200):
            q = tuple(sorted(random.Random(1234 + n).sample(rng, 4)))
            if sum(q) != 0 and q not in set(fq[:0]):
                nonq.append(q)
        nonq_det = [q for q in nonq if not circle_rank4_zero(q)]
        check(f"P5: det agrees on {n} (sample)", det_ok and len(nonq_det) == len(nonq),
              f"quads_ok={det_ok} nonquads_ok={len(nonq_det)}/{len(nonq)}")

    # ---- P2: witnesses ----
    for key, entry in sorted(pub["boards"].items()):
        n = entry["n"]
        for ks, rec in sorted(entry["searches"].items()):
            if rec.get("wit") or rec.get("witness_t"):
                ts = rec.get("witness_t") or rec.get("wit")
                ok, msg = verify_witness(n, ts)
                check(f"P2: {key} k={ks} witness safe+saturated", ok, msg)
                check(f"P2: {key} k={ks} witness size == k", len(ts) == int(ks))

    # ---- P3: pigeonhole bound ----
    for n in (15, 19, 20, 21, 22):
        check(f"P3: k=6 impossible for n={n} (C(6,3)=20 < {2*n+1-6})",
              not pigeonhole_possible(n, 6))
    check("P3: k=7 impossible for n=21 (35 < 36)", not pigeonhole_possible(21, 7))
    check("P3: k=7 impossible for n=22 (35 < 38)", not pigeonhole_possible(22, 7))
    # sanity: the bound must NOT rule out the cases where witnesses exist
    check("P3: k=7 feasible-by-counting for n=15 (35 >= 24)", pigeonhole_possible(15, 7))
    check("P3: k=8 feasible-by-counting for n=19..22",
          all(pigeonhole_possible(n, 8) for n in (19, 20, 21, 22)))

    # ---- P6: K2191 formula over published s values ----
    svals = {}
    res = json.load(open("published/results.json"))
    ext = json.load(open("published/extension.json"))
    # collect s(n) from the three published sources
    def collect(obj):
        if isinstance(obj, dict):
            if "s" in obj and isinstance(obj["s"], int):
                nn = obj.get("n")
                if isinstance(nn, int):
                    svals[nn] = obj["s"]
            for v in obj.values():
                collect(v)
        elif isinstance(obj, list):
            for v in obj:
                collect(v)
    collect(res)
    collect(ext)
    for key, entry in pub["boards"].items():
        svals[entry["n"]] = entry["s"]
    have = sorted(n for n in svals if 3 <= n <= 22)
    check("P6: published s covers n=3..22", len(have) == 20, f"n={have}")
    bad = [n for n in have if svals[n] != 4 + math.isqrt(n - 3)]
    check("P6: all s(n) == 4+floor(sqrt(n-3)) for n=3..22", not bad, f"bad={bad}")
    thresholds = [(s - 4) ** 2 + 3 for s in range(5, 9)]
    check("P6: thresholds 4,7,12,19 (next 28)", thresholds == [4, 7, 12, 19],
          f"got={thresholds}")

    # ---- P4: independent searches ----
    import os
    if not os.environ.get("SKIP_P4"):
        r = search_saturated(15, 7)
        check("P4: n=15 k=7 saturated 7-set EXISTS", r["found"] and r["exhausted"],
              f"nodes={r['nodes']} witness={r['witness']}")
        if r["found"]:
            ok, msg = verify_witness(15, r["witness"])
            check("P4: n=15 k=7 own witness verifies", ok, msg)
        for n in (19, 20):
            r = search_saturated(n, 7)
            check(f"P4: n={n} k=7 NONE exists (exhausted)", (not r["found"]) and r["exhausted"],
                  f"nodes={r['nodes']}")
    else:
        print("P4 skipped", flush=True)

    print("ALL PASS" if fails == 0 else f"FAILURES={fails}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
