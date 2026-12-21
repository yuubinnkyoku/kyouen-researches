"""Count the spreads of W(3,q) for small q, and test whether two are disjoint.

A spread of W(3,q) is a set of q^2+1 pairwise disjoint lines covering every point,
i.e. a 1-cover.  Two disjoint spreads give a 2-cover whose derived graph H is
bipartite, so this is the cheapest conceivable construction of a 2-cover.

The repo relies on the reading of Ball-Govaerts-Storme that a prime q admits no two
disjoint spreads of W_3(q) (recorded in K1692, used by K1687 and K1717).  This
script checks that consequence directly and exhaustively where the geometry is
small: q = 3 (40 lines) and q = 5 (156 lines).  The q = 7 spread enumeration
(400 lines, 50 per spread) is out of reach for this DFS, so nothing is claimed
there.

Enumeration is exhaustive and duplicate-free: at every step the lowest-index point
not yet covered must be covered by exactly one line of the spread, so each spread is
generated along one forced path.
"""

import json
from pathlib import Path

import numpy as np

import spectrum_mip as S

OUT = Path(__file__).parent / "output"
NODE_CAP = 5 * 10 ** 6


def spreads(q, N, line_sets):
    """All spreads of W(3,q).  Returns (set of frozensets, capped flag, nodes)."""
    n_pts = N.shape[1]
    need = q * q + 1
    by_point = {}
    for l in range(N.shape[0]):
        for p in line_sets[l]:
            by_point.setdefault(p, []).append(l)

    found = set()
    state = {"nodes": 0, "capped": False}

    def rec(chosen, covered):
        state["nodes"] += 1
        if state["nodes"] > NODE_CAP:
            state["capped"] = True
            return
        if len(chosen) == need:
            if covered.bit_count() == n_pts:
                found.add(frozenset(chosen))
            return
        target = next((p for p in range(n_pts) if not (covered >> p) & 1), None)
        if target is None:
            return
        for l in by_point[target]:
            if l in chosen:
                continue
            if any((covered >> p) & 1 for p in line_sets[l]):
                continue
            rec(chosen | {l}, covered | sum(1 << p for p in line_sets[l]))
            if state["capped"]:
                return

    rec(set(), 0)
    return found, state["capped"], state["nodes"]


def main():
    OUT.mkdir(exist_ok=True)
    report = {}
    for q in (3, 5):
        pts, lines, N = S.build(q)
        n = N.shape[0]
        line_sets = [frozenset(np.nonzero(N[l])[0].tolist()) for l in range(n)]
        found, capped, nodes = spreads(q, N, line_sets)
        print(f"q={q}: {len(found)} spreads (capped={capped}, nodes={nodes})", flush=True)

        # every spread really covers each point exactly once
        for s in list(found)[:200]:
            cnt = {}
            for l in s:
                for p in line_sets[l]:
                    cnt[p] = cnt.get(p, 0) + 1
            assert len(cnt) == N.shape[1] and set(cnt.values()) == {1}

        # disjoint pairs: use per-line incidence families with bitsets
        sp = sorted(found, key=lambda s: sorted(s))
        k = len(sp)
        containing = {}
        for i, s in enumerate(sp):
            for l in s:
                containing.setdefault(l, 0)
                containing[l] |= 1 << i
        allmask = (1 << k) - 1
        disjoint_pairs = 0
        example = None
        for i, s in enumerate(sp):
            blocked = 0
            for l in s:
                blocked |= containing.get(l, 0)
            others = allmask & ~blocked & ~(1 << i)
            if others:
                j = (others & -others).bit_length() - 1
                disjoint_pairs += 1
                if example is None:
                    example = [sorted(s), sorted(sp[j])]
        # each unordered pair counted twice above iff both directions see each other
        report[f"q{q}"] = {
            "lines": n,
            "spreads": k,
            "enumeration_capped": capped,
            "search_nodes": nodes,
            "disjoint_pairs_counted_per_spread_sum": disjoint_pairs,
            "some_spread_has_a_disjoint_partner": disjoint_pairs > 0,
            "example_disjoint_pair": example,
        }
        print(f"q={q}: spreads with a disjoint partner = {disjoint_pairs}", flush=True)
    (OUT / "spreads_small_q.json").write_text(json.dumps(report, indent=1))
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "example_disjoint_pair"}
                      for k, v in report.items()}, indent=1))


if __name__ == "__main__":
    main()
