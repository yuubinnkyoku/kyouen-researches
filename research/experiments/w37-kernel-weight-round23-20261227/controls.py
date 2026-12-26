#!/usr/bin/env python3
"""Positive/negative controls for the full W(3,7) CNFs using tracked a24 hint."""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from pathlib import Path

from pysat.solvers import Solver

from cnf_model import build_direct, build_totalizer, decode_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# Local scratch copy of the tracked round22 geometry helper (ROOT-relative).
import common  # noqa: E402

HINT = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"


def verify_signed(pos, neg, lines, through, *, require_normalized=False, S=None):
    pos, neg = sorted(map(int, pos)), sorted(map(int, neg))
    out = {}
    out["distinct_ranges"] = (len(pos) == len(set(pos)) and len(neg) == len(set(neg))
                              and all(0 <= l < len(lines) for l in pos + neg))
    out["disjoint"] = not (set(pos) & set(neg))
    lp = [0] * len(through)
    ln = [0] * len(through)
    for l in pos:
        for p in lines[l]:
            lp[p] += 1
    for l in neg:
        for p in lines[l]:
            ln[p] += 1
    out["equal_loads"] = lp == ln
    out["Mx_zero"] = lp == ln
    out["support"] = len(pos) + len(neg)
    out["possize"] = len(pos)
    out["negsize"] = len(neg)
    out["load_hist"] = dict(sorted(Counter(lp).items()))
    out["normalized"] = bool(pos and pos[0] == 0 and 0 not in neg)
    out["ok"] = bool(out["distinct_ranges"] and out["disjoint"] and out["equal_loads"] and out["support"] > 0)
    if S is not None:
        out["ok"] = out["ok"] and out["support"] <= S
    if require_normalized:
        out["ok"] = out["ok"] and out["normalized"]
    return out


def main():
    pts, lines, through, _ = common.get_geom()
    hint = json.loads(HINT.read_text())
    A, R = sorted(hint["A"]), sorted(hint["R"])
    hv = verify_signed(A, R, lines, through, require_normalized=True, S=48)
    assert hv["ok"] and hv["support"] == 48 and hv["load_hist"] == {0: 208, 1: 192}, hv
    results = {"hint": {"path": str(HINT.relative_to(ROOT)), "verification": hv}, "encodings": {}}
    assumptions = []
    # P/N variable ids are l+1 and L+l+1 for L=400.
    for l in range(400):
        assumptions.append((l + 1) if l in set(A) else -(l + 1))
        assumptions.append((400 + l + 1) if l in set(R) else -(400 + l + 1))
    for kind, builder in (("direct", build_direct), ("totalizer", build_totalizer)):
        kind_rec = {"controls": []}
        results["encodings"][kind] = kind_rec
        for S in (48, 47, 40):
            t = time.time()
            m = builder(through, 400, S, normalize_line=0, individual_bounds=None)
            build_s = time.time() - t
            assert m.aux["regular"] and m.aux["individual_bounds"] == {"P": S // 2, "N": S // 2}, m.aux
            solver = Solver(name="cadical195", bootstrap_with=m.clauses)
            t = time.time()
            got = solver.solve(assumptions=assumptions)
            solve_s = time.time() - t
            rec = dict(S=S, kind=kind, nvars=m.top, nclauses=len(m.clauses),
                       build_s=round(build_s, 3), solve_s=round(solve_s, 3),
                       forced_a24_hint_status=("SAT" if got is True else "UNSAT" if got is False else "UNKNOWN"),
                       expected=("SAT" if S >= 48 else "UNSAT"))
            rec["ok"] = rec["forced_a24_hint_status"] == rec["expected"]
            if got is True:
                pos, neg = decode_model(m, solver.get_model())
                ver = verify_signed(pos, neg, lines, through, require_normalized=True, S=S)
                rec["model_verification"] = ver
                rec["ok"] = rec["ok"] and ver["ok"] and pos == A and neg == R
            solver.delete()
            kind_rec["controls"].append(rec)
            print(kind, S, rec["forced_a24_hint_status"], "ok", rec["ok"], flush=True)
        kind_rec["all_ok"] = all(r["ok"] for r in kind_rec["controls"])
    results["all_ok"] = hv["ok"] and all(v["all_ok"] for v in results["encodings"].values())
    (HERE / "controls.json").write_text(json.dumps(results, indent=1) + "\n")
    print("ALL_OK", results["all_ok"], flush=True)
    assert results["all_ok"]


if __name__ == "__main__":
    main()
