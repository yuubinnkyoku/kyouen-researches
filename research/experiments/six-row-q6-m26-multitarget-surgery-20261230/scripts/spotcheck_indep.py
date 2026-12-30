#!/usr/bin/env python3
"""Method-disjoint independent re-verifier for the multi-target surgery runs.

For every sampled pre-filter-rejected candidate (R, A) in a run's
.rejects.jsonl: rebuild S' = seed - R + A and verify the rejection is
justified, by DIRECT construction of every curve through each uncovered
seed cell u in U setminus A:
  - lines through u and each stone of S' (normalized integer coefficients),
  - circles through u and each pair of stones of S' (exact Fraction
    circumcenters),
  counting S'-stones on each such curve. If NO curve through u carries
  >= q-1 = 5 stones of S', then u is unblocked in S', so S' is not maximal
  and the rejection is CORRECT (the engine rejected it on maximality
  grounds). If every u in U \ A IS blocked by some >=5-stone curve, the
  engine's pre-filter rejected a possibly-maximal candidate -> flagged as
  MISSED (would require full re-inspection).

Also re-verifies the run's uncovered-cell census U with the same direct
per-cell construction at seed level.

No seed curve tables, no bitmasks, no k-case split, no board-wide curve
census: disjoint method. Exact arithmetic throughout.
"""
import json, itertools, sys, math
from fractions import Fraction

Q = 6


def circum(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if d == 0:
        return None
    a2, b2, c2 = ax * ax + ay * ay, bx * bx + by * by, cx * cx + cy * cy
    return (Fraction(a2 * (by - cy) + b2 * (cy - ay) + c2 * (ay - by), d),
            Fraction(a2 * (cx - bx) + b2 * (ax - cx) + c2 * (bx - ax), d))


def blocked(cell, stones):
    """True iff some line/circle through `cell` carries >= Q-1 stones."""
    S = set(stones)
    n = len(stones)
    # lines through cell + one stone
    seen = set()
    for s in stones:
        A = s[1] - cell[1]; B = cell[0] - s[0]
        C = -(A * cell[0] + B * cell[1])
        if A < 0 or (A == 0 and B < 0):
            A, B, C = -A, -B, -C
        g = math.gcd(math.gcd(abs(A), abs(B)), abs(C)) or 1
        key = (A // g, B // g, C // g)
        if key in seen:
            continue
        seen.add(key)
        cnt = sum(1 for p in S if key[0] * p[0] + key[1] * p[1] + key[2] == 0)
        if cnt >= Q - 1:
            return True
    # circles through cell + two stones
    seen = set()
    for a, b in itertools.combinations(stones, 2):
        u = circum(cell, a, b)
        if u is None:
            continue
        r2 = (Fraction(cell[0]) - u[0]) ** 2 + (Fraction(cell[1]) - u[1]) ** 2
        key = (u[0], u[1], r2)
        if key in seen:
            continue
        seen.add(key)
        cnt = sum(1 for p in S
                  if (Fraction(p[0]) - u[0]) ** 2 + (Fraction(p[1]) - u[1]) ** 2 == r2)
        if cnt >= Q - 1:
            return True
    return False


def main():
    runfile, rejfile = sys.argv[1], sys.argv[2]
    run = json.load(open(runfile))
    BX, BY = run["board"]
    seed = set(map(tuple, run["seed"]))
    seed_list = sorted(seed)
    # 1. re-verify uncovered census U (seed level, direct construction)
    U_mine = set(map(tuple, run["uncovered"]))
    U_indep = set()
    for e in ((x, y) for x in range(BX) for y in range(BY)):
        if e in seed:
            continue
        if not blocked(e, seed_list):
            U_indep.add(e)
    u_ok = U_mine == U_indep
    print(f"[{run['label']}] U engine={sorted(U_mine)} indep={sorted(U_indep)} "
          f"{'MATCH' if u_ok else 'MISMATCH'}")
    # 2. re-verify sampled rejects
    n = ok = missed = 0
    with open(rejfile) as f:
        for line in f:
            rec = json.loads(line)
            R = set(map(tuple, rec["R"])); A = set(map(tuple, rec["A"]))
            Sp = sorted((seed - R) | A)
            n += 1
            justified = False
            for u in sorted(U_mine - A):
                if not blocked(u, Sp):
                    justified = True
                    break
            if justified:
                ok += 1
            else:
                missed += 1
                print("  FLAG: all U-cells blocked for", rec)
    verdict = "ALL CONFIRMED" if (ok == n and n > 0) else "FAILURE"
    print(f"[{run['label']}] spotcheck: {ok}/{n} sampled pre-filter rejects "
          f"confirmed not-maximal ({verdict})")
    return 0 if (u_ok and ok == n) else 1


if __name__ == "__main__":
    sys.exit(main())
