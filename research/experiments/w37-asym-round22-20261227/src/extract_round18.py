#!/usr/bin/env python3
"""Recover an explicit stabilizing ambient involution h=g B g^-1 for each of
the 11 tracked round18 SAT models by recording a walk path to known1428."""
from __future__ import annotations
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE / "src"))
import transport  # noqa: E402

rs = [json.loads(l) for l in (ROOT / "research/experiments/w37-asym-sat-round18-20261226/results.jsonl").read_text().splitlines() if l.strip()]
out = []
for i, r in enumerate(rs):
    D = int(r["hex"], 16)
    t0 = time.time()
    st = transport.transport_for_mask(D, max_steps=5000000, seed=2026122600 + i)
    rec = dict(idx=i, hex=r["hex"], profile=r["profile_label"], aut_line=r["aut_line"], aut_bip=r["aut_bip"],
               overlap_Y0=r["overlap_Y0"], hit_step=st.get("hit_step"), success=st.get("success"),
               line_fixed=st.get("line_fixed"), line_pairs=st.get("line_pairs"), h_matrix=st.get("h_matrix"),
               elapsed=round(time.time() - t0, 2))
    out.append(rec)
    print(i, r["hex"][:12], "hit", rec["hit_step"], "success", rec["success"], "fixed", rec["line_fixed"], "t", rec["elapsed"], flush=True)
(HERE / "out" / "round18_transports.json").write_text(json.dumps(out, indent=1) + "\n")
print("all success", all(x["success"] for x in out), "count", len(out))
