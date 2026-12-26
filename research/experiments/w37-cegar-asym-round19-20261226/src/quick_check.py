#!/usr/bin/env python3
"""Quick independent validation + transport/stabilizer check for every model row
currently under models/*.jsonl.  Also writes geometry.txt and Aut batch tasks."""
from __future__ import annotations
import json, struct, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE / "src"))
import common, transport

lines, pt_lines = common.load_geometry()
pools = common.load_pools()
y0 = set(json.loads((ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json").read_text())["solution"])
rows = []
for p in sorted((HERE / "models").glob("*.jsonl")):
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            rows.append((p.name, json.loads(ln)))
# dedupe by hex preserving order
seen = set(); uniq = []
for src, r in rows:
    if r["hex"] not in seen:
        seen.add(r["hex"]); uniq.append(dict(r, src_file=src))
res = []
for r in uniq:
    m = int(r["hex"], 16)
    H, ok = common.validate_mask(m, lines)
    prof = common.profile_of(H, lines, pt_lines) if ok else None
    rec = dict(hex=r["hex"], tag=r["tag"], solver=r["solver"], src_file=r["src_file"],
               valid=bool(ok and len(H) == 100 and r.get("lines") == H),
               n_lines=len(H), loads_hist=dict(sorted(__import__("collections").Counter(
                   sum(1 for l in H if p in lines[l]) for p in range(400)).items())),
               profile=prof, profile_label=common.profile_label(prof) if prof else None,
               overlap_Y0=len(y0 & set(H)), in_old1428=m in set(pools["1428"]),
               in_known1621=m in set(pools["1621"]), in_known10080=m in set(pools["10080"]))
    t0 = time.time()
    tr = transport.transport_for_mask(m, max_steps=3000000, seed=888800 + len(res))
    rec["walk_hit_step"] = tr.get("hit_step", 0)
    rec["transport_success"] = bool(tr.get("success"))
    rec["walk_elapsed"] = tr.get("walk_elapsed", 0)
    if rec["transport_success"]:
        rec["h_matrix"] = tr["h_matrix"]; rec["h_perm"] = tr["h_perm"]
        rec["line_fixed"] = tr["line_fixed"]; rec["line_pairs"] = tr["line_pairs"]
        rec["stabilizes_D"] = bool(transport.apply_perm_to_mask(tr["h_perm"], m) == m)
    rec["check_elapsed"] = round(time.time() - t0, 2)
    res.append(rec)
    print("CHECK", rec["tag"], rec["hex"][:16], "valid", rec["valid"], "prof", rec["profile_label"],
          "ovY0", rec["overlap_Y0"], "walk", rec["walk_hit_step"], "h_ok", rec["transport_success"],
          "h_fixed", rec.get("line_fixed"), "in1428", rec["in_old1428"], "in10080", rec["in_known10080"], flush=True)
# geometry + Aut batch input for all unique hexes
geom = HERE / "out" / "geometry.txt"
with open(geom, "w", encoding="ascii") as f:
    f.write("400 400\n")
    for L in lines:
        f.write(" ".join(str(p) for p in L) + "\n")
taskfile = HERE / "out" / "tasks.bin"
hexes = [r["hex"] for r in uniq]
with open(taskfile, "wb") as f:
    f.write(struct.pack("<I", len(hexes)))
    for h in hexes:
        mm = int(h, 16); ls = [l for l in range(400) if (mm >> l) & 1]
        f.write(struct.pack("<100H", *ls))
(HERE / "out" / "quick_check.json").write_text(json.dumps(dict(models=res, auto_tasks=hexes), indent=1) + "\n")
print("total rows", len(rows), "unique", len(uniq), "valid", sum(1 for r in res if r["valid"]),
      "walk_hits", sum(1 for r in res if r["transport_success"]))
