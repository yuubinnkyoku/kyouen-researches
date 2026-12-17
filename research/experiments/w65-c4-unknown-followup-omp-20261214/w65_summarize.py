"""W65: aggregate the 100k W64 sweep with the W65 1M Cadical195 / Glucose4 probes."""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

W65 = json.loads((HERE / "output" / "w65_status.json").read_text(encoding="utf-8"))
BASELINE = json.loads((W64 / "output" / "w64_c4_p2207.json").read_text(encoding="utf-8"))

rows = {}
for rec in BASELINE["records"]:
    rows.setdefault(rec["k"], {})["w64_100k_cadical195"] = {
        "status": rec["status"], "conflicts": rec.get("conflicts"),
        "seconds": rec.get("seconds"), "drat": rec.get("check", {}).get("verdict")}
for rec in W65["records"]:
    key = f"w65_1m_{rec['solver']}"
    rows.setdefault(rec["k"], {})[key] = {
        "status": rec["status"], "conflicts": rec.get("conflicts"),
        "seconds": rec.get("seconds"), "proof_lines": rec.get("proof_lines"),
        "proof_bytes": rec.get("proof_bytes"),
        "drat": rec.get("check", {}).get("verdict")}

UNKNOWN_100K = sorted(k for k, r in rows.items()
                      if r["w64_100k_cadical195"]["status"] == "UNKNOWN")
out = {"unknown_at_100k": UNKNOWN_100K, "rows": dict(sorted(rows.items()))}
(HERE / "output" / "w65_table.json").write_text(
    json.dumps(out, indent=1, sort_keys=False) + "\n", encoding="utf-8")

hdr = f"{'k':>3} | {'W64 100k':>18} | {'W65 1M cadical195':>22} | {'W65 1M glucose4':>22}"
print(hdr)
print("-" * len(hdr))
for k in sorted(rows):
    r = rows[k]

    def cell(name):
        v = r.get(name)
        if not v:
            return "-"
        extra = ""
        if v.get("drat"):
            extra = " V" if v["drat"] == "VERIFIED" else f" {v['drat']}"
        return f"{v['status']}{extra}"

    print(f"{k:>3} | {cell('w64_100k_cadical195'):>18} | "
          f"{cell('w65_1m_cadical195'):>22} | {cell('w65_1m_glucose4'):>22}")
