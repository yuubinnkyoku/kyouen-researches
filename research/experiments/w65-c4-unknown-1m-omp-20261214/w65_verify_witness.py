"""W65: independent verification of a decoded witness (no solver involved).

Re-derives the p=2207 candidate-B CNF from the same encoder, converts a decoded
point set into a full assignment over B/N/L/H and the aux variables, and checks
that every clause is satisfied. Also re-checks the class parameters
(x, c, e) and the forbidden-edge property directly against edges_2207.txt.

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_verify_witness.py \
      --receipt output/d1094/kissat_receipt_budget1000000.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

P, H = W.P, W.H


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--receipt", required=True)
    ap.add_argument("--k", type=int, default=None)
    args = ap.parse_args()
    rec = json.loads(Path(args.receipt).read_text(encoding="utf-8"))
    assert rec["status"] == "SAT", rec["status"]
    k = args.k or rec["k"]
    d = rec["d"]
    assert d == H - k, (d, k)
    points = sorted(rec["points"])

    edges = W.load_edges()
    clauses, nv, kept = W.build(P, edges, *W.CLASS)
    cnf_sha = W.sha(W.dimacs(clauses, nv))
    assert cnf_sha == W.sha(W.dimacs(clauses, nv))

    # 1) structural checks on the point set
    x, c, e = W.CLASS
    chosen = set(points)
    assert len(chosen) == len(points), "duplicate points"
    assert all(q == 0 or 1 <= q <= P - 1 for q in chosen), "point outside 0..p-1"
    assert (0 in chosen) == bool(x), (x, 0 in chosen)
    both = [i for i in range(1, H + 1) if i in chosen and (P - i) in chosen]
    neither = [i for i in range(1, H + 1) if i not in chosen and (P - i) not in chosen]
    assert len(both) == c, (len(both), c)
    assert len(neither) == e, (len(neither), e)
    assert len(chosen) == x + c + H - e, (len(chosen), x, c, H - e)
    assert d in both, f"assumption B_{d} (pair {d}) not satisfied: both={both}"

    # 2) forbidden-edge check straight from edges_2207.txt
    bad = [q for q in edges if set(q) <= chosen]
    assert not bad, f"forbidden triple present: {bad[0]}"

    # 3) full clause-by-clause evaluation of the re-derived CNF
    val = {}

    def setv(pair, kind, truth):
        val[W.v(pair, kind)] = truth

    for i in range(1, H + 1):
        b = i in chosen and (P - i) in chosen
        n = i not in chosen and (P - i) not in chosen
        l = i in chosen and not b
        hh = (P - i) in chosen and not b
        setv(i, "B", b)
        setv(i, "N", n)
        setv(i, "L", l)
        setv(i, "H", hh)
    # aux vars: a_t <-> (s_t and not b_t) with s = L for t<=h else H
    aux_base = nv - (P - 1)
    for t in range(1, P):
        pair = t if t <= H else P - t
        s = W.v(pair, "L" if t <= H else "H")
        b = W.v(pair, "B")
        val[aux_base + t] = (val[s] and not val[b])

    unassigned = [v for v in range(1, nv + 1) if v not in val]
    assert not unassigned, f"{len(unassigned)} unassigned vars"
    failed = [cl for cl in clauses if not any(val[abs(lit)] == (lit > 0) for lit in cl)]
    assert not failed, f"{len(failed)} unsatisfied clauses, first: {failed[0]}"

    print(json.dumps({
        "k": k, "d": d, "cnf_sha256": cnf_sha,
        "vars": nv, "clauses": len(clauses), "kept_edges": kept,
        "witness_size": len(chosen), "class": list(W.CLASS),
        "both_pairs": both, "neither_pairs": neither,
        "forbidden_triples_contained": 0,
        "clauses_unsatisfied": 0,
        "verdict": "WITNESS_VERIFIED",
    }, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
