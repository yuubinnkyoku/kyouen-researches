"""W85: independent check that k=9 has a full-window (W=h=1103) LP model,
i.e. tau_B(9) is undefined (the smallest UNSAT window does not exist).

The witness is the projection of the saved candidate-B global witness
(witness_d1094.txt from W65) onto pair labels.  We re-evaluate every kept
quadruple with all non-{0,d} pairs inside V and the CNF clause list, so the
check does not rely on the producer of the witness file.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W82_DIR = HERE.parent / "w76-c4-witness-island-omp-20261217"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(W82_DIR))

from w85_tau import build_cnf, prep, load_kept, P, EDGES, H  # noqa: E402


def main() -> int:
    k = 9
    W = H
    wit = json.loads((HERE / "witness" / f"w85_lp_k{k}_W{W}_global_witness.json").read_text())
    d = H - k
    # the saved witness labels every pair 0..h; d is B (implicit), not an LP var
    labels = {int(v): lab for v, lab in wit["labels"].items() if int(v) != d}
    expect = [v for v in range(H - W, H + 1) if v != d]
    assert sorted(labels) == expect, "label domain mismatch"
    n_empty = sum(1 for v in labels if labels[v] == "N")
    kept, _ = load_kept(EDGES, P)
    sub = prep(k, kept)
    cnf, n, vals, idx = build_cnf(k, W, sub)

    bad = 0
    checked = 0
    for mn, req in sub:
        if mn < H - W:
            continue
        checked += 1
        if not any(labels[v] == "N" or (labels[v] == "L") == sign for v, sign in req):
            bad += 1
    n_sem = sum(1 for mn, req in sub if mn >= H - W)
    pos = {}
    for v in vals:
        i = idx[v]
        pos[i] = labels[v] == "H"
        pos[n + i] = labels[v] == "N"
    cnf_bad = sum(1 for cl in cnf[:n_sem]
                  if not any((l > 0) == pos[abs(l)] for l in cl))
    out = {
        "k": k, "W": W, "n_empty": n_empty,
        "empty_pairs": sorted(v for v, lab in labels.items() if lab == "N"),
        "clauses_checked": checked, "quad_clause_violations": bad,
        "cnf_clause_violations": cnf_bad,
        "witness_path": "witness/w85_lp_k9_W1103_global_witness.json",
        "ok": bad == 0 and cnf_bad == 0 and n_empty <= 3,
    }
    path = HERE / "output" / "w85_verify_k9.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out), flush=True)
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
