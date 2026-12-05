"""Independent verification of the q=4 census, and the mechanism behind it.

Two things are checked here without trusting the MILP that produced the data.

1. Every witness in output/census_even_q4.json is re-verified against a freshly
   built W(3,4): the point set must meet all 85 isotropic lines in exactly m
   points, and the line set must have every point on exactly m of its lines.

2. Why the whole q=4 spectrum exists.  If W(3,q) contains two disjoint spreads
   then their union is a 2-cover, and complements (each point lies on q+1 = 5
   isotropic lines) give m = 3, 4, 5.  So rho(W(3,4)) >= 2 would explain every
   m at once, and the explanation would be the same spread-packing mechanism as
   K1687's q=9.  This script searches for pairwise disjoint spreads at q=4
   exhaustively and reports the largest number found.

Note why the corpus's standing conjecture cannot survive at even q: q+1 = 5 is
odd there, so m and (q+1)-m have opposite parity.  The conjecture's "only even m"
clause plus complement symmetry therefore forces every m to exist.  The clause is
an odd-q statement only.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "output")

from geom_even import build_W, form  # noqa: E402


def verify(q, m, z, A_pt, line_sets, n):
    """Exact check of both sides for one witness."""
    assert len(z) == n
    if A_pt == "point":
        # z is a point set: count on every isotropic line
        ok = all(sum(z[p] for p in L) == m for L in line_sets)
        size = sum(z)
        expect = m * (q * q + 1)
        return ok and size == expect, {"size": size, "expected": expect}
    else:
        deg = [0] * n
        for li, v in enumerate(z):
            if v:
                for p in line_sets[li]:
                    deg[p] += 1
        return all(d == m for d in deg), {"lines": sum(z), "expected": m * (q * q + 1)}


def find_spread(line_sets, n, blocked_lines=frozenset(), time_nodes=200000):
    """Exact cover: partition the n points with lines avoiding blocked_lines."""
    ls = [frozenset(L) for L in line_sets]
    nodes = [0]

    def rec(rem_pts, avail):
        if not rem_pts:
            return []
        nodes[0] += 1
        if nodes[0] > time_nodes:
            return None
        p = min(rem_pts)
        local = [li for li in avail if p in ls[li]]
        for li in local:
            if ls[li] & (set(range(n)) - rem_pts):
                continue
            a2 = frozenset(x for x in avail if not (ls[x] & ls[li]))
            r = rec(rem_pts - ls[li], a2)
            if r is not None:
                return [li] + r
        return None

    avail = frozenset(i for i in range(len(ls)) if i not in blocked_lines)
    return rec(frozenset(range(n)), avail)


def main():
    q = 4
    F, pts, idx, lines = build_W(q)
    n = len(pts)
    line_sets = [frozenset(L) for L in lines]
    all_lines = frozenset(range(len(line_sets)))
    report = {"q": q, "points": n, "lines": len(lines), "witnesses": {}}

    data = json.load(open(os.path.join(OUT, "census_even_q4.json")))
    side = data[str(q)]
    for m in range(0, q + 2):
        for name, table in (("point", side["point_side"]), ("line", side["line_side"])):
            rec = table[str(m)]
            z = rec.get("z")
            if z is None:
                report["witnesses"][f"{name}_m{m}"] = {"present": False}
                continue
            ok, info = verify(q, m, z, name, line_sets, n)
            report["witnesses"][f"{name}_m{m}"] = {"present": True, "verified": bool(ok), **info}
    # every single witness must verify
    bad = [k for k, v in report["witnesses"].items() if v.get("present") and not v["verified"]]
    report["all_witnesses_verified"] = (not bad) and all(
        v.get("present") for v in report["witnesses"].values()
    )
    report["failures"] = bad

    # Spread packing at q=4, done by enumerating spreads rather than by a single
    # greedy probe, because "no disjoint partner found" is worthless unless the
    # search exhausted.  A node cap would make None ambiguous, so the cap is
    # reported and enforced explicitly.
    ls = [frozenset(L) for L in line_sets]
    all_avail = frozenset(range(len(ls)))
    found = []
    nodes = [0]
    CAP = 400000
    exhausted = [True]

    def enum_spreads(rem_pts, avail, acc):
        nodes[0] += 1
        if nodes[0] > CAP:
            exhausted[0] = False
            return
        if not rem_pts:
            found.append(tuple(acc))
            return
        pmin = min(rem_pts)
        for li in [x for x in avail if pmin in ls[x]]:
            if ls[li] & (set(range(n)) - rem_pts):
                continue
            a2 = frozenset(x for x in avail if not (ls[x] & ls[li]))
            enum_spreads(rem_pts - ls[li], a2, acc + [li])

    enum_spreads(frozenset(range(n)), all_avail, [])
    report["spread_count"] = len(found)
    report["spread_sizes"] = sorted({len(x) for x in found})
    disjoint_pairs = 0
    for i in range(len(found)):
        for j in range(i + 1, len(found)):
            if not (set(found[i]) & set(found[j])):
                disjoint_pairs += 1
    report["spread_enumeration"] = {
        "nodes": nodes[0],
        "exhausted": exhausted[0],
        "cap": CAP,
        "disjoint_pairs": disjoint_pairs,
    }
    report["rho_at_least"] = 2 if disjoint_pairs else (1 if found else 0)

    # and the parity argument, stated as a check
    report["parity_note"] = (
        f"q+1 = {q+1} is odd at q={q}, so m and (q+1)-m have opposite parity; "
        "an 'only even m' rule plus complements therefore forces every m"
    )
    out = os.path.join(OUT, "verify_q4.json")
    json.dump(report, open(out, "w"), indent=1)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
