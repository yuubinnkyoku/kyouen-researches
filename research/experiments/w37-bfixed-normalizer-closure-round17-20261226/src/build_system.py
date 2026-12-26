#!/usr/bin/env python3
"""Rebuild the B_pseudo order-4 quotient system for line-side m=2 covers.

Reads tracked quotient.py / reps.py only; writes scratch/alt-round17/out/.
"""
from __future__ import annotations
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
QDIR = ROOT / "research/experiments/w37-quotient-exact-20261206"
RDIR = ROOT / "research/experiments/w37-invariant-m4-census-20261226"
sys.path.insert(0, str(QDIR))
sys.path.insert(0, str(RDIR))
import quotient as Q  # noqa: E402
from reps import BY_NAME  # noqa: E402


def main():
    out = HERE / "out"
    out.mkdir(parents=True, exist_ok=True)
    mod, info, (pts, lines, variables, side) = Q.model_for(
        "B_pseudo", BY_NAME["B_pseudo"], q=7, m=2, verbose=True, side="lines")
    assert side == "lines"
    assert len(variables) == 204 and len(mod.cons) == 201
    point_rows = []
    for idx, (rhs, terms) in enumerate(mod.cons):
        if len(terms) == 8:
            assert rhs == 2
            assert all(w == 1 for _v, w in terms)
            assert len(set(v for v, _w in terms)) == 8
            point_rows.append(dict(idx=idx, rhs=rhs, vars=[v for v, _w in terms]))
        else:
            assert len(terms) == 204 and rhs == 100
    assert len(point_rows) == 200
    var_sizes = [len(o) for o in variables]
    assert Counter(var_sizes) == {1: 8, 2: 196}
    payload = dict(
        name="B_pseudo", q=7, m=2, side="lines",
        nvars=mod.nvars, ncons=len(mod.cons), forced=mod.forced,
        trivial_fail=mod.trivial_fail,
        var_sizes=var_sizes,
        fixed_vars=[k for k, o in enumerate(variables) if len(o) == 1],
        pair_vars=[k for k, o in enumerate(variables) if len(o) == 2],
        point_rows=point_rows,
        all_cons=[[rhs, [[v, w] for v, w in terms]] for rhs, terms in mod.cons],
        variables=variables,
        info={k: v for k, v in info.items() if k != "fixed_lines"},
    )
    (out / "B_system.json").write_text(json.dumps(payload, separators=(",", ":")) + "\n")
    print("wrote", out / "B_system.json")
    print("var_sizes", Counter(var_sizes), "rows", len(point_rows))
    # Structural cross-check: sum of all 200 point rows must force the size row.
    coeff = Counter()
    for row in point_rows:
        for v in row["vars"]:
            coeff[v] += 1
    print("coefficient histogram over point rows:",
          Counter((var_sizes[v], c) for v, c in coeff.items()))
    assert all(coeff[v] == 4 * var_sizes[v] for v in range(204))


if __name__ == "__main__":
    main()
