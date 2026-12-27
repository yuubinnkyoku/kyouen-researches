#!/usr/bin/env python3
"""Audit the fixed-R CP-SAT all-solutions evidence cited by K3553.

Checks tracked JSON/log artifacts, algebraically revalidates every returned x
with own F49 arithmetic, compares tracked seeds 1..8 with a fresh seed-37 rerun
of the verbatim tracked script (staged under this scratch dir because the
tracked copy's relative ROOT assumes scratch depth), and independently solves
fixed R by a different CP-SAT model built directly from point-line incidence.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import hashlib
import json
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
T32 = ROOT / "research/experiments/w37-a42-classify-round32-20261227"
R31 = ROOT / "research/experiments/w37-a42-restricted-trade-round31-20261227"
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
P = 7


def add(x, y):
    return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)


def neg(x):
    return ((-x[0]) % P, (-x[1]) % P)


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    a, b = x
    c, d = y
    return ((a * c + 3 * b * d) % P, (a * d + b * c) % P)


def pw(x, e):
    r = (1, 0)
    for _ in range(e):
        r = mul(r, x)
    return r


ZERO = (0, 0)
F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
MU8 = sorted(x for x in FN if pw(x, 8) == (1, 0))
VALID = {s: [a for a in F if a not in {mul((s, 0), u) for u in MU8}] for s in range(1, 7)}
assert len(F) == 49 and len(FN) == 48 and len(MU8) == 8
assert all(len(VALID[s]) == 41 for s in range(1, 7))


def validate_x(xrec, Tset):
    pairs = []
    for s, a in xrec:
        pairs.append((int(s), (int(a[0]) % P, int(a[1]) % P)))
    assert len(pairs) == len(set(pairs)) == 42
    assert all(s in range(1, 7) and a in VALID[s] for s, a in pairs)
    counts = Counter(s for s, _ in pairs)
    assert counts == Counter({s: 7 for s in range(1, 7)})
    per_u = []
    for u in MU8:
        vals = [add(a, mul((s, 0), u)) for s, a in pairs]
        assert len(vals) == 42 and all(v != ZERO for v in vals)
        assert set(vals) == Tset, (u, set(vals) ^ Tset)
        per_u.append({"u": list(u), "distinct": len(set(vals)), "equals_T": set(vals) == Tset})
    # Also check the literal 384 equations and six class rows of the stated model.
    selected = set(pairs)
    for u in MU8:
        for t in FN:
            lhs = sum(1 for s, a in selected if add(a, mul((s, 0), u)) == t)
            assert lhs == (1 if t in Tset else 0), (t, u, lhs)
    return {
        "valid": True,
        "x_count": len(pairs),
        "class_counts": {str(s): counts[s] for s in range(1, 7)},
        "all_a_valid_nonsingular": True,
        "per_u": per_u,
        "all_48x8_literal_equations": True,
    }


def xset_hash(xrec):
    return hashlib.sha256(json.dumps(xrec, separators=(",", ":")).encode()).hexdigest()


def main():
    t0 = time.time()
    out = {}
    wl = json.loads((R31 / "witness_lines.json").read_text())
    Tset = {tuple(int(v) for v in t) for t in wl["T"]}
    R = sorted(wl["R"])
    assert len(Tset) == 42
    assert all(t in FN for t in Tset)
    an = json.loads((R31 / "analytic_family.json").read_text())
    known_by_hash = {}
    for rec in an["family"]:
        c = int(rec["c"])
        pairs = frozenset((s, tuple(int(v) for v in a)) for s in range(1, 7) for a in rec["A_s"][str(s)])
        assert len(pairs) == 42
        h = hashlib.sha256(json.dumps(
            [[int(s), [int(a[0]), int(a[1])]] for s, a in sorted(pairs)], separators=(",", ":")
        ).encode()).hexdigest()
        known_by_hash[h] = {"c": c, "A_line_indices": rec["A_line_indices"]}
    assert len(known_by_hash) == 3

    cert_path = T32 / "results/cpsat_enumeration.json"
    cert = json.loads(cert_path.read_text())
    out["tracked_cpsat_artifact"] = {
        "path": str(cert_path.relative_to(ROOT)).replace("\\", "/"),
        "sha256": hashlib.sha256(cert_path.read_bytes()).hexdigest(),
        "schema": cert["schema"],
        "scope": cert["scope"],
        "status": cert["status"],
        "timeout_or_cap_hit": cert["timeout_or_cap_hit"],
        "stopped_by_solution_cap": cert["stopped_by_solution_cap"],
        "solver_config": cert["solver_config"],
        "solver": cert["solver"],
        "counts": cert["counts"],
        "verdict": cert["verdict"],
    }
    assert cert["status"] == "OPTIMAL"
    assert cert["timeout_or_cap_hit"] is False and cert["stopped_by_solution_cap"] is False
    assert cert["solver_config"]["enumerate_all_solutions"] is True
    assert cert["solver_config"]["num_search_workers"] == 1
    assert cert["solver_config"]["max_solutions_cap"] == 100000
    assert cert["counts"]["total_solutions"] == 3
    assert len(cert["solutions"]) == 3
    assert cert["counts"]["extra_not_matching_analytic"] == 0
    assert cert["counts"]["all_validations_ok"] is True
    tracked_hashes = {}
    for r in cert["solutions"]:
        val = validate_x(r["x"], Tset)
        h = xset_hash(r["x"])
        tracked_hashes[h] = r["matches_analytic_c"]
        assert h in known_by_hash and known_by_hash[h]["c"] == r["matches_analytic_c"]
        val["matches_analytic_c"] = r["matches_analytic_c"]
        val["A_line_indices_from_analytic"] = known_by_hash[h]["A_line_indices"]
        out.setdefault("tracked_solutions_revalidated", []).append(val)
    assert len(tracked_hashes) == 3
    assert set(tracked_hashes.values()) == {0, 2, 5}

    # All tracked seed runs.
    out["tracked_seed_stability"] = []
    for seed in range(1, 9):
        p = T32 / f"results/cpsat_seed_runs/seed{seed}.json"
        d = json.loads(p.read_text())
        hs = {xset_hash(r["x"]) for r in d["solutions"]}
        for r in d["solutions"]:
            validate_x(r["x"], Tset)
        out["tracked_seed_stability"].append({
            "seed": seed, "status": d["status"], "timeout_or_cap_hit": d["timeout_or_cap_hit"],
            "n_solutions": len(d["solutions"]), "same_x_set_as_primary": hs == set(tracked_hashes),
            "branches": d["solver"]["branches"], "conflicts": d["solver"]["conflicts"],
            "solver_wall_time": d["solver"]["solver_wall_time"],
        })
        assert d["status"] == "OPTIMAL" and not d["timeout_or_cap_hit"] and len(d["solutions"]) == 3
        assert hs == set(tracked_hashes)

    # Fresh seed-37 rerun produced by verbatim tracked script staged at scratch depth.
    rerun_path = HERE / "cpsat_rerun_seed37.json"
    rr = json.loads(rerun_path.read_text())
    rr_hashes = {xset_hash(r["x"]) for r in rr["solutions"]}
    for r in rr["solutions"]:
        validate_x(r["x"], Tset)
    assert rr["status"] == "OPTIMAL" and not rr["timeout_or_cap_hit"] and not rr["stopped_by_solution_cap"]
    assert len(rr["solutions"]) == 3 and rr_hashes == set(tracked_hashes)
    out["fresh_seed37_rerun_of_verbatim_tracked_model"] = {
        "status": rr["status"], "timeout_or_cap_hit": rr["timeout_or_cap_hit"],
        "stopped_by_solution_cap": rr["stopped_by_solution_cap"],
        "n_solutions": len(rr["solutions"]), "same_x_sets_as_tracked": rr_hashes == set(tracked_hashes),
        "branches": rr["solver"]["branches"], "conflicts": rr["solver"]["conflicts"],
        "solver_wall_time": rr["solver"]["solver_wall_time"],
        "matches_by_c": [r["matches_analytic_c"] for r in rr["solutions"]],
        "script_sha256": hashlib.sha256((HERE / "scripts/cpsat_enum.py").read_bytes()).hexdigest(),
        "tracked_script_sha256": hashlib.sha256((T32 / "scripts/cpsat_enum.py").read_bytes()).hexdigest(),
        "verbatim_copy": (HERE / "scripts/cpsat_enum.py").read_bytes() == (T32 / "scripts/cpsat_enum.py").read_bytes(),
    }
    assert out["fresh_seed37_rerun_of_verbatim_tracked_model"]["verbatim_copy"]

    # Inspect tracked worker independent pure-Python output too.
    ind = json.loads((T32 / "results/independent_enumeration.json").read_text())
    out["tracked_independent_dfs_artifact"] = {
        "verdict": ind["verdict"],
        "search": ind["search"],
        "comparison_with_cpsat": ind["comparison_with_cpsat"],
        "model": ind["model"],
    }
    assert ind["search"]["solutions_found"] == 3
    assert ind["comparison_with_cpsat"]["same_solution_sets"] is True

    # Our own CP-SAT model directly on point-line incidence (no F49 equations,
    # no worker script, no DFS reuse).
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    from ortools.sat.python import cp_model
    import ortools
    geo = wplane.build(7)
    lines = [tuple(sorted(int(p) for p in L)) for L in geo["iso_lines"]]
    lpm = [sum(1 << p for p in L) for L in lines]
    raw = json.loads(PACK.read_text())
    spreads = [sum(1 << int(l) for l in s) for s in raw["spreads"]]
    S0 = spreads[8]
    Dmask = sum(1 << l for l in [0, 57, 126, 188, 250, 263, 325, 387])
    assert (S0 & Dmask) == Dmask
    Rset = set(R)
    assert Rset == {l for l in range(400) if ((S0 ^ Dmask) >> l) & 1}
    supp = 0
    for r in R:
        supp |= lpm[r]
    assert supp.bit_count() == 336
    cand = [l for l in range(400) if l not in Rset and (lpm[l] & ~supp) == 0]
    model = cp_model.CpModel()
    y = {l: model.NewBoolVar(f"y_{l}") for l in cand}
    for p in range(400):
        if (supp >> p) & 1:
            model.Add(sum(y[l] for l in cand if p in lines[l]) == 1)
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = 20261227
    solver.parameters.max_time_in_seconds = 120.0
    sols = []

    class CB(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(self):
            sols.append(sorted(l for l in cand if self.Value(y[l])))

    t1 = time.time()
    status = solver.Solve(model, CB())
    wall = time.time() - t1
    for A in sols:
        cov = 0
        for l in A:
            assert (cov & lpm[l]) == 0
            cov |= lpm[l]
        assert cov == supp and len(A) == 42 and not (set(A) & Rset)
        assert all((lpm[l] & ~supp) == 0 for l in A)
    tracked_side_sets = {tuple(known_by_hash[h]["A_line_indices"]) for h in tracked_hashes}
    direct = json.loads((HERE / "direct_fixedR_results.json").read_text())
    dfs_sets = {tuple(r["A"]) for r in direct["solutions"]}
    out["own_direct_geometry_cpsat"] = {
        "ortools_version": ortools.__version__,
        "candidate_lines": len(cand),
        "model_note": "One BoolVar per line wholly inside 336-point support and not in R; every support point covered exactly once; no histogram/F49 assumptions; no explicit partial-spread rows (exact cover forces them).",
        "status": solver.StatusName(status),
        "timeout_or_cap_hit": solver.StatusName(status) != "OPTIMAL",
        "wall_seconds": wall,
        "branches": solver.NumBranches(),
        "conflicts": solver.NumConflicts(),
        "solutions": sols,
        "solution_count": len(sols),
        "equals_direct_dfs_solutions": {tuple(A) for A in sols} == dfs_sets,
        "equals_tracked_analytic_A_line_sides": {tuple(A) for A in sols} == tracked_side_sets,
    }
    assert out["own_direct_geometry_cpsat"]["status"] == "OPTIMAL"
    assert len(sols) == 3
    assert out["own_direct_geometry_cpsat"]["equals_direct_dfs_solutions"]
    assert out["own_direct_geometry_cpsat"]["equals_tracked_analytic_A_line_sides"]

    out["wall_seconds"] = round(time.time() - t0, 3)
    out["verdict"] = (
        "CP-SAT evidence VALID with scope caveat: tracked fixed-y=T,k6-all-one model is COMPLETE OPTIMAL exactly3 "
        "(tracked primary + seeds1..8 + fresh verbatim-script seed37 rerun identical); own direct-geometry CP-SAT "
        "and solver-free DFS each independently find exactly the same 3 line sets. The tracked script as stored "
        "at its tracked path fails to run in place (ROOT assumes scratch depth); staging a verbatim copy fixes it. "
        "The round32 model enumeration is for k6 all-one histogram only; classification itself rests on the structural proof + K3536."
    )
    (HERE / "cpsat_evidence_results.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("tracked_solutions_revalidated",)}, indent=1))
    for v in out["tracked_solutions_revalidated"]:
        print("REVALIDATED c=", v["matches_analytic_c"], "x_count=", v["x_count"], "all eq=", v["all_48x8_literal_equations"], "A=", v["A_line_indices_from_analytic"])


if __name__ == "__main__":
    main()
