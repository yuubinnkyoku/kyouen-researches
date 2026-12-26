#!/usr/bin/env python3
"""Fast independent validation + raw stabilizer verification + Aut tasks for ALL rows."""
from __future__ import annotations
import json, struct, sys, time
from collections import Counter
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "src"))
import common, transport
ROOT = HERE.parents[1]
lines, pt_lines = common.load_geometry()
pools = common.load_pools()
y0 = set(json.loads((ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json").read_text())["solution"])
rows = []
for p in sorted((HERE / "models").glob("*.jsonl")):
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.strip(): rows.append((p.name, json.loads(ln)))
I = np.eye(4, dtype=np.int64)
res = []
for src, r in rows:
    m = int(r["hex"], 16); H, ok = common.validate_mask(m, lines); prof = common.profile_of(H, lines, pt_lines) if ok else None
    hmat = np.array(r["h_matrix"], dtype=np.int64) % 7
    hh = (hmat @ hmat) % 7
    involution = bool(np.array_equal(hh, I) or np.array_equal(hh, (6 * I) % 7))
    hp_computed = transport.line_perm_from_matrix(hmat)
    hp_ok = bool(hp_computed == r["h_perm"])
    stabilizes = bool(transport.apply_perm_to_mask(hp_computed, m) == m)
    fixed = sum(1 for l in range(400) if hp_computed[l] == l)
    sq = all(hp_computed[hp_computed[l]] == l for l in range(400))
    h_ok = bool(involution and hp_ok and stabilizes and fixed == 8 and sq)
    rec = dict(src_file=src, tag=r["tag"], solver=r["solver"], seed=r["seed"], perm=r["perm"], rndphase=r["rndphase"], shuffle=r["shuffle"], pool=r["pool"], idx=r["idx"],
               hex=r["hex"], lines=H, valid=bool(ok and len(H) == 100 and r.get("lines") == H),
               loads_hist={str(k): v for k, v in sorted(Counter(sum(1 for l in H if p in lines[l]) for p in range(400)).items())},
               profile=prof, profile_label=common.profile_label(prof) if prof else None, overlap_Y0=len(y0 & set(H)),
               in_old1428=m in set(pools["1428"]), in_known1621=m in set(pools["1621"]), in_known10080=m in set(pools["10080"]),
               worker_solve_elapsed=r["solve_elapsed"], worker_total_elapsed=r["total_elapsed"], worker_walk_hit_step=r["walk_hit_step"],
               worker_walk_elapsed=r.get("walk_elapsed"), worker_h_clause_added=r.get("h_clause_added"), h_matrix=r["h_matrix"], h_perm=hp_computed,
               h_involution=involution, h_squared_minus_I=bool(np.array_equal(hh, (6*I)%7)), h_perm_matches_matrix=hp_ok, h_stabilizes_D=stabilizes,
               h_fixed_lines=fixed, h_pairs=(400-fixed)//2, h_sq_ok=bool(sq), h_verified=h_ok)
    # independent line-membership walk replay? worker path was not persisted; h is independently verified.
    res.append(rec)
    print("CHECK", rec["tag"], "idx", rec["idx"], rec["hex"][:24], "valid", rec["valid"], "loads", rec["loads_hist"], "prof", rec["profile_label"], "ovY0", rec["overlap_Y0"], "literal1428/10080", rec["in_old1428"], rec["in_known10080"], "h_verified", h_ok, "walk_worker", rec["worker_walk_hit_step"], flush=True)
geom = HERE / "out" / "geometry.txt"
with open(geom, "w", encoding="ascii") as f:
    f.write("400 400\n")
    for L in lines: f.write(" ".join(str(p) for p in L) + "\n")
with open(HERE / "out" / "tasks.bin", "wb") as f:
    f.write(struct.pack("<I", len(res)))
    for r in res: f.write(struct.pack("<100H", *r["lines"]))
(HERE / "out" / "fast_check.json").write_text(json.dumps(dict(rows=len(rows), unique=len(res), models=res), indent=1) + "\n")
print("TOTAL", len(rows), "unique", len(res), "valid", sum(r["valid"] for r in res), "h_verified", sum(r["h_verified"] for r in res))
