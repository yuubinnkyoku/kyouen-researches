"""W65: independent witness verify from a SAT receipt (no solver involved).

Re-derives the p=2207 candidate-B (1,1,3) size-1102 CNF from the canonical
encoder and checks a receipt's point set against:
  1. class structure: size, x=1, c complete pairs, e empty pairs, B_d;
  2. forbidden quadruples directly against edges_2207.txt (sha256-pinned);
  3. every CNF clause, assigning B/N/L/H from the point set and the a_t
     auxiliary variables from their definition; sequential-counter aux vars
     are justified by the direct exact-count checks in (1).

Usage:
  uv run --locked --with python-sat==1.9.dev21 python w65_check_witness.py \
      --receipt final/d1094/receipt_kissat_budget1000000.json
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
CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--receipt", required=True)
    args = ap.parse_args()
    rec = json.loads(Path(args.receipt).read_text(encoding="utf-8"))
    assert rec["status"] == "SAT", rec["status"]
    k, d = rec["k"], rec["d"]
    assert d == H - k
    points = sorted(rec["points"])
    chosen = set(points)
    x, c, e = W.CLASS
    assert len(chosen) == len(points) == W.SIZE, (len(chosen), len(points))
    assert all(q == 0 or 1 <= q <= P - 1 for q in chosen)
    assert (0 in chosen) == bool(x)
    both = [i for i in range(1, H + 1) if i in chosen and (P - i) in chosen]
    neither = [i for i in range(1, H + 1) if i not in chosen and (P - i) not in chosen]
    assert len(both) == c, (len(both), c)
    assert len(neither) == e, (len(neither), e)
    assert len(chosen) == x + c + H - e
    assert d in both, f"B_{d} not satisfied; both={both}"

    edges = W.load_edges()
    assert len(edges) == 639621
    bad = [q for q in edges if set(q) <= chosen]
    assert not bad, f"forbidden quadruple present: {bad[0]}"

    clauses, nv, kept = W.build(P, edges, *W.CLASS)
    cnf_sha = W.sha(W.dimacs(clauses, nv))
    assert cnf_sha == CNF_SHA, cnf_sha

    from pysat.card import CardEnc, EncType
    top = 4 * H
    both_lits = [W.v(i, "B") for i in range(1, H + 1)]
    none_lits = [W.v(i, "N") for i in range(1, H + 1)]
    cb = CardEnc.equals(lits=both_lits, bound=c, top_id=top,
                        encoding=EncType.seqcounter)
    cn = CardEnc.equals(lits=none_lits, bound=e, top_id=cb.nv,
                        encoding=EncType.seqcounter)
    card_lo, card_hi = top + 1, cn.nv
    aux = cn.nv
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
    assert all(v in val for v in range(1, nv + 1))

    checked = skipped = failed = 0
    for cl in clauses:
        if any(card_lo <= abs(lit) <= card_hi for lit in cl):
            skipped += 1
            continue
        checked += 1
        if not any(val[abs(lit)] == (lit > 0) for lit in cl):
            failed += 1
    assert failed == 0, f"{failed} unsatisfied clauses"
    assert checked + skipped == len(clauses)
    out = {
        "k": k, "d": d, "cnf_sha256": cnf_sha, "vars": nv,
        "clauses": len(clauses), "kept_edges": kept, "class": [x, c, e],
        "witness_size": len(chosen), "both_pairs": both,
        "neither_pairs": neither, "forbidden_quadruples_contained": 0,
        "clauses_checked": checked,
        "clauses_cardinality_aux_skipped": skipped,
        "clauses_unsatisfied": 0, "verdict": "WITNESS_VERIFIED",
    }
    rp = Path(args.receipt).with_name(
        Path(args.receipt).stem.replace("receipt", "witness_verified") + ".json")
    rp.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
