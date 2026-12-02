"""Fast independent check: every line of W(3,q) lies in at least one spread.

This certifies the soundness of the "spread cut" used by cpsat_tau.py
(for every line L:  sum_{p not in L} x_p >= q^2, equivalently |C cap L| <= |C| - q^2).

Implementation: bitmask exact-cover backtracking with MRV (choose the uncovered point
with the fewest admissible lines) plus a random-restart fallback.  For every line
L0 we search a spread (q^2+1 pairwise disjoint lines covering all v points) directly
containing L0, then verify the result from scratch.
"""
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cpsat_tau import build  # noqa: E402


def masks(q, pts, lines):
    n = len(pts)
    lm = [sum(1 << p for p in L) for L in lines]
    by_point = [[] for _ in range(n)]
    for i, L in enumerate(lines):
        for p in L:
            by_point[p].append(i)
    return lm, by_point


def find_spread(q, lm, by_point, n, must_include=None, rng=None, node_cap=200000):
    """Return list of line indices forming a spread, optionally containing must_include."""
    full = (1 << n) - 1
    chosen = []
    covered = 0
    if must_include is not None:
        chosen.append(must_include)
        covered = lm[must_include]
    nodes = [0]

    def rec(cov, sel):
        nodes[0] += 1
        if nodes[0] > node_cap:
            raise TimeoutError
        if cov == full:
            return list(sel)
        # MRV: uncovered point with fewest disjoint admissible lines
        rem = full & ~cov
        best = None
        bestc = None
        r = rem
        while r:
            b = r & -r
            p = b.bit_length() - 1
            r ^= b
            c = [i for i in by_point[p] if lm[i] & cov == 0]
            if bestc is None or len(c) < len(bestc):
                best, bestc = p, c
                if len(c) <= 1:
                    break
        if rng is not None:
            rng.shuffle(bestc)
        for i in bestc:
            sel.append(i)
            r = rec(cov | lm[i], sel)
            if r is not None:
                return r
            sel.pop()
        return None

    try:
        out = rec(covered, chosen)
    except TimeoutError:
        return None
    return out


def verify_spread(lm, sel, n, n_lines):
    if sel is None:
        return False
    if len(sel) != len(set(sel)):
        return False
    tot = 0
    x = 0
    for i in sel:
        if x & lm[i]:
            return False
        x |= lm[i]
    return x == (1 << n) - 1


def main():
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    t0 = time.time()
    pts, lines, _ = build(q)
    n = len(pts)
    lm, by_point = masks(q, pts, lines)
    rng = random.Random(12345)
    ok, fail = 0, []
    for iL, L in enumerate(lines):
        sel = find_spread(q, lm, by_point, n, must_include=iL, rng=rng)
        if sel is None:  # retry with a different order
            rng.shuffle(by_point[0])
            sel = find_spread(q, lm, by_point, n, must_include=iL, rng=rng, node_cap=2000000)
        if verify_spread(lm, sel, n, len(lines)):
            ok += 1
        else:
            fail.append(iL)
    out = {
        "q": q, "v": n, "n_lines": len(lines),
        "lines_known_to_lie_in_a_spread": ok,
        "failures": fail,
        "all_lines_covered": ok == len(lines),
        "spread_size": len(find_spread(q, lm, by_point, n, must_include=0) or []),
        "seconds": round(time.time() - t0, 1),
    }
    print(json.dumps(out, indent=1))
    Path(Path(__file__).resolve().parent / f"spreads_q{q}.json").write_text(
        json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
