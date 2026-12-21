"""Exhaustive check of the only remaining 27-set pattern (case x* not in C).

Structure forced by the pair-counting identity (see SUMMARY.md):
  * a 27-point blocking set has exactly six doubled lines and no triple;
  * those six doubled lines are pairwise meeting, hence concurrent at a point x*;
  * x* in C is impossible (26-point partial ovoid > Hoffman/no-ovoid bound 25),
    so x* is not in C and the doubled lines are exactly the six lines through x*.

With x* fixed (point transitivity) the remaining freedom is: choose 2 of the 5
points != x* on each of the six lines through x* (10^6 choices).  The other 15
points of C must be off the union U (not collinear with x*) and pairwise
non-collinear, hence an independent 15-set inside
    avail = P \\ (U u {x*} u union_{p in C_onU} N(p)).
This script enumerates all 10^6 choices and checks whether any avail contains an
independent 15-set.  Exit 0 = counterexample found, 1 = none (27 impossible).
"""
from __future__ import annotations

import itertools
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
board = json.loads((HERE / "board.json").read_text(encoding="utf-8"))
lines = [tuple(L) for L in board["lines"]]
NP = 156
FULL = (1 << NP) - 1

coll = [0] * NP
for L in lines:
    m = 0
    for p in L:
        m |= 1 << p
    for p in L:
        coll[p] |= m
for p in range(NP):
    coll[p] &= ~(1 << p)


def max_independent(mask, need):
    """Return True iff the graph induced on `mask` has an independent set of size need."""
    if mask.bit_count() < need:
        return False
    verts = [p for p in range(NP) if mask >> p & 1]
    # branch and bound
    def rec(allowed, depth):
        if depth == need:
            return True
        if allowed.bit_count() < need - depth:
            return False
        # pick lowest vertex
        p = (allowed & -allowed).bit_length() - 1
        # branch: either exclude p or include p
        if rec(allowed & ~(1 << p), depth):
            return True
        return rec(allowed & ~coll[p] & ~(1 << p), depth + 1)
    return rec(mask, 0)


def main():
    t0 = time.time()
    xstar = 0
    through = [li for li, L in enumerate(lines) if xstar in L]
    assert len(through) == 6
    # each line: list of choices of 2 points among the 5 non-x* points
    choices = []
    for li in through:
        pts = [p for p in lines[li] if p != xstar]
        assert len(pts) == 5
        choices.append([(1 << a) | (1 << b) for a, b in itertools.combinations(pts, 2)])
    U = 0
    for li in through:
        for p in lines[li]:
            U |= 1 << p
    U &= ~(1 << xstar)

    configs = 0
    best_avail = 0
    best_indep = 0
    counter = None
    for combo in itertools.product(*choices):
        configs += 1
        excl = U | (1 << xstar)
        for m in combo:
            a = m.bit_length() - 1
            b = (m & (m - 1)).bit_length() - 1
            excl |= coll[a] | coll[b]
        avail = FULL & ~excl
        na = avail.bit_count()
        if na > best_avail:
            best_avail = na
        if na < 15:
            continue
        if max_independent(avail, 15):
            counter = {"combo": combo, "avail": avail}
            break
        # cheap upper bound on independence number for reporting
        if na > best_indep:
            best_indep = na
    out = {
        "xstar": xstar,
        "configurations_checked": configs,
        "max_avail_size": best_avail,
        "counterexample": None if counter is None else counter["combo"],
        "conclusion": "no 27-set in case x* not in C" if counter is None else "27-set exists",
        "seconds": round(time.time() - t0, 2),
    }
    (HERE / "caseB_exhaustive.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0 if counter is not None else 1


if __name__ == "__main__":
    raise SystemExit(main())
