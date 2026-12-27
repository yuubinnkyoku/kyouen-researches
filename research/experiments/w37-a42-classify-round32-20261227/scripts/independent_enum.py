#!/usr/bin/env python3
"""Round32 scratch: independent exact-cover enumeration of fixed-y=T solutions.

No tracked solver/field code imported.  Own F49 arithmetic, own reduction of
the fixed-T 0-1 equations to an exact cover, own bitmask DFS.  Reads only the
canonical T coordinate list from the tracked witness_lines.json, and the
CP-SAT result for a final set comparison.  Writes only under scratch.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import hashlib
import json
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent
ROOT = SCRATCH.parents[1]
T31 = ROOT / "research/experiments/w37-a42-restricted-trade-round31-20261227"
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


ZERO, ONE = (0, 0), (1, 0)
F = [(a, b) for a in range(P) for b in range(P)]
FN = [x for x in F if x != ZERO]
MU8 = sorted(x for x in FN if pw(x, 8) == ONE)
VALID = {s: [a for a in F if a not in {mul((s, 0), u) for u in MU8}] for s in range(1, 7)}
assert len(F) == 49 and len(FN) == 48 and len(MU8) == 8
assert all(len(VALID[s]) == 41 for s in range(1, 7))


def main():
    t0 = time.time()
    wl = json.loads((T31 / "witness_lines.json").read_text())
    T = [tuple(t) for t in wl["T"]]
    Tset = set(T)
    assert len(T) == len(Tset) == 42 and all(t in FN for t in Tset)
    # Fixed-y equations over ALL cells (s,a) of the corrected direct model.
    all_cells = [(s, a) for s in range(1, 7) for a in VALID[s]]
    assert len(all_cells) == 246
    rows = []  # (t, u, terms, rhs)
    for t in FN:
        rhs = 1 if t in Tset else 0
        for u in MU8:
            terms = []
            for s in range(1, 7):
                a = sub(t, mul((s, 0), u))
                if a in VALID[s]:
                    terms.append((s, a))
            rows.append((t, u, terms, rhs))
    assert len(rows) == 384
    assert Counter(len(terms) for t, u, terms, rhs in rows if rhs == 0) == {5: 48}
    assert Counter(len(terms) for t, u, terms, rhs in rows if rhs == 1) == {5: 288, 6: 48}
    # rhs=0 equations force every appearing x to zero.
    forced0 = set()
    for t, u, terms, rhs in rows:
        if rhs == 0:
            forced0.update(terms)
    assert len(forced0) == 120 and all(sum(1 for v in forced0 if v[0] == s) == 20 for s in range(1, 7))
    variables = [v for v in all_cells if v not in forced0]
    assert len(variables) == 126 and all(sum(1 for v in variables if v[0] == s) == 21 for s in range(1, 7))
    vi = {v: i for i, v in enumerate(variables)}
    # Remaining rhs=1 rows become 3-term exact-one rows.
    eqrows = []
    for t, u, terms, rhs in rows:
        if rhs == 1:
            rem = [vi[v] for v in terms if v not in forced0]
            eqrows.append((t, u, rem))
    assert len(eqrows) == 336
    assert Counter(len(rem) for t, u, rem in eqrows) == {3: 336}
    rowvars = [rem for t, u, rem in eqrows]
    nrows = len(eqrows)
    vmask = [0] * len(variables)
    for r, rem in enumerate(rowvars):
        assert len(rem) == len(set(rem))
        for v in rem:
            vmask[v] |= 1 << r
    assert all(m.bit_count() == 8 for m in vmask), Counter(m.bit_count() for m in vmask)
    assert sum(m.bit_count() for m in vmask) == nrows * 3 == len(variables) * 8 == 1008
    vclass = [v[0] for v in variables]
    rows_by_var = defaultdict(list)
    for r, rem in enumerate(rowvars):
        for v in rem:
            rows_by_var[v].append(r)
    assert all(len(rows_by_var[v]) == 8 for v in range(len(variables)))

    full = (1 << nrows) - 1
    solutions = []
    nodes = 0
    dead_ends = 0
    forced_steps = 0
    counts = [0] * 7  # class counts index1..6
    selected = []

    def validate_selection(sel):
        """Directly validate the ORIGINAL fixed-y=T 384 equations and class sums."""
        chosen = {variables[i] for i in sel}
        assert len(chosen) == 42
        cc = Counter(s for s, a in chosen)
        assert cc == Counter({s: 7 for s in range(1, 7)}), cc
        for t, u, terms, rhs in rows:
            lhs = sum(1 for v in terms if v in chosen)
            if lhs != rhs:
                return False
        return True

    # Iterative-free recursive DFS: choose the uncovered row with the fewest
    # non-conflicting candidate variables (among its 3); branch on all.
    def dfs(covered, sel, ncovers):
        nonlocal nodes, dead_ends, forced_steps
        nodes += 1
        if covered == full:
            assert ncovers == 42 and sum(counts) == 42 and all(counts[s] <= 7 for s in range(1, 7))
            rec = sorted(variables[i] for i in sel)
            assert validate_selection(sel)
            solutions.append(rec)
            print(f"  independent solution #{len(solutions)} found at node {nodes}, {time.time()-t0:.3f}s: "
                  f"classes {[counts[s] for s in range(1,7)]}", flush=True)
            return
        best_r = -1
        best_avail = None
        unc = full ^ covered  # bits of uncovered rows (covered subset of full)
        # scan uncovered rows; pick one with the minimum available count
        x = unc
        while x:
            lb = x & -x
            r = lb.bit_length() - 1
            x ^= lb
            av = [v for v in rowvars[r] if not (vmask[v] & covered) and counts[vclass[v]] < 7]
            if not av:
                dead_ends += 1
                return
            if best_avail is None or len(av) < len(best_avail):
                best_avail = av
                best_r = r
                if len(av) == 1:
                    break
        assert best_r >= 0 and best_avail
        if len(best_avail) == 1:
            forced_steps += 1
        for v in best_avail:
            s = vclass[v]
            counts[s] += 1
            sel.append(v)
            dfs(covered | vmask[v], sel, ncovers + 1)
            sel.pop()
            counts[s] -= 1

    dfs(0, [], 0)
    wall = time.time() - t0
    # Canonical representation / comparison with CP-SAT.
    indep_sets = []
    for rec in solutions:
        pairs = sorted((int(s), tuple(a)) for s, a in rec)
        indep_sets.append(pairs)
    cert = json.loads((SCRATCH / "results/cpsat_enumeration.json").read_text())
    cp_sets = []
    for rec in cert["solutions"]:
        cp_sets.append(sorted((int(s), tuple(a)) for s, a in rec["x"]))
    equal_sets = sorted(indep_sets) == sorted(cp_sets)
    assert len(indep_sets) == len({tuple(x) for x in indep_sets})
    out = {
        "schema": "a42-fixed-y-T-independent-exact-cover-enumeration-v1",
        "scope": "Independent pure-Python enumeration of all binary x for canonical T using own F49 arithmetic and exact-cover DFS; no OR-Tools/tracked solver code.",
        "input_T_sha256": hashlib.sha256(json.dumps([list(t) for t in T]).encode()).hexdigest(),
        "model": {
            "all_valid_cells": 246,
            "original_rhs_rows": 384,
            "rhs0_rows_force_zero": 48,
            "forced_zero_variables": len(forced0),
            "remaining_variables": len(variables),
            "remaining_by_class": {str(s): sum(1 for v in variables if v[0] == s) for s in range(1, 7)},
            "remaining_rhs1_rows": nrows,
            "reduced_row_lengths": {str(k): v for k, v in Counter(len(rem) for t, u, rem in eqrows).items()},
            "each_variable_covers_rows": 8,
            "incidence_total": 1008,
            "class_sum_rule": "each class s selects exactly7 of its21 remaining variables",
            "deduction": "Every selected variable covers8 rows. Exact cover of336 rows implies 8*sum(x)=336, so sum(x)=42. Together with class counts <=7 for all six classes, every exact cover automatically has class counts exactly7; class counts>7 pruned.",
        },
        "search": {
            "algorithm": "bitmask DFS on uncovered rows; branch row with fewest available non-conflicting variables (row degree3; class cap7); no solver/library",
            "nodes": nodes,
            "dead_ends": dead_ends,
            "forced_steps": forced_steps,
            "solutions_found": len(solutions),
            "wall_seconds": wall,
        },
        "solutions": [
            {"idx": i, "class_counts": {str(s): sum(1 for v in rec if v[0] == s) for s in range(1, 7)},
             "x_pairs": [[int(s), [int(a[0]), int(a[1])]] for s, a in rec],
             "matches_analytic_c": next((r["matches_analytic_c"] for r in cert["solutions"]
                                         if sorted((int(s), tuple(a)) for s, a in r["x"]) == sorted((int(s), tuple(a)) for s, a in rec)), None)}
            for i, rec in enumerate(indep_sets)
        ],
        "comparison_with_cpsat": {
            "cpsat_solution_count": len(cp_sets),
            "independent_solution_count": len(indep_sets),
            "same_solution_sets": equal_sets,
            "exact_original_384_equations_validated_for_each": True,
            "all_parent_checks_passed": True,
        },
        "verdict": f"Independent exhaustive DFS complete: {len(solutions)} solutions, identical sets to CP-SAT: {equal_sets}.",
    }
    outpath = SCRATCH / "results/independent_enumeration.json"
    outpath.write_text(json.dumps(out, indent=1))
    print(f"reduced model: 246 cells -> forced0 {len(forced0)} -> remaining {len(variables)} vars, {nrows} exact-one rows of length3")
    print(f"DFS complete: nodes={nodes}, dead_ends={dead_ends}, forced_steps={forced_steps}, solutions={len(solutions)}, wall={wall:.3f}s")
    for i, rec in enumerate(indep_sets):
        print("  independent solution", i, "classes", {s: sum(1 for v in rec if v[0] == s) for s in range(1, 7)},
              "matches_c", out["solutions"][i]["matches_analytic_c"])
    print("identical to CP-SAT solution sets:", equal_sets)
    print("wrote", outpath)


if __name__ == "__main__":
    main()
