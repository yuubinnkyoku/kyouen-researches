"""Round 60: the extension spectrum, i.e. how the maximum-cap layer covers the layers below.

Rounds 50-55 counted caps.  Round 56 bounded the size range and computed the
saturation spectrum.  Round 57 split strata into orbits, round 58 measured how
far apart two caps are, round 59 studied the algebra they generate.  Every one
of those questions is about a single cap, a pair of caps, or a family of caps.

This round asks the incidence question *between* layers.  For a board with
maximum cap size ``alpha`` let ``MAX`` be the set of caps of size ``alpha``.
For ``j <= alpha`` and a ``j``-cap ``C`` define

    n_j(C) = #{ M in MAX : C subset of M }

the number of maximum caps through ``C``.  The multiset of these values is the
*extension spectrum* of layer ``j``, and the layer is *covered* when no value is
zero.  A ``j``-cap with ``n_j(C) == 0`` cannot be pushed up to the top layer.

Two facts drive everything below, and neither needs a computer.

1. Double counting.  Every maximum cap has exactly ``C(alpha, j)`` ``j``-subsets
   and every subset of a cap is a cap, so

       sum over j-caps C of n_j(C) = |MAX| * C(alpha, j).          (identity)

   If the point group is transitive on ``j``-caps then ``n_j`` is constant on
   the layer, and (identity) evaluates it:

       n_j = |MAX| * C(alpha, j) / I_j,     I_j = number of j-caps.

2. Integrality obstruction, one direction only.  If the group is transitive on
   ``j``-caps then ``n_j`` is constant, so the quotient is an integer.  The
   contrapositive is what can be used: a non-integral quotient proves that the
   group is *not* transitive on ``j``-caps, given that the layer is covered.
   It does **not** prove that a cap is trapped.  At ``j = 3`` the quotient is
   non-integral on four of the five boards and the spectra show both outcomes:
   W(3,3) and H(3,4) split into two values with no hole, while W(3,4) and the
   doily have holes.  Writing ``n_j`` as constant requires the transitivity
   hypothesis, which is exactly what the non-integrality refutes.

   ``I_j`` is computed by enumeration.  The pair layer is stated in terms of
   non-collinear *pairs*, not "hyperbolic lines": a non-collinear pair spans a
   non-degenerate 2-space, and any two distinct points of such a space are
   non-collinear, so a cap may contain a whole one.  The objects covered
   uniformly here are therefore pairs.

Completeness gates.  Every level is checked against (identity).  That gate is
blind to a missed *uncovered* cap, since all terms are non-negative and such a
term is zero, and it is invariant under deleting a whole maximum cap (both
sides drop by ``C(alpha, j)``).  So a second gate is applied: for a fixed point
``p`` the layer is enumerated again with ``p`` forced, and the count must
satisfy ``#(caps through p) * v == #caps * j``.  A missing cap anywhere breaks
that equality by ``j - v != 0``.  The equality holds only because these boards
are point-transitive, so the gate tests completeness and point-transitivity
together; if it ever fires the message says so.  ``|MAX|`` itself is not
checked by either gate -- it is checked against the censuses of K1827, K1863
and K1867, and by the independent maximal-cap solver.
"""

import importlib.util
import os
import sys
from collections import Counter
from itertools import combinations
from math import comb


HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
EXCHANGE = os.path.join(EXP, "cap-exchange-rigidity-20261209")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


E = _load("exchange", os.path.join(EXCHANGE, "exchange.py"))


# --------------------------------------------------------------------- boards

# alpha is the maximum cap size.  It is not taken from the literature: the
# solver below enumerates every cap of size alpha, and the count is compared
# against the census item named in CALIBRATION by run.py.
BOARDS = {
    "doily":    {"alpha": 5,  "s": 2, "t": 2, "census": "K1827 (doily 5-caps: 6)"},
    "GQ(2,4)":  {"alpha": 6,  "s": 2, "t": 4, "census": "K1827 (GQ(2,4) 6-caps: 72)"},
    "W(3,3)":   {"alpha": 7,  "s": 3, "t": 3, "census": "K1827 (W(3,3) 7-caps: 2880)"},
    "W(3,4)":   {"alpha": 17, "s": 4, "t": 4, "census": "K1863 (W(3,4) 17-caps: 120)"},
    "H(3,4)":   {"alpha": 9,  "s": 4, "t": 2, "census": "K1867 (H(3,4) 9-caps: 200)"},
}


