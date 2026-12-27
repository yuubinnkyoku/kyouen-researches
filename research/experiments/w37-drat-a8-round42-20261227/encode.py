#!/usr/bin/env python3
r"""Round42: exact CNF for fixed-crosser normalized partial-spread trade, main target a=8.

Fixed tuple K = 8 crossers (idx of round25 enumeration).
Direct selection encoding:
  x_l (l in Skew0 = lines skew to line0, 343): l is in P (besides line0).
  y_l (l in C12 = skew to line0 and every crosser; m=|C12| varies by tuple): l is in N_extra.
Auxiliary variables only from the cardinality encoders; they are pure Tseitin
extensions and are ignored in model decoding.

Constraints (see README/REPORT for the soundness/completeness proof):
  A. For every p in Z0 = union(K) \ line0: exactly one x_l through p.
  B. sum_{l in Skew0} x_l = a-1.
  C. For every p outside line0 u Z0 (336 points):
       AMO over the 7 x-lines through p;
       AMO over the y-lines (C12) through p;
       x_l -> OR_{y_m through p} y_m for every x-line l through p;
       y_m -> OR_{x_l through p} x_l for every y-line m through p.
  D. For every l in C12: not (x_l and y_l).
  E. sum_{l in C12} y_l = a-8.  (Implied by A-D, retained as redundant propagation aid.)

Target8 (round42 main, generalized from tracked round41): bounds
target-1=7 for x and target-8=0 for y.  PySAT's mtotalizer with bound 0 emits
exactly one unit clause not(y_l) and zero auxiliaries per y literal, so the
y block reduces to the m unit clauses and nv=base_nv.
Target9 (tracked round41 main, retained as a byte regression): bounds 8/1.
Target10 (tracked round40 main, retained as a byte regression): bounds 9/2.
Target11 (tracked round39 main): bounds 10/3, retained as a byte regression.
Target12 (tracked round38 main): bounds 11/4, retained as a byte regression.
Target13 (tracked round37 main): bounds 12/5, retained as a byte regression.
Target14 (tracked round36 main): bounds 13/6, retained as a byte regression.
Target15 (tracked round35 main): bounds 14/7, retained as a byte regression.
Target16 (tracked round34 main): bounds 15/8, retained as a byte regression.
Target17 (tracked round33 main): bounds 16/9, retained as a byte regression.
Target18 (tracked round32 main): bounds 17/10, retained as a byte regression.
Target19 reproduces the tracked round31 encoder bytes as a reference regression;
Target20 reproduces the corrected tracked round29 encoder as a reference regression;
target22 reproduces the tracked round28 encoder; target23 reproduces the tracked
round27 encoder; target24 is the SAT positive control.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import itertools
import json
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261207"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q

# Round25/round24/round27 tuple ordering: fixed first three + 22..28,29..35,36..42,43..49,50..56
TUPLE_INDICES = (0, 7890)


@lru_cache(maxsize=1)
def get_geom():
    pts, raw = Q.geometry(7)
    lines = [tuple(sorted(L)) for L in raw]
    assert len(pts) == 400 and len(lines) == 400 and all(len(L) == 8 for L in lines)
    return lines


# Cached cardinality blocks (pure function of the number of y-lines and bound).
# Variable layout (round27 optimized layout, used for the full-run certificates):
#   1..343          x_l for l in Skew0 (fixed across all tuples)
#   344..XTOP       auxiliaries of the x-cardinality totalizer (fixed for a given target)
#   XTOP+1..XTOP+m  y_l for the m = |C12| lines of this tuple (sorted line id)
#   after that      auxiliaries of the y-cardinality totalizer
_CARD_X = {}
_CARD_Y = {}


def _card_templates(target):
    """Return (clauses, top) for the x-cardinality bound target-1, cached per target.
    target=8 gives bound7 (round42 a8 main), target=9 gives bound8 (tracked round41 reference),
    target=12 gives bound11 (round38 a12 main), target=13 gives bound12 (tracked round37 a13 reference),
    target=14 gives bound13 (tracked round36 a14 reference),
    target=15 gives bound14 (tracked round35 a15 reference),
    target=16 gives bound15 (tracked round34 a16 reference),
    target=17 bound16 (round33 a17 reference),
    target=18 bound17 (round32 a18 reference),
    target=19 gives bound18 (round31 a19 main), target=20 bound19 (tracked round29),
    target=22 the tracked round28 block, target=23 the tracked round27 block,
    target=24 the positive-control block."""
    from pysat.card import CardEnc, EncType
    if target not in _CARD_X:
        c = CardEnc.equals(lits=list(range(1, 344)), bound=target - 1, top_id=343,
                           encoding=EncType.mtotalizer)
        _CARD_X[target] = ([list(cl) for cl in c.clauses], c.nv)
    return _CARD_X[target]


def crossers_for_idx(idx):
    assert 0 <= idx < 16807
    e = 50 + idx % 7
    idx //= 7
    d = 43 + idx % 7
    idx //= 7
    c = 36 + idx % 7
    idx //= 7
    b = 29 + idx % 7
    idx //= 7
    a = 22 + idx % 7
    return [1, 13, 19, a, b, c, d, e]


def build_instance(target, idx, encoding="mtotalizer"):
    from pysat.card import CardEnc, EncType
    lines = get_geom()
    cross = crossers_for_idx(idx)
    line0 = set(lines[0])
    Lset = [set(L) for L in lines]
    assert len(set(cross)) == 8 and 0 not in cross
    for i, a in enumerate(cross):
        for b in cross[i + 1:]:
            assert not (Lset[a] & Lset[b]), "crossers not pairwise skew"
    for c in cross:
        assert len(Lset[c] & line0) == 1
    Z0 = set()
    for c in cross:
        Z0 |= Lset[c]
    Z0 -= line0
    assert len(Z0) == 56
    skew0 = [l for l in range(400) if l != 0 and not (Lset[l] & line0)]
    C12 = [l for l in skew0 if all(not (Lset[l] & Lset[c]) for c in cross)]
    assert len(skew0) == 343
    pos = [l for l in skew0 if Lset[l] & Z0]
    # General-identity check: C12 is exactly the set of r=0 lines among Skew0.
    assert set(C12) == set(skew0) - set(pos)
    assert all(not (Lset[l] & Z0) for l in C12)
    outside = [p for p in range(400) if p not in Z0 and p not in line0]
    assert len(outside) == 336
    NC12 = set(C12)
    assert set(C12) <= set(skew0)
    for l in C12:
        assert not (Lset[l] & (Z0 | line0))

    # Variable numbering: x lines (1..343), cached x-cardinality auxiliaries,
    # then y lines, then y-cardinality auxiliaries.
    from pysat.card import CardEnc, EncType
    assert target in (8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24), "target8 is the round42 main run; target9 tracked round41 reference; target10 tracked round40 reference; target11 tracked round39 reference; target12 tracked round38 reference; target13 tracked round37 reference; target14 tracked round36 reference; target15 tracked round35 reference; target16 tracked round34 reference; target17 tracked round33 reference; target18 tracked round32 reference; target19 tracked round31 reference; target20 round29 reference; target22 round28 reference; target23 round27 reference; target24 positive control"
    x_bound = target - 1
    y_bound = target - 8
    if target == 8:
        assert x_bound == 7 and y_bound == 0, "a8 bounds must be x=7, y=0 (|P|=1+7=8, |N|=8+0=8)"
    if target == 9:
        assert x_bound == 8 and y_bound == 1, "a9 bounds must be x=8, y=1 (|P|=1+8=9, |N|=8+1=9)"
    if target == 10:
        assert x_bound == 9 and y_bound == 2, "a10 bounds must be x=9, y=2 (|P|=1+9=10, |N|=8+2=10)"
    if target == 11:
        assert x_bound == 10 and y_bound == 3, "a11 bounds must be x=10, y=3 (|P|=1+10=11, |N|=8+3=11)"
    if target == 12:
        assert x_bound == 11 and y_bound == 4, "a12 bounds must be x=11, y=4 (|P|=1+11=12, |N|=8+4=12)"
    if target == 13:
        assert x_bound == 12 and y_bound == 5, "a13 bounds must be x=12, y=5 (|P|=1+12=13, |N|=8+5=13)"
    if target == 14:
        assert x_bound == 13 and y_bound == 6, "a14 bounds must be x=13, y=6 (|P|=1+13=14, |N|=8+6=14)"
    if target == 15:
        assert x_bound == 14 and y_bound == 7, "a15 bounds must be x=14, y=7 (|P|=1+14=15, |N|=8+7=15)"
    if target == 16:
        assert x_bound == 15 and y_bound == 8, "a16 bounds must be x=15, y=8 (|P|=1+15=16, |N|=8+8=16)"
    if target == 17:
        assert x_bound == 16 and y_bound == 9, "a17 bounds must be x=16, y=9 (|P|=1+16=17, |N|=8+9=17)"
    if target == 18:
        assert x_bound == 17 and y_bound == 10, "a18 bounds must be x=17, y=10 (|P|=1+17=18, |N|=8+10=18)"
    if target == 19:
        assert x_bound == 18 and y_bound == 11, "a19 bounds must be x=18, y=11 (|P|=1+18=19, |N|=8+11=19)"
    if target == 20:
        assert x_bound == 19 and y_bound == 12, "a20 bounds must be x=19, y=12"
    xclauses, xtop = _card_templates(target)
    assert len(skew0) == 343
    xvar = {}
    for i, l in enumerate(skew0, start=1):
        xvar[l] = i
    ystart = xtop + 1
    m = len(C12)
    yvar = {l: ystart + j for j, l in enumerate(C12)}
    base_nv = xtop + m

    clauses = []
    kind_counts = {}

    def add(cl, kind):
        assert cl and all(isinstance(v, int) and v != 0 for v in cl)
        clauses.append(list(cl))
        kind_counts[kind] = kind_counts.get(kind, 0) + 1

    # A. Z0 exact cover by positive x lines.
    for p in sorted(Z0):
        cand = [xvar[l] for l in pos if p in Lset[l]]
        assert len(cand) == 7, (p, cand)
        add(cand, "A_atleast1_Z0")
        for u, v in itertools.combinations(cand, 2):
            add([-u, -v], "A_atmost1_Z0")

    # C. Outside point constraints.
    for p in outside:
        xs = [l for l in skew0 if p in Lset[l]]
        ys = [l for l in C12 if p in Lset[l]]
        assert len(xs) == 7, (p, xs)
        assert set(ys) <= set(xs)
        # ys may be empty for some crosser tuples; the clauses below then
        # force every x-line through p to be false (unit [-x_l]), which is the
        # correct incidence equality 0 = 0 at such a point.
        xv = [xvar[l] for l in xs]
        yv = [yvar[l] for l in ys]
        for u, v in itertools.combinations(xv, 2):
            add([-u, -v], "C_AMO_x_outside")
        for u, v in itertools.combinations(yv, 2):
            add([-u, -v], "C_AMO_y_outside")
        for l in xs:
            # x_l -> OR of y through p
            add([-xvar[l]] + yv, "C_x_imp_ORy")
        for l in ys:
            # y_l -> OR of x through p
            add([-yvar[l]] + xv, "C_y_imp_ORx")

    # D. P and N line sets disjoint.
    for l in C12:
        add([-xvar[l], -yvar[l]], "D_not_x_and_y")

    base_clause_count = len(clauses)
    assert encoding == "mtotalizer", "optimized layout currently caches mtotalizer only"
    # B. exact |P|-1 = target-1 x lines (11 for target12, 12 for target13, 13 for target14, 14 for target15, 15 for target16, 16 for target17, 17 for target18, 18 for target19, 19 for target20). Cached block, fixed variables.
    clauses.extend([list(c) for c in xclauses])
    # E. exact target-8 y lines among the m C12 lines (0 for target8: m unit clauses, no aux; 4 for target12, 5 for target13, 6 for target14, 7 for target15, 8 for target16, 9 for target17, 10 for target18, 11 for target19, 12 for target20); cached by target,m,y layout.
    key = (target, m, ystart, base_nv)
    if key not in _CARD_Y:
        c2 = CardEnc.equals(lits=[yvar[l] for l in C12], bound=y_bound,
                            top_id=base_nv, encoding=EncType.mtotalizer)
        _CARD_Y[key] = ([list(cl) for cl in c2.clauses], c2.nv - base_nv)
    yclauses, yaux = _CARD_Y[key]
    clauses.extend([list(c) for c in yclauses])
    top = base_nv + yaux
    meta = dict(
        target=target, idx=idx, crossers=cross, encoding=encoding,
        nv=top, base_nv=base_nv, nclauses=len(clauses),
        base_clauses=base_clause_count, card_x=(xtop - 343, len(xclauses)),
        card_y=(yaux, len(yclauses)), c12_count=m, ystart=ystart, xtop=xtop,
        x_aux_range=[344, xtop], y_aux_range=[base_nv + 1, top],
        kind_counts=kind_counts,
        xvar={str(k): v for k, v in xvar.items()},
        yvar={str(k): v for k, v in yvar.items()},
        skew0=skew0, C12=C12, Z0=sorted(Z0), outside=outside,
    )
    return clauses, meta


def decode_model(model, meta):
    """Project a SAT model to (P,N) line sets. Aux vars ignored."""
    true = {abs(v) for v in model if v > 0}
    xvar = {int(k): v for k, v in meta["xvar"].items()}
    yvar = {int(k): v for k, v in meta["yvar"].items()}
    P = sorted([0] + [l for l, v in xvar.items() if v in true])
    N = sorted(list(meta["crossers"]) + [l for l, v in yvar.items() if v in true])
    return P, N


def write_dimacs(path, clauses, nv):
    with open(path, "w", newline="\n") as f:
        f.write("p cnf %d %d\n" % (nv, len(clauses)))
        for c in clauses:
            f.write(" ".join(map(str, c)) + " 0\n")


def write_meta(path, meta, extra=None):
    d = dict(meta)
    if extra:
        d.update(extra)
    Path(path).write_text(json.dumps(d, indent=1) + "\n")


if __name__ == "__main__":
    target = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    idx = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    encoding = sys.argv[3] if len(sys.argv) > 3 else "mtotalizer"
    out = sys.argv[4] if len(sys.argv) > 4 else str(HERE / f"a{target}_idx{idx}_{encoding}.cnf")
    clauses, meta = build_instance(target, idx, encoding)
    write_dimacs(out, clauses, meta["nv"])
    print(json.dumps({k: meta[k] for k in ("target", "idx", "crossers", "encoding", "nv", "base_nv", "nclauses", "base_clauses", "card_x", "card_y", "kind_counts")}))
    print("DIMACS", out)
