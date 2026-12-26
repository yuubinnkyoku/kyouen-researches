#!/usr/bin/env python3
"""Aggregate + independently revalidate every CP-SAT output; compare E24 finds with round19 census."""
import json
from collections import Counter, defaultdict
from pathlib import Path

from geom import Geom, HERE, R18, R19

g = Geom()
D = {14, 85, 140, 188, 236, 284, 332, 380, 16, 86, 143, 200, 208, 265, 322, 372}

# --- rebuild round19 / round18 known E24 and E16 mask sets from raw tracked TSVs ---
known_e24 = set()
known_e16 = set()
raw_sources = []
for fn in sorted(R19.glob("*.tsv")):
    name = fn.name
    if name.startswith("seeds_"):
        continue
    for ln in fn.read_text(encoding="utf-8", errors="replace").splitlines():
        f = ln.split("\t")
        if ln.startswith("VISIT\t") and len(f) > 5:
            E, h = int(f[4]), f[5]
            if E == 24:
                known_e24.add(h)
            if E == 16:
                known_e16.add(h)
        elif ln.startswith("TASK\t") and len(f) > 15:
            mode = f[1]
            try:
                E = int(f[6]) if mode == "kopt2" else int(f[7])
                h = f[15] if mode == "kopt2" else f[12]
            except Exception:
                continue
            if len(h) == 100:
                if E == 24:
                    known_e24.add(h)
                if E == 16:
                    known_e16.add(h)
        elif ln.startswith("HIT\t") and len(f) > 6:
            pass
for ln in (R19 / "seeds_all.tsv").read_text().splitlines()[1:]:
    f = ln.split("\t")
    if int(f[5]) == 24:
        known_e24.add(f[6])
    if int(f[5]) == 16:
        known_e16.add(f[6])
# validate known sets quickly
for h in list(known_e24):
    assert g.eval_hex(h)["E"] == 24
for h in list(known_e16):
    assert g.eval_hex(h)["E"] == 16
print("round19 raw known E24 masks:", len(known_e24), "E16 masks:", len(known_e16))

# --- collect our outputs ---
files = ["stage1.jsonl", "smoke.jsonl", "stage1b.jsonl", "stage2.jsonl", "stage3.jsonl", "e24_batch1.jsonl", "e24_batch2.jsonl", "largek.jsonl"]
rows = []
for fn in files:
    p = HERE / fn
    if not p.exists():
        continue
    for ln in p.read_text().splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln)
        if "error" in r:
            rows.append(r)
            continue
        r["_file"] = fn
        if "hex" in r:
            rec = g.eval_hex(r["hex"])
            assert rec["E"] == r["E"], (fn, r["tag"], rec["E"], r["E"])
            r["_verified_E"] = rec["E"]
            r["_hist"] = rec["hist"]
            r["_low"] = rec["low"]
            r["_high"] = rec["high"]
            r["_in_round19_E24"] = r["hex"] in known_e24 if rec["E"] == 24 else None
            r["_in_round19_E16"] = r["hex"] in known_e16 if rec["E"] == 16 else None
            r["_new_beyond_round19"] = (r["hex"] not in known_e24) if rec["E"] == 24 else None
        rows.append(r)

valid = [r for r in rows if "error" not in r]
print("\nrows:", len(rows), "valid:", len(valid), "errors:", len(rows) - len(valid))

# --- summary per job category ---
summary = {"jobs_total": len(valid), "jobs_errors": len(rows) - len(valid), "by_status": {}, "by_kind_bucket": {}}
hist_status = Counter()
for r in valid:
    hist_status[(r["model"], r["status"], "opt" if r.get("optimize") else "bound")] += 1
summary["by_status"] = {f"{a}|{b}|{c}": n for (a, b, c), n in sorted(hist_status.items())}
# proven statements
proven_opt = [r for r in valid if r.get("optimize") and r["status"] == "OPTIMAL"]
proven_infeas = [r for r in valid if not r.get("optimize") and r["status"] == "INFEASIBLE"]
feasible = [r for r in valid if r["status"] in ("OPTIMAL", "FEASIBLE")]
print("OPTIMAL proofs:", len(proven_opt), " INFEASIBLE decisions:", len(proven_infeas), " feasible:", len(feasible))
print("statuses:", summary["by_status"])
for r in valid:
    print(" ", r["_file"], r.get("tag"), "model", r["model"], "k", r["k"], "bound", r.get("bound"),
          "status", r["status"], "E", r.get("E"), "obj", r.get("objective"), "bb", r.get("best_bound"),
          "wall", r["wall_s"], "is_seed", r.get("is_seed"))

