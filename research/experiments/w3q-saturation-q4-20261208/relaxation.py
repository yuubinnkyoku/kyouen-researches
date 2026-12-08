"""Is the inclusion-exclusion system enough to exclude a size?

For a maximal cap C of W(3,q) with |C| = k, the profile n_t (points outside C
adjacent to exactly t members) always satisfies

    sum_t n_t        = v - k
    sum_t t n_t      = k (q^2 + q)
    sum_t C(t,2) n_t = (q+1) C(k,2)

with 1 <= t <= q+1, and the NEGATIVE direction is a proof: if there is no
non-negative integer solution then no maximal cap of size k exists.  Round 53
used exactly this at k = q+1, where the solution is unique (all mass on
t = q+1) and forces the cap to be a non-degenerate 2-space.

This script reports, for every k, whether the system is feasible.  It is the
honest measure of how far the identities reach: they are feasible at every
*gap* size too, so the second stratum cannot be settled this way.  That is why
the spectrum-shape conjecture needs an argument beyond inclusion-exclusion.
"""

import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def solutions(q, k, limit=3):
    v = (q + 1) * (q * q + 1)
    N0, N1, N2 = v - k, k * (q * q + q), (q + 1) * k * (k - 1) // 2
    out = []
    a = [0] * (q + 2)

    def rec(t, s0, s1, s2):
        if len(out) >= limit:
            return
        if t == q + 2:
            a1 = N0 - s0
            if a1 >= 0 and s1 + a1 == N1 and s2 == N2:
                out.append((a1,) + tuple(a[2:q + 2]))
            return
        w1, w2 = t, t * (t - 1) // 2
        c = 0
        while s0 + c <= N0 and s1 + w1 * c <= N1 and s2 + w2 * c <= N2:
            a[t] = c
            rec(t + 1, s0 + c, s1 + w1 * c, s2 + w2 * c)
            if len(out) >= limit:
                return
            c += 1

    rec(2, 0, 0, 0)
    return out


# sizes known to be absent (gap) and known to be attained, per q
GAP = {2: [4], 3: [5, 6], 4: [6, 7, 8], 5: [7, 8, 9, 10], 7: [9, 10, 11, 12]}
ATTAINED = {2: [3, 5], 3: [4, 7], 4: [5, 9, 11, 13, 17], 5: [6, 11, 14, 15, 16, 17, 18]}
# Rows are indexed by k; the entries are the first feasible profiles found.


def main():
    os.makedirs(OUT, exist_ok=True)
    res = {}
    for q in sorted(GAP):
        rows = {}
        for k in sorted(set(GAP[q]) | set(ATTAINED.get(q, [])) | {q + 1}):
            sol = solutions(q, k)
            rows[str(k)] = {"feasible": bool(sol),
                            "known": "absent" if k in GAP[q] else "attained",
                            "example": [list(map(int, s)) for s in sol[:1]]}
        res[str(q)] = rows
    path = os.path.join(OUT, "relaxation.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, sort_keys=True, indent=2)
        fh.write("\n")
    for q in sorted(res):
        bad = [k for k, r in res[q].items()
               if r["known"] == "absent" and not r["feasible"]]
        print("q=%s gap sizes all feasible=%s  certificate sizes=%s"
              % (q, not bad, bad), flush=True)


if __name__ == "__main__":
    main()
