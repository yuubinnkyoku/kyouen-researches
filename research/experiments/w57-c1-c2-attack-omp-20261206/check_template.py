#!/usr/bin/env python3
"""Compare the actual apex-window clause set with the p-free model F(k,W).

For every tested prime and k=4..40, W is the minimal model-UNSAT width from
output/mstar.json.  Equality of the relabelled clause sets is the template
identity claim.  We also count the first W where they differ, to locate the
validity boundary of the p-free template.
"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lib import base_clauses, h_of, load_edges, window_from_base, window_model  # noqa: E402
from run_full_scan import EDGES  # noqa: E402

OUT = HERE.parent / "parabola-p2207-no-equality-witness-20261107/output"


def audited_cnf(p: int, d: int):
    path = OUT / f"p{p}-drat-full" / f"d{d}" / "input.cnf.gz"
    if not path.exists():
        return None
    with gzip.open(path, "rt") as f:
        return [tuple(int(x) for x in ln.split()[:-1]) for ln in f
                if ln[:1] and ln[0] not in "pc"]


def main() -> int:
    primes = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [
        2207, 3251, 2531, 2003, 2011, 1511, 1283, 1019, 787, 503, 251, 211, 131, 101,
    ]
    mstars = {r["k"]: r["W"] for r in json.loads((HERE / "output/mstar.json").read_text())}
    report = {}
    for p in primes:
        h = h_of(p)
        base = None
        recs = []
        print(f"# p={p} h={h}", flush=True)
        for k in range(4, min(40, h - 1) + 1):
            W = mstars[k]
            d = h - k
            if base is None:
                base = base_clauses(p, load_edges(EDGES[p]))
            actual = window_from_base(base, h, d, W)
            model = window_model(k, W)
            rec = {"k": k, "W": W, "equal": actual == model,
                   "actual": len(actual), "model": len(model),
                   "only_actual": len(actual - model), "only_model": len(model - actual)}
            recs.append(rec)
            if not rec["equal"]:
                print(f"  DIFF k={k} W={W} actual={len(actual)} model={len(model)} "
                      f"onlyA={len(actual-model)} onlyM={len(model-actual)}", flush=True)
        neq = [r for r in recs if not r["equal"]]
        print(f"# p={p}: {len(recs)} k checked, {len(neq)} unequal; "
              f"unequal k={[r['k'] for r in neq][:20]}", flush=True)
        report[str(p)] = recs
    (HERE / "output/template_check.json").write_text(
        json.dumps(report, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
