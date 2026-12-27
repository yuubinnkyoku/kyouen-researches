#!/usr/bin/env python3
"""Solver-free, model-free direct geometry enumeration for fixed R=T42.

K3553 cites two computational enumerations of the fixed-R(D0) all-solution
problem (CP-SAT on the round31 direct model, and a pure-Python exact-cover DFS
on that reduced model).  This audit does not use either model: it enumerates
all 42-line partial spreads A contained in supp(R), disjoint from R, directly
from clean-room W(3,7) point/line incidence.  Equal incidence is automatic for
a partial spread contained in the 336-point support of R.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import json
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
R31 = ROOT / "research/experiments/w37-a42-restricted-trade-round31-20261227"
TRACKED_WORKER = ROOT / "research/experiments/w37-a42-spread-exchange-round32-20261227"


def main():
    t0 = time.time()
    raw = json.loads(PACK.read_text(encoding="utf-8"))
    spreads = [sum(1 << int(l) for l in s) for s in raw["spreads"]]
    S0 = spreads[8]
    D = [0, 57, 126, 188, 250, 263, 325, 387]
    Dmask = sum(1 << l for l in D)
    assert (S0 & Dmask) == Dmask
    Rmask = S0 ^ Dmask
    R = [l for l in range(400) if (Rmask >> l) & 1]
    assert len(R) == 42
    wl = json.loads((R31 / "witness_lines.json").read_text())
    assert R == sorted(wl["R"]), "pack-derived R does not match tracked canonical R"

    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    geo = wplane.build(7)
    lines = [tuple(sorted(int(p) for p in L)) for L in geo["iso_lines"]]
    lpm = [sum(1 << p for p in L) for L in lines]
    full = (1 << 400) - 1
    supp = 0
    for r in R:
        assert (supp & lpm[r]) == 0  # R lines are pairwise disjoint inside S0
        supp |= lpm[r]
    assert supp.bit_count() == 336
    # Also cross-check support = complement of D-lines' points.
    dpts = 0
    for d in D:
        dpts |= lpm[d]
    assert dpts.bit_count() == 64 and (supp & dpts) == 0 and (supp | dpts) == full

    # Every line that can occur in a partial spread A supported exactly on supp:
    # its 8 points must all lie in supp.  Exclude R itself (disjoint sides).
    Rset = set(R)
    cand = [l for l in range(400) if l not in Rset and (lpm[l] & ~supp) == 0]
    # Candidates meeting D-lines' points cannot be contained in supp anyway.
    by_point = [[] for _ in range(400)]
    for l in cand:
        for p in lines[l]:
            assert (supp >> p) & 1
            by_point[p].append(l)
    out = {
        "S0_tracked_index": 8,
        "D": D,
        "R": R,
        "R_matches_tracked_witness_lines": True,
        "support_points": supp.bit_count(),
        "candidate_lines_fully_inside_supp_excluding_R": len(cand),
        "candidate_lines": cand,
        "method": "direct point-incidence exact cover DFS over candidate lines (not the round31 F49 model)",
        "node_cap": None,
        "nodes": 0,
        "dead_ends": 0,
        "solutions": [],
        "capped": False,
    }
    sols = []
    chosen = []

    def dfs(covered):
        out["nodes"] += 1
        if covered == supp:
            assert len(chosen) == 42
            sols.append(sorted(chosen))
            return
        # Pick uncovered support point with fewest still-compatible candidates.
        unc = supp & ~covered
        best_opts = None
        x = unc
        while x:
            lb = x & -x
            p = lb.bit_length() - 1
            x ^= lb
            opts = [l for l in by_point[p] if (lpm[l] & covered) == 0]
            if not opts:
                out["dead_ends"] += 1
                return
            if best_opts is None or len(opts) < len(best_opts):
                best_opts = opts
                if len(opts) == 1:
                    break
        for l in best_opts:
            chosen.append(l)
            dfs(covered | lpm[l])
            chosen.pop()

    dfs(0)
    # Independent direct validation of each found A against clean-room geometry.
    # The tracked worker's common.py expects `quotient` already importable.
    sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
    sys.path.insert(0, str(TRACKED_WORKER))
    import common as CVER
    verified = []
    for A in sols:
        Amask = sum(1 << l for l in A)
        assert Amask.bit_count() == 42 and (Amask & Rmask) == 0
        cov = 0
        for l in A:
            assert (cov & lpm[l]) == 0
            cov |= lpm[l]
        assert cov == supp
        v = CVER.verify(A, R, lines, None)
        assert v["ok"] and v["partial_spread"] and v["equal_incidence"]
        assert v["incidence_hist"] == {"0": 64, "1": 336}
        assert v["component_sizes"] == [[42, 42]] and v["indecomposable"]
        verified.append({"A": A, "valid": True})
        out["solutions"].append({
            "A": A,
            "common_verify": {k: v[k] for k in ["a", "sizes", "ok", "partial_spread", "equal_incidence",
                                                  "incidence_hist", "n2", "bipartite_edges", "component_sizes", "indecomposable"]},
        })
    # Match the direct-geometry solutions to tracked spreads V with V cap S0=D.
    out["tracked_spreads_containing_D"] = [i for i, S in enumerate(spreads) if (S & Dmask) == Dmask]
    expected = {}
    for v in out["tracked_spreads_containing_D"]:
        if v == 8:
            continue
        A = [l for l in range(400) if ((spreads[v] & ~S0) >> l) & 1]
        assert len(A) == 42
        expected[v] = sorted(A)
    out["expected_A_sides_from_tracked_spreads"] = {str(v): A for v, A in expected.items()}
    sol_tuples = {tuple(A) for A in sols}
    exp_tuples = {tuple(A) for A in expected.values()}
    out["solutions_equal_tracked_V_minus_S0"] = sol_tuples == exp_tuples
    out["solution_count"] = len(sols)
    out["solution_source_by_tracked_V"] = {}
    for v, A in expected.items():
        out["solution_source_by_tracked_V"][str(v)] = tuple(A) in sol_tuples
    if out["solutions_equal_tracked_V_minus_S0"]:
        # Map each found solution to V by exact equality.
        for rec in out["solutions"]:
            rec["equals_tracked_V_minus_S0"] = next(str(v) for v, A in expected.items() if A == rec["A"])
            rec["union_A_D_equals_spread_V"] = (
                sum(1 << l for l in rec["A"]) | Dmask
            ) == spreads[int(rec["equals_tracked_V_minus_S0"])]
    out["wall_seconds"] = round(time.time() - t0, 3)
    out["verdict"] = (
        f"Direct solver-free geometry exact cover finds EXACTLY {len(sols)} disjoint A for fixed R=T42; "
        f"identical to tracked V\\S0 for V in {sorted(expected)}: {sol_tuples == exp_tuples}."
    )
    (HERE / "direct_fixedR_results.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("candidate_lines", "expected_A_sides_from_tracked_spreads", "solutions", "R")}, indent=1))
    for rec in out["solutions"]:
        print("SOLUTION A:", rec["A"])
        print("  verifies:", rec["common_verify"], "V-index:", rec.get("equals_tracked_V_minus_S0"), "V=A|D:", rec.get("union_A_D_equals_spread_V"))


if __name__ == "__main__":
    main()
