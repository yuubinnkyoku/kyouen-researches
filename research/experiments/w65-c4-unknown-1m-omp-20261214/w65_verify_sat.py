"""W65: independent witness check (no solver involvement).

Rebuilds the p=2207 candidate-B (1,1,3) size-1102 CNF from the shared encoder,
then checks a decoded point set directly:

 1. structure: size, x=1 (0 chosen), exactly c complete pairs, exactly e empty
    pairs, and B_d (both d and p-d chosen) for d = h-k;
 2. forbidden quadruples against edges_2207.txt (sha256-pinned);
 3. the CNF clause set, for every clause that does not contain a cardinality
    auxiliary variable (the sequential-counter internals).  The cardinality
    constraints themselves are checked directly in (1) by counting, so the
    omitted clauses add nothing.  The a_t definitions a_t <-> side_t & ~b_t are
    evaluated from the point set, and every clause involving them is included
    in the check.

Usage: python w65_verify_sat.py --receipt output/d1094/kissat_receipt_budget1000000.json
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
from pysat.card import CardEnc, EncType  # noqa: E402

P, H = W.P, W.H


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--receipt", required=True)
    args = ap.parse_args()
    rec = json.loads(Path(args.receipt).read_text(encoding="utf-8"))
    assert rec["status"] == "SAT", rec["status"]
    k, d = rec["k"], rec["d"]
    assert d == H - k, (d, k)
    points = sorted(rec["points"])
    chosen = set(points)
    x, c, e = W.CLASS

    # structural class checks
    assert len(chosen) == len(points) == 1102, len(chosen)
    assert all(q == 0 or 1 <= q <= P - 1 for q in chosen)
    assert (0 in chosen) == bool(x), (x, 0 in chosen)
    both = [i for i in range(1, H + 1) if i in chosen and (P - i) in chosen]
    neither = [i for i in range(1, H + 1) if i not in chosen and (P - i) not in chosen]
    assert len(both) == c, (len(both), c)
    assert len(neither) == e, (len(neither), e)
    assert len(chosen) == x + c + H - e
    assert d in both, f"B_{d} not satisfied"

    # forbidden quadruples straight from the pinned edge list
    edges = W.load_edges()
    assert len(edges) == 639621
    bad = [q for q in edges if set(q) <= chosen]
    assert not bad, f"forbidden quadruple present: {bad[0]}"

    # rebuild CNF and evaluate every clause that carries no cardinality aux var
    clauses, nv, kept = W.build(P, edges, x, c, e)
    cnf_sha = W.sha(W.dimacs(clauses, nv))
    assert cnf_sha == "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a", cnf_sha
    top = 4 * H
    both_lits = [W.v(i, "B") for i in range(1, H + 1)]
    none_lits = [W.v(i, "N") for i in range(1, H + 1)]
    cb = CardEnc.equals(lits=both_lits, bound=c, top_id=top, encoding=EncType.seqcounter)
    cn = CardEnc.equals(lits=none_lits, bound=e, top_id=cb.nv, encoding=EncType.seqcounter)
    card_lo, card_hi = top + 1, cn.nv          # sequential-counter internals
    aux = cn.nv                                 # a_t start
    assert nv == aux + P - 1

    val = {}
    for i in range(1, H + 1):
        b = i in chosen and (P - i) in chosen
        val[W.v(i, "B")] = b
        val[W.v(i, "N")] = (i not in chosen) and (P - i) not in chosen
        val[W.v(i, "L")] = (i in chosen) and not b
        val[W.v(i, "H")] = ((P - i) in chosen) and not b
    for t in range(1, P):
        pair = t if t <= H else P - t
        s = W.v(pair, "L" if t <= H else "H")
        val[aux + t] = val[s] or val[W.v(pair, "B")]
    checked = skipped = failed = 0
    for cl in clauses:
        if any(card_lo <= abs(lit) <= card_hi for lit in cl):
            skipped += 1
            continue
        checked += 1
        if not any(val[abs(lit)] == (lit > 0) for lit in cl):
            failed += 1
    assert not failed, f"{failed} unsatisfied clauses"
    assert checked + skipped == len(clauses), (checked, skipped, len(clauses))
    print(json.dumps({
        "k": k, "d": d, "cnf_sha256": cnf_sha, "vars": nv, "clauses": len(clauses),
        "class": [x, c, e], "witness_size": len(chosen),
        "both_pairs": both, "neither_pairs": neither,
        "forbidden_quadruples_contained": 0,
        "clauses_checked": checked, "clauses_cardinality_aux_skipped": skipped,
        "clauses_unsatisfied": 0, "verdict": "WITNESS_VERIFIED",
    }, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
