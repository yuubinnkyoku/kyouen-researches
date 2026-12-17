#!/usr/bin/env python3
"""W62 supplementary: first k where the actual top window diverges from the
p-free template F(k, m*(k)), i.e. W57's k* / K1_templ cross-check.

Definition copied from W57 §4.1: K1_templ = last k whose actual upper window
equals the template; k* = K1_templ + 1.  m*(k) is recomputed here with the
same lib.mstar used by W57 (mstar.json only covers k=4..40).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))
sys.path.insert(0, str(HERE.parent / "w57-c1-c2-attack-omp-20261206"))
from lib import base_clauses, load_edges, mstar, window_from_base, window_model  # noqa: E402
from w62_k1_scan import EDGES  # noqa: E402

PRIMES = (2371, 3001, 4001)


def main() -> int:
    kmin, kmax = int(sys.argv[1]), int(sys.argv[2])
    out_path = Path(sys.argv[3])
    mstars = {k: mstar(k, wmax=60, budget=1_000_000) for k in range(kmin, kmax + 1)}
    result = {"mstar": mstars, "primes": {}}
    for p, path in EDGES.items():
        if p not in PRIMES:
            continue
        h = (p - 1) // 2
        base = base_clauses(p, load_edges(path))
        rows, first_div = [], None
        for k in range(kmin, kmax + 1):
            W = mstars[k]["W"]
            if W is None:
                break
            actual = window_from_base(base, h, h - k, W)
            templ = window_model(k, W)
            only_actual, only_template = len(actual - templ), len(templ - actual)
            rows.append({"k": k, "W": W, "actual": len(actual), "template": len(templ),
                         "only_actual": only_actual, "only_template": only_template,
                         "match": not only_actual and not only_template})
            if first_div is None and (only_actual or only_template):
                first_div = k
                break
        result["primes"][str(p)] = {"first_divergence_k": first_div,
                                    "K1_templ": None if first_div is None else first_div - 1,
                                    "rows": rows}
        print(f"p={p} k*={first_div} K1_templ={None if first_div is None else first_div - 1}",
              flush=True)
    out_path.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