# --- E16 statements ---
e16_opt = [r for r in valid if r.get("seed_E") == 16 and r.get("optimize") and r["status"] == "OPTIMAL"]
e16_summary = []
for r in sorted(e16_opt, key=lambda x: x["k"]):
    e16_summary.append({"tag": r["tag"], "model": r["model"], "k": r["k"],
                        "F_size": len(r["F"]) if r.get("F") else None,
                        "extras": (len(r["F"]) - 28) if r.get("F") else None,
                        "status": r["status"], "minE": r["objective"], "best_bound": r["best_bound"],
                        "wall_s": r["wall_s"], "seed_hex": r["seed_hex"], "returned_hex": r["hex"],
                        "returned_is_seed": r["is_seed"]})
print("\nE16 proven OPTIMAL summaries:")
for x in e16_summary:
    print(" ", x["tag"], "k", x["k"], "minE", x["minE"], "bound", x["best_bound"], "wall", x["wall_s"], "seed?", x["returned_is_seed"])

# --- E24 statements ---
e24_rows = [r for r in valid if r.get("seed_E") == 24]
e24_opt = [r for r in e24_rows if r.get("optimize") and r["status"] == "OPTIMAL"]
e24_alt = []
for r in sorted(e24_opt, key=lambda x: x["tag"]):
    item = {"tag": r["tag"], "k": r["k"], "status": r["status"], "minE": r["objective"],
            "best_bound": r["best_bound"], "wall_s": r["wall_s"], "seed_hex": r["seed_hex"],
            "returned_hex": r["hex"], "returned_is_seed": r["is_seed"],
            "n_removed": len(r["seed_removed"]), "n_added": len(r["seed_added"]),
            "removed": r["seed_removed"], "added": r["seed_added"],
            "in_round19_E24": r.get("_in_round19_E24"), "new_beyond_round19": r.get("_new_beyond_round19"),
            "new_E": r["E"], "hist": r["_hist"],
            "defects_outside_D": not ((set(r["_low"]) | set(r["_high"])) & D)}
    e24_alt.append(item)
print("\nE24 proven OPTIMAL rows:", len(e24_alt))
for x in e24_alt:
    print(" ", x["tag"], "k", x["k"], "minE", x["minE"], "bound", x["best_bound"], "seed?", x["returned_is_seed"],
          "removed", x["n_removed"], "added", x["n_added"], "inR19", x["in_round19_E24"], "NEW", x["new_beyond_round19"],
          "outsideD", x["defects_outside_D"], "wall", x["wall_s"])
new_e24 = sorted({x["returned_hex"] for x in e24_alt if not x["returned_is_seed"]})
new_e24_not_r19 = sorted(h for h in new_e24 if h not in known_e24)
all_returned = sorted({r["hex"] for r in valid if r.get("hex")})
print("\nDistinct alternate E24 masks returned:", len(new_e24), "of which not in round19 known E24:", len(new_e24_not_r19))
print("distinct returned hexes overall:", len(all_returned))
for h in new_e24_not_r19:
    rec = g.eval_hex(h)
    print("  NEW E24", h, "hist", rec["hist"], "low", rec["low"], "high", rec["high"])

# returning new E24 masks list for report
result = {
    "round19_known_E24_count_rebuilt": len(known_e24),
    "round19_known_E16_count_rebuilt": len(known_e16),
    "jobs_total": len(valid), "jobs_errors": len(rows) - len(valid),
    "by_status": summary["by_status"],
    "E16_proven_optimal": e16_summary,
    "E16_decision_infeasible": [
        {"tag": r["tag"], "bound": r["bound"], "status": r["status"], "wall_s": r["wall_s"], "k": r["k"]}
        for r in valid if r.get("seed_E") == 16 and not r.get("optimize")],
    "E24_proven_optimal": e24_alt,
    "E24_alternate_masks_returned": new_e24,
    "E24_alternate_masks_new_beyond_round19": new_e24_not_r19,
    "all_rows": [{k: v for k, v in r.items() if not k.startswith("_") and k != "chosen"} for r in valid],
}
(HERE / "results.json").write_text(json.dumps(result, indent=1) + "\n")
print("\nwrote results.json")