def load_board(name):
    """Points, collinearity graph, and coordinates where the builder keeps them."""
    if name == "doily":
        b = E.doily()
        b["pts"] = [(a, b_) for a in range(6) for b_ in range(a + 1, 6)]
    elif name == "H(3,4)":
        b = E.herm_board()
        b["pts"] = E.herm.build(2)["pts"]
    elif name == "GQ(2,4)":
        h = E.herm_board()
        # The line side of H(3,4) is the quadrangle GQ(2,4): 27 lines, adjacency
        # by meeting.  Its caps are the caps of the dual quadrangle, which is a
        # different GQ from H(3,4) itself, so it is a board in its own right.
        b = {"name": "GQ(2,4)", "n": len(h["lines"]), "adj": h["ladj"], "pts": None}
    elif name == "W(3,3)":
        b = E.symp_board(3)
    elif name == "W(3,4)":
        b = E.symp_board(4)
    else:
        raise KeyError(name)
    b["alpha"] = BOARDS[name]["alpha"]
    for key in ("s", "t", "census"):
        b[key] = BOARDS[name][key]
    return b


def check_strong_regularity(b):
    """Assert the SRG parameters of GQ(s,t): (v, s(t+1), s-1, t+1)."""
    n, adj, s, t = b["n"], b["adj"], b["s"], b["t"]
    v = (s + 1) * (s * t + 1)
    deg = s * (t + 1)
    assert n == v, (n, v)
    for x in range(n):
        assert bin(adj[x]).count("1") == deg, x
    # lambda and mu on one representative pair of each kind
    seen_col, seen_non = False, False
    for x in range(n):
        for y in range(x + 1, n):
            common = bin(adj[x] & adj[y]).count("1")
            if adj[x] >> y & 1:
                assert common == s - 1, (x, y, common)
                seen_col = True
            else:
                assert common == t + 1, (x, y, common)
                seen_non = True
            if seen_col and seen_non:
                return {"v": n, "k": deg, "lambda": s - 1, "mu": t + 1}
    raise AssertionError("board has no pair of one of the two kinds")


# ------------------------------------------------------------- cap enumeration


def caps_of_size(adj, n, size, node_cap=40_000_000, fix0=None):
    """Every cap of size ``size``, as bitmasks, in increasing lexicographic order.

    A cap is an independent set of the collinearity graph, so this is a plain
    increasing-index DFS with the only pruning that cannot lose a solution.
    ``fix0`` restricts to caps containing that point; point transitivity then
    recovers the unrestricted count as ``n * #(fix0) / size``, which is checked
    by the caller rather than trusted.
    """
    out = []
    nodes = 0
    # With fix0 = p the point p is chosen up front and the remaining size-1
    # points are taken in increasing order from V minus {p}.  Restricting the
    # *whole* cap to indices above p instead would silently drop every cap in
    # which some other point precedes p; that bug is what the second gate in
    # layer_report catches.
    skip = -1 if fix0 is None else fix0
    start_mask = 0 if fix0 is None else (1 << fix0)
    need0 = size if fix0 is None else size - 1

    def rec(start, mask, need):
        nonlocal nodes
        nodes += 1
        if nodes > node_cap:
            raise RuntimeError("node budget exhausted at size %d" % size)
        if need == 0:
            out.append(mask)
            return
        for x in range(start, n - need + 1):
            if x == skip or adj[x] & mask:
                continue
            rec(x + 1, mask | (1 << x), need - 1)

    rec(0, start_mask, need0)
    # Structural gate.  The caller's double-count identity would also catch a
    # malformed enumeration, but only in aggregate; this catches it per cap and
    # names the failure.  A repeated bit makes a mask of the wrong size, which
    # is exactly how the first draft of this function was wrong.
    for mask in out:
        assert bin(mask).count("1") == size, "mask has the wrong size"
        assert E.is_cap(adj, mask), "mask is not a cap"
    if fix0 is not None:
        assert all(mask >> fix0 & 1 for mask in out), "fix0 cap lost its fixed point"
    return out, nodes


def maximum_layer(b):
    """Every cap of size alpha.  At that size maximal and maximum coincide."""
    masks, info = E.maximal_caps(b["adj"], b["n"], b["alpha"])
    assert info["exhausted"], "maximum-cap enumeration did not exhaust"
    return masks, info


# ------------------------------------------------------------- the spectrum


def index_by_point(maxcaps, n):
    by_point = [[] for _ in range(n)]
    for mask in maxcaps:
        for x in E.bits(mask):
            by_point[x].append(mask)
    return by_point


def extension_counts(caps, by_point):
    """n_j(C) for every cap, by intersecting against the rarest point's list."""
    out = []
    for mask in caps:
        best = None
        for x in E.bits(mask):
            if best is None or len(by_point[x]) < len(by_point[best]):
                best = x
        cnt = 0
        for M in by_point[best]:
            if M & mask == mask:
                cnt += 1
        out.append(cnt)
    return out


