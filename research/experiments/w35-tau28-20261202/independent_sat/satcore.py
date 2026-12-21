"""Core SAT encoding for the 'spread + k extras' sweep.

Model: choose a set C with C ∩ L >= 1 for each of the 26 spread lines L, plus
extra capacity in the classes holding the prescribed extras, plus every
non-spread line hit.  Any model is a blocking set of size <= 26 + k.
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.environ["TEMP"], "pysatenv"))
from pysat.card import CardEnc, EncType  # noqa: E402
from pysat.solvers import Cadical153, Glucose4  # noqa: E402

from gq import NP, NL, LINE_SETS, LINES_THROUGH, build_spread, verify_blocking  # noqa

SPREAD = build_spread()
CLASSES = [sorted(LINE_SETS[li]) for li in SPREAD]          # 26 x 6 point ids
NCLASS = len(CLASSES)
CLASS_OF = [None] * NP
LOC = [None] * NP
for ci, pts in enumerate(CLASSES):
    for loc, p in enumerate(pts):
        CLASS_OF[p] = ci
        LOC[p] = loc
assert None not in CLASS_OF

SPREAD_SET = set(SPREAD)
NONSPREAD = [li for li in range(NL) if li not in SPREAD_SET]
assert len(NONSPREAD) == 130


def var(p):
    return p + 1


def build_cnf(extras, budget3=True):
    """Return (clauses, nv).  Capacity of a class = 1 + #extras in it."""
    assert 0 <= len(extras) <= 3, extras
    cap = Counter(CLASS_OF[e] for e in extras)
    assert max(cap.values(), default=0) <= 3
    cls = []
    nv = NP
    # (a) at least one point per spread class
    for pts in CLASSES:
        cls.append([var(p) for p in pts])
    # (b) capacity per class
    for ci, pts in enumerate(CLASSES):
        k = 1 + cap.get(ci, 0)
        if k == 1:
            for i in range(6):
                for j in range(i + 1, 6):
                    cls.append([-var(pts[i]), -var(pts[j])])
        elif k == 2:
            enc = CardEnc.atmost(lits=[var(p) for p in pts], bound=2,
                                 top_id=nv, encoding=EncType.seqcounter)
            cls.extend(enc.clauses)
            nv = max(nv, max((abs(l) for c in enc.clauses for l in c), default=nv))
        else:  # k == 3
            enc = CardEnc.atmost(lits=[var(p) for p in pts], bound=3,
                                 top_id=nv, encoding=EncType.seqcounter)
            cls.extend(enc.clauses)
            nv = max(nv, max((abs(l) for c in enc.clauses for l in c), default=nv))
    # (c) units for extras
    for e in extras:
        cls.append([var(e)])
    # (d) every non-spread line must be hit
    for li in NONSPREAD:
        c = [var(p) for p in sorted(LINE_SETS[li])]
        assert len(set(c)) == 6
        assert len({CLASS_OF[p] for p in LINE_SETS[li]}) == 6
        cls.append(c)
    return cls, nv


def make_solver(extras, name="cadical153"):
    cls, nv = build_cnf(extras)
    if name == "cadical153":
        s = Cadical153(bootstrap_with=cls, use_timer=True)
    else:
        s = Glucose4(bootstrap_with=cls, use_timer=True)
    return s, nv


def solve_extras(extras, name="cadical153"):
    s, nv = make_solver(extras, name)
    try:
        ok = s.solve()
        model = s.get_model() if ok else None
        return ok, model, s
    finally:
        pass


def model_to_set(model):
    return {p for p in range(NP) if var(p) in set(model)}


if __name__ == "__main__":
    import itertools
    import random
    import time

    # control (i): 0 extras -> must be UNSAT (no ovoid of size 26)
    t0 = time.time()
    ok, model, s = solve_extras([])
    print("0 extras (26-set):", "SAT" if ok else "UNSAT", "%.3fs" % (time.time() - t0))
    s.delete()

    # control (ii): W29's 3 extras -> must be SAT, and model must verify
    W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
           90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
    W = set(W29)
    spreadpts = {p for p in range(NP) if sum(1 for L in CLASSES if p in L) == 1}
    # extras = points of W29 not used as the class representative
    # choose representative per class = the unique W29 point if exactly one else first
    reps = []
    ex = []
    for pts in CLASSES:
        hit = [p for p in pts if p in W]
        reps.append(hit[0])
        ex.extend(hit[1:])
    print("W29: reps", len(reps), "extras", ex, "n_extras", len(ex))
    t0 = time.time()
    ok, model, s = solve_extras(ex)
    print("3 extras (W29):", "SAT" if ok else "UNSAT", "%.3fs" % (time.time() - t0))
    if ok:
        C = model_to_set(model)
        vok, miss = verify_blocking(C)
        print("  model |C| =", len(C), "blocking:", vok, "extras subset:", set(ex) <= C)
    s.delete()

    # benchmark random pairs, strict per-pair rebuild
    random.seed(0)
    pairs = []
    while len(pairs) < 60:
        a, b = random.randrange(NP), random.randrange(NP)
        if a < b:
            pairs.append((a, b))
    for name in ("cadical153",):
        t0 = time.time()
        st = Counter()
        for (a, b) in pairs:
            s, nv = make_solver([a, b], name)
            r = s.solve()
            st["SAT" if r else "UNSAT"] += 1
            s.delete()
        dt = time.time() - t0
        print(f"{name}: {len(pairs)} pairs in {dt:.2f}s  ({1000*dt/len(pairs):.2f} ms/pair) {dict(st)}")
