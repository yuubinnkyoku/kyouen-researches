#!/usr/bin/env python3
"""W84: compare observed first template-mismatch k* with the derived formulas.

Existing 13 primes: observed k* = K1_contig + 1 cited from W57/W62/W81
receipts. New primes: observed k* is the first mismatch row in the local
window audit JSON produced by local_window.py.
"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent

EXISTING = {
    2003: (3, 39, "W57 template_check / W62 scan"),
    2011: (3, 39, "W57 template_check"),
    2207: (3, 41, "W57 divergence_scan"),
    2371: (3, 42, "W62 scan"),
    2531: (3, 44, "W57 divergence_scan"),
    2647: (3, 45, "W57 divergence_scan"),
    3011: (3, 48, "W81 scan"),
    3163: (3, 49, "W81 scan"),
    3251: (3, 49, "W57 crosscheck (recomputed)"),
    3371: (3, 50, "W81 scan"),
    3001: (1, 27, "W62 scan"),
    3037: (1, 28, "W81 scan"),
    4001: (1, 32, "W62 scan"),
}


def formula_kstar(p):
    f = 3 if p % 4 == 3 else 1
    k = 1
    while (2 * k + 1) ** 2 < f * p:
        k += 1
    return k


rows = []
for p, (m4, obs, src) in sorted(EXISTING.items()):
    pred = formula_kstar(p)
    rows.append({"p": p, "p_mod_4": m4, "observed_kstar": obs,
                 "predicted_kstar": pred, "match": obs == pred,
                 "source": src})

for fname in ["output/new_primes_audit.json", "output/mod8_audit.json"]:
    obj = json.loads((HERE / fname).read_text())
    for r in obj["results"]:
        p = r["p"]
        bad = [x["k"] for x in r["rows"] if not x["match"]]
        obs = min(bad) if bad else None
        pred = formula_kstar(p)
        rows.append({"p": p, "p_mod_4": p % 4, "p_mod_8": p % 8,
                     "observed_kstar": obs, "predicted_kstar": pred,
                     "match": obs == pred, "source": fname})

out = {"rows": rows, "all_match": all(r["match"] for r in rows)}
(HERE / "output" / "boundary_formula_check.json").write_text(json.dumps(out, indent=1) + "\n")
for r in rows:
    print(f"p={r['p']:5d} mod4={r['p_mod_4']} obs={r['observed_kstar']} "
          f"pred={r['predicted_kstar']} match={r['match']}")
print("all_match =", out["all_match"], "n =", len(rows))
