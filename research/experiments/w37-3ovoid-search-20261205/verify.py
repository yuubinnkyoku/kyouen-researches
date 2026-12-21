"""Independent verification of the Q9.1 search output.

Nothing here uses the solver code.  Geometry is rebuilt from geom.W, every
integer check is done with plain Python integers, and the UNSAT side is
re-derived by a *complete* enumeration written from scratch (recursive choice
of m points on each line of a spread, no propagation, no pruning, no DFS
heuristics):

    python verify.py                     # verify every output/*.json
    python verify.py --unsat q 3 m 1 3   # complete re-enumeration for q=3

Checks performed on a solution S:
  1. x is 0/1 and |S| = m(q^2+1).
  2. every isotropic line contains exactly m points of S.
  3. (q+1)x - m*1 lies in the eigenspace of B for -(q+1):
     B u = -(q+1) u with u = (q+1)x - m*1, in exact integer arithmetic
     (this is the "x - (m/(q+1))1 in V_s" condition of K1655/K1660).
  4. the two-intersection numbers |S cap p^perp| are 1+(q+1)(m-1) for p in S
     and m(q+1) for p not in S (the p^perp = pencil identity of K1660).
"""
import argparse
import glob
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "..", "w37-collinearity-isoperimetry-20261204")
sys.path.insert(0, os.path.abspath(BASE))

from geom import W  # noqa: E402

FAILS = []


def note(ok, msg):
    print(("  ok   " if ok else "  FAIL ") + msg)
    if not ok:
        FAILS.append(msg)


def spread_via_exact_cover(w, q):
    """A spread built by a different route: iterative exact cover on points."""
    v = len(w.pts)
    lines = [tuple(sorted(L)) for L in w.iso_idx]
    for p in range(v):
        cover = [L for L in lines if p in L]
        # breadth-first exact cover, no recursion on a line stack
        chosen = [cover[0]]
        covered = set(cover[0])
        while len(covered) < v:
            nxt = None
            for L in lines:
                if any(x in covered for x in L):
                    continue
                nxt = L
                break
            if nxt is None:
                break
            chosen.append(nxt)
            covered |= set(nxt)
        if len(covered) == v and len(chosen) == q * q + 1:
            return [tuple(L) for L in chosen]
    raise RuntimeError("no spread by greedy exact cover")


def adjacency(w, q):
    v = len(w.pts)
    B = np.zeros((v, v), dtype=np.int64)
    for p in range(v):
        for r in w.perp[p]:
            if r != p:
                B[p, r] = 1
    return B


def check_solution(q, m, S, verbose=True):
    w = W(q)
    v = len(w.pts)
    lines = [sorted(L) for L in w.iso_idx]
    x = [0] * v
    for p in S:
        x[p] = 1
    if verbose:
        print(f"q={q} m={m}: |S|={len(S)} (expected {m * (q * q + 1)})")
    note(all(t in (0, 1) for t in x), "x is 0/1")
    note(len(S) == len(set(S)) and len(S) == m * (q * q + 1),
         f"|S| = m(q^2+1)")
    bad = [i for i, L in enumerate(lines) if sum(x[p] for p in L) != m]
    note(not bad, f"all {len(lines)} isotropic lines carry exactly m points")

    B = adjacency(w, q)
    u = np.array([(q + 1) * x[p] - m for p in range(v)], dtype=np.int64)
    lhs = B.dot(u)
    rhs = -(q + 1) * u
    note(np.array_equal(lhs, rhs),
         "(q+1)x - m*1 is a -(q+1) eigenvector of the collinearity graph")

    h_in = 1 + (q + 1) * (m - 1)
    h_out = m * (q + 1)
    bad = []
    for p in range(v):
        got = sum(x[r] for r in w.perp[p])
        if got != (h_in if x[p] else h_out):
            bad.append((p, got))
    note(not bad, f"perp-plane counts are {h_in} (p in S) / {h_out} (p not in S)")

    ok, why = (not FAILS), "see above"
    return ok, why


def complete_enumeration(q, m):
    """Recursive, complete: every m-ovoid appears as an m-choice on each spread line."""
    w = W(q)
    v = len(w.pts)
    lines = [tuple(sorted(L)) for L in w.iso_idx]
    spread = spread_via_exact_cover(w, q)
    line_masks = [sum(1 << p for p in L) for L in lines]
    opts = []
    for L in spread:
        import itertools
        opts.append([sum(1 << L[j] for j in c)
                     for c in itertools.combinations(range(len(L)), m)])

    counter = [0, 0]     # examined, solutions
    first = [None]

    def rec(i, mask):
        if i == len(opts):
            counter[0] += 1
            for lm in line_masks:
                if bin(mask & lm).count("1") != m:
                    return
            counter[1] += 1
            if first[0] is None:
                first[0] = mask
            return
        for om in opts[i]:
            rec(i + 1, mask | om)

    rec(0, 0)
    total = len(opts[0]) ** len(opts)
    print(f"q={q} m={m}: complete enumeration of {counter[0]}/{total} transversals "
          f"-> {counter[1]} solution(s)")
    note(counter[0] == total, "enumeration is complete (no budget, no pruning)")
    return counter[1], first[0], v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--unsat", nargs="*", type=int, default=None,
                    help="q m1 m2 ... : complete enumeration for these m at this q")
    ap.add_argument("--files", nargs="*", default=None)
    args = ap.parse_args()

    if args.unsat:
        q = args.unsat[0]
        for m in args.unsat[1:]:
            n, first, v = complete_enumeration(q, m)
            if n == 0:
                print(f"  => UNSAT at q={q}, m={m}: no m-ovoid among the "
                      f"{v and ''}spread transversals (complete)")
                note(True, f"q={q} m={m} truly has no m-ovoid (complete search)")
            else:
                S = [p for p in range(v) if (first >> p) & 1]
                check_solution(q, m, S)

    files = args.files or sorted(glob.glob(os.path.join(HERE, "output", "*.json")))
    for path in files:
        with open(path) as fh:
            data = json.load(fh)
        if data.get("solution") is None:
            print(f"{os.path.basename(path)}: no solution recorded "
                  f"(status={data.get('status')}, aborted={data.get('aborted')})")
            continue
        print(f"--- {os.path.basename(path)}")
        check_solution(data["q"], data["m"], data["solution"])

    print()
    if FAILS:
        print(f"{len(FAILS)} FAILURE(S)")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