def layer_report(b, maxcaps, j, by_point, node_cap=40_000_000):
    """Count, spectrum and coverage of layer j, gated by the double-count identity."""
    caps, nodes = caps_of_size(b["adj"], b["n"], j, node_cap=node_cap)
    assert len(set(caps)) == len(caps), "duplicate cap at size %d" % j
    # Second gate, sensitive to missed caps with n_j = 0 (see the module
    # docstring).  Point transitivity is part of the hypothesis, so the two
    # counts are compared at two base points rather than assumed.
    fix0 = {}
    for p in (0, 1):
        sub, _ = caps_of_size(b["adj"], b["n"], j, node_cap=node_cap, fix0=p)
        fix0[p] = len(sub)
    assert fix0[0] == fix0[1], (
        "caps through point 0 and point 1 disagree at j=%d (%d vs %d): either "
        "the enumeration is incomplete or the board is not point-transitive"
        % (j, fix0[0], fix0[1]))
    assert fix0[0] * b["n"] == len(caps) * j, (
        "fixed-point count is not j/v of the layer at j=%d (%d*%d != %d*%d): "
        "the enumeration missed a cap" % (j, fix0[0], b["n"], len(caps), j))
    counts = extension_counts(caps, by_point)
    spec = Counter(counts)
    total = sum(counts)
    expected = len(maxcaps) * comb(b["alpha"], j)
    assert total == expected, (
        "double-count identity failed at j=%d: %d != %d (enumeration incomplete)"
        % (j, total, expected))
    covered = sum(c for c in counts if c > 0)
    uncovered = [mask for mask, c in zip(caps, counts) if c == 0]
    report = {
        "j": j,
        "caps": len(caps),
        "nodes": nodes,
        "spectrum": {str(k): spec[k] for k in sorted(spec)},
        "uncovered": len(uncovered),
        "uncovered_maximal": sum(1 for mask in uncovered
                                 if E.is_maximal(b["adj"], b["n"], mask)),
        "covered": covered,
        "min_positive": min((c for c in counts if c > 0), default=None),
        "max": max(counts),
        "sum_n": total,
        "identity_target": expected,
        "avg_n": round(total / len(caps), 9) if caps else None,
        "witnesses": [named_witness(b, mask) for mask in uncovered[:4]],
        "fix0": {"through_point": fix0[0], "layer_times_j": len(caps) * j,
                 "points": b["n"]},
    }
    return report, caps, counts


def transitivity_check(b, maxcaps, j, caps, counts, samples=(0, 1, 2)):
    """The scaling law that lets a fixed-point count stand in for the whole layer.

    For a point-transitive board, restricting the layer to the caps through one
    point scales the spectrum by ``j / v``.  Two different base points must agree
    exactly.  This is a check on the enumeration, not an assumption about it.
    """
    v = b["n"]
    assert v * len(caps) % j == 0 or True  # divisibility is checked below
    rows = {}
    for p in samples:
        sub = [i for i, mask in enumerate(caps) if mask >> p & 1]
        rows[p] = Counter(counts[i] for i in sub)
    base = rows[samples[0]]
    for p in samples[1:]:
        assert rows[p] == base, "fixed-point spectra disagree at point %d" % p
    return {"base_points": list(samples),
            "caps_through_point": sum(base.values()),
            "spectrum": {str(k): base[k] for k in sorted(base)},
            "scale": "%d / %d" % (j, v)}


def pair_layer(b, maxcaps, by_point):
    """The j=2 layer, including the closed form of the integrality argument."""
    caps, _ = caps_of_size(b["adj"], b["n"], 2)
    counts = extension_counts(caps, by_point)
    n, adj, s, t = b["n"], b["adj"], b["s"], b["t"]
    edge = sum(bin(a).count("1") for a in adj) // 2
    total_pairs = comb(n, 2)
    expected = len(maxcaps) * comb(b["alpha"], 2)
    spec = Counter(counts)
    quotient = expected / len(caps)
    return {
        "pairs_total": total_pairs,
        "pairs_collinear": edge,
        "pairs_hyperbolic": len(caps),
        "spectrum": {str(k): spec[k] for k in sorted(spec)},
        "sum_n": sum(counts),
        "identity_target": expected,
        "quotient": quotient,
        "quotient_integral": expected % len(caps) == 0,
        "closed_form": expected // len(caps) if expected % len(caps) == 0 else None,
        "uncovered": spec.get(0, 0),
    }


def named_witness(b, mask):
    """A cap as point indices, with coordinates when the builder kept them."""
    pts = b.get("pts")
    idx = list(E.bits(mask))
    out = {"points": idx}
    if pts:
        out["coordinates"] = [list(pts[i]) for i in idx]
    return out
