#!/usr/bin/env python3
"""public_ledger_refresh.py -- n11 public-main verdict-consolidation ledger refresh
(1015z long-lane session, 2026-12-18; 1300z edition with the docstring and
the two coverage-summary metadata lines updated for this kit; consumes the
0935z indef26 closure CSV as the 69th source).

Consolidates EVERY per-row verdict source published on public main (assembled
results-gate-*.csv files in lane/completion/segment/battery kits, plus copies
republished inside xcheck/reference kits) with the 160th-host public ledger
(2026-12-07 snapshot, itself consolidating r544end.cache, 143rd asm CSVs,
segment CSVs, lane logs and the 158th 100M resolutions) into ONE refreshed,
independently-checkable public ledger.

No new measurements. Joins only. Merge-safety audits:
  - row-level: key/legal/verdict/node agreement across every source pair
  - key-level: WIN/LOSS conflict detection across duplicate-key rows
  - baseline-vs-CSV agreement (incl. cap-escalation accounting)
  - serving-class (probe-range owner) cross-checks
  - X0: sha256 of every consumed input vs its kit MANIFEST-sha256

Verdict semantics: 1 = WIN, 2 = LOSS, 0 = INDET at cap (cap-dependent).
result values are per-row df-pn engine results, NOT board verdicts.
Verdicts are NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. 11x11 empty board: UNKNOWN.
"""
import bisect
import hashlib
import json
import os
import sys

IN = "/home/user/work/in4"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/work/out-run1"
os.makedirs(OUT, exist_ok=True)

def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def repo_path_of(local_name):
    return local_name.replace("__", "/")

# ---------------------------------------------------------------- X0 pass
# every consumed input: sha256 vs its kit MANIFEST-sha256 (when the kit has one)
manifests = {}   # kit dir -> {relpath: sha}
for fn in sorted(os.listdir(IN)):
    if not fn.endswith("MANIFEST-sha256") and not fn.endswith("MANIFEST-sha256.txt"):
        continue
    rp = repo_path_of(fn)
    kit = rp.split("/")[2]
    d = {}
    with open(os.path.join(IN, fn)) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(None, 1)
            if len(parts) != 2:
                continue
            h, rel = parts
            d[rel.strip().lstrip("./")] = h
    manifests[kit] = d

x0_lines = []
x0_bad = 0
consumed = []  # (local, kit, relpath)
for fn in sorted(os.listdir(IN)):
    if fn.endswith("MANIFEST-sha256") or fn.endswith("MANIFEST-sha256.txt"):
        continue
    rp = repo_path_of(fn)
    parts = rp.split("/")
    if len(parts) < 5 or parts[0] != "research" or parts[1] != "experiments":
        continue  # session scratch files (manifest path lists), not kit inputs
    # research/experiments/<kit>/<subdirs...>/<file>
    kit = parts[2]
    rel = "/".join(parts[3:])
    local_sha = sha256_file(os.path.join(IN, fn))
    consumed.append((fn, kit, rel))
    if kit in manifests and rel in manifests[kit]:
        ok = manifests[kit][rel] == local_sha
        x0_lines.append(f"{'MATCH' if ok else 'MISMATCH'} {rp} {local_sha}")
        if not ok:
            x0_bad += 1
    elif kit in manifests:
        x0_lines.append(f"NOT-IN-MANIFEST {rp} {local_sha}")
        x0_bad += 1
    else:
        x0_lines.append(f"NO-MANIFEST {rp} {local_sha}")
with open(os.path.join(OUT, "x0-inputs.txt"), "w") as f:
    f.write("\n".join(x0_lines) + "\n")

# ------------------------------------------------- baseline (160th ledger)
base_dir = "research/experiments/n11-verdict-consolidation-ledger-one-hundred-sixtieth-host"
class_ranges = []   # (min, max, class_id, root, group_third, rows_total, status_base)
class_by_id = {}
with open(os.path.join(IN, (base_dir + "/class-health.csv").replace("/", "__"))) as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("class_id"):
            continue
        p = line.split(",")
        cid, root, g3, rt, rm, w, l, i, st, pmin, pmax = p
        class_ranges.append((int(pmin), int(pmax), int(cid), int(root), int(g3), int(rt), st))
        class_by_id[int(cid)] = dict(root=int(root), group_third=int(g3), rows_total=int(rt),
                                    base_measured=int(rm), base_win=int(w), base_loss=int(l),
                                    base_indef=int(i), base_status=st, probe_min=int(pmin),
                                    probe_max=int(pmax))
class_ranges.sort()
range_starts = [r[0] for r in class_ranges]

def serving_class(row):
    idx = bisect.bisect_right(range_starts, row) - 1
    if idx < 0:
        return None
    r = class_ranges[idx]
    if r[0] <= row <= r[1]:
        return r[2]
    return None

base_rows = {}
with open(os.path.join(IN, (base_dir + "/measured-rows.csv").replace("/", "__"))) as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("probe_order"):
            continue
        p = line.split(",")
        po = int(p[0])
        base_rows[po] = dict(s5_index=p[1], lo=p[2], hi=p[3], legal=int(p[4]),
                             serving_class=int(p[5]), closure_first=p[6], closure_third=p[7],
                             verdict=int(p[8]), label=p[9], sources=p[10])

# ------------------------------------------------------------- CSV sources
# measurement record per row per source:
#   src tag, key(lo:hi), legal, cap, verdict, nodes, third_verdict, third_nodes, third_cap, third_pair
meas = {}   # row -> list of (tag, m)
source_files = []  # (tag, kit, relpath, csv_class, role)
conflicts = {"ROW_KEY": [], "ROW_LEGAL": [], "ROW_VERDICT": [], "ROW_NODE": [],
             "ROW_THIRD": [], "BASELINE": [], "KEY": [], "RANGE": [], "BASE_CLASS": []}

def add_meas(row, tag, m):
    meas.setdefault(row, []).append((tag, m))

for (fn, kit, rel) in consumed:
    if not rel.endswith(".csv") or "results-gate" not in rel:
        continue
    role = "primary"
    if any(s in kit for s in ("xcheck", "reference", "rerun", "prereg", "delta-census", "crossread")):
        role = "copy"
    # class from filename results-gate-<class>[.published].csv
    base = rel.rsplit("/", 1)[1]
    cls = base.replace("results-gate-", "").replace(".published.csv", "").replace(".csv", "")
    tag = kit.replace("n11-", "") + ":" + rel.rsplit("/", 1)[1]
    source_files.append((tag, kit, rel, cls, role))
    with open(os.path.join(IN, fn)) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("row,key"):
                continue
            p = line.split(",")
            row = int(p[0])
            key = p[1]
            legal = int(p[2])
            cap = int(p[3])
            verdict = int(p[4])
            nodes = int(p[5])
            tv = tn = tc = tp = None
            if len(p) >= 10 and p[6] not in ("C", "4"):
                if p[6] != "None":
                    tv = int(p[6])
                tn = None if p[7] == "None" else int(p[7])
                tc = None if p[8] == "None" else int(p[8])
                tp = p[9]
            sc = serving_class(row)
            if sc is None:
                conflicts["RANGE"].append(f"{tag} r{row} outside probe ranges")
            m = dict(key=key, legal=legal, cap=cap, verdict=verdict, nodes=nodes,
                     tv=tv, tn=tn, tc=tc, tp=tp, cls=cls, serving=sc)
            add_meas(row, tag, m)

# ------------------------------------------------------ row-level merge
ledger = {}   # row -> merged dict
for row, entries in sorted(meas.items()):
    keys = set(e[1]["key"] for e in entries)
    if len(keys) > 1:
        conflicts["ROW_KEY"].append(f"r{row} keys {sorted(keys)}")
    legals = set(e[1]["legal"] for e in entries)
    if len(legals) > 1:
        conflicts["ROW_LEGAL"].append(f"r{row} legal {sorted(legals)}")
    decisive = [(t, e) for (t, e) in entries if e["verdict"] in (1, 2)]
    dvs = set(e["verdict"] for (t, e) in decisive)
    if len(dvs) > 1:
        conflicts["ROW_VERDICT"].append(f"r{row} verdicts {sorted(dvs)} tags {[t for t,_ in decisive]}")
    # node agreement at same cap among decisive
    bycap = {}
    for (t, e) in decisive:
        bycap.setdefault((e["cap"], e["verdict"]), set()).add((e["nodes"], t))
    for (cap, v), s in bycap.items():
        if len(set(x[0] for x in s)) > 1:
            conflicts["ROW_NODE"].append(f"r{row} cap {cap} verdict {v} nodes {sorted(s)}")
    # third agreement at same cap
    thirds = [(t, e) for (t, e) in entries if e["tv"] in (1, 2)]
    tbycap = {}
    for (t, e) in thirds:
        tbycap.setdefault(e["tc"], set()).add((e["tv"], e["tn"], t))
    for cap, s in tbycap.items():
        if len(set(x[:2] for x in s)) > 1:
            conflicts["ROW_THIRD"].append(f"r{row} third cap {cap} {sorted(s)}")
    # baseline agreement
    if row in base_rows:
        b = base_rows[row]
        bkey = f"{b['lo']}:{b['hi']}"
        if bkey not in keys:
            conflicts["BASELINE"].append(f"r{row} baseline key {bkey} vs csv {sorted(keys)}")
        if b["legal"] not in legals:
            conflicts["BASELINE"].append(f"r{row} baseline legal {b['legal']} vs csv {sorted(legals)}")
        if b["verdict"] in (1, 2) and dvs and b["verdict"] not in dvs:
            conflicts["BASELINE"].append(f"r{row} baseline {b['verdict']} vs csv decisive {sorted(dvs)}")
    # merge
    if dvs:
        verdict = dvs.pop()
        caps = set(e["cap"] for (t, e) in decisive)
        cap = min(e["cap"] for (t, e) in decisive if e["verdict"] == verdict)
        nodes = min(e["nodes"] for (t, e) in decisive if e["verdict"] == verdict and e["cap"] == cap)
    else:
        verdict = 0
        cap = max(e["cap"] for (t, e) in entries)
        nodes = None
    tv = tn = tc = tp = None
    if thirds:
        tc = min(e["tc"] for (t, e) in thirds)
        cand = [(e["tv"], e["tn"], e["tp"]) for (t, e) in thirds if e["tc"] == tc]
        tv, tn, tp = cand[0]
    two_impl = 1 if (verdict in (1, 2) and tv in (1, 2) and verdict == tv) else 0
    ledger[row] = dict(key=sorted(keys)[0], legal=sorted(legals)[0], verdict=verdict,
                       cap=cap, nodes=nodes, tv=tv, tn=tn, tc=tc, tp=tp,
                       two_impl=two_impl,
                       tags=sorted(set(t for (t, e) in entries)),
                       meas_classes=sorted(set(e["cls"] for (t, e) in entries)))

# baseline-only rows (not covered by any CSV source)
for row, b in base_rows.items():
    if row in ledger:
        continue
    ledger[row] = dict(key=f"{b['lo']}:{b['hi']}", legal=b["legal"], verdict=b["verdict"],
                       cap=None, nodes=None, tv=None, tn=None, tc=None, tp=None,
                       two_impl=0, tags=["baseline:" + b["sources"]], meas_classes=[])

# serving class cross-checks
for row, m in ledger.items():
    sc = serving_class(row)
    if row in base_rows and base_rows[row]["serving_class"] != sc:
        conflicts["BASE_CLASS"].append(f"r{row} baseline serving {base_rows[row]['serving_class']} vs range owner {sc}")

# ------------------------------------------------------ key-level merge
bykey = {}
for row, m in ledger.items():
    bykey.setdefault(m["key"], []).append(row)
key_conflicts = []
dup_groups = []
for key, rows in sorted(bykey.items()):
    rows.sort()
    dvs = set(ledger[r]["verdict"] for r in rows if ledger[r]["verdict"] in (1, 2))
    if len(dvs) > 1:
        key_conflicts.append((key, rows, sorted(dvs)))
    if len(rows) > 1:
        dup_groups.append((key, rows))
for (key, rows, dvs) in key_conflicts:
    conflicts["KEY"].append(f"key {key} rows {rows} verdicts {dvs}")

# ------------------------------------------------------- class health now
now = {}
for cid, d in class_by_id.items():
    now[cid] = dict(rows_measured=0, win=0, loss=0, indef=0)
for row, m in ledger.items():
    sc = serving_class(row)
    if sc is None:
        continue
    n = now[sc]
    n["rows_measured"] += 1
    if m["verdict"] == 1:
        n["win"] += 1
    elif m["verdict"] == 2:
        n["loss"] += 1
    else:
        n["indef"] += 1

def status_of(cid):
    n = now[cid]
    rt = class_by_id[cid]["rows_total"]
    if n["rows_measured"] == 0:
        return "unmeasured"
    if n["win"] >= 1:
        return "win_hit"
    if n["rows_measured"] == rt and n["indef"] == 0:
        return "all_loss_full"
    return "all_loss_partial"

newly_full = []
status_changes = []
for cid in sorted(class_by_id):
    st = status_of(cid)
    bst = class_by_id[cid]["base_status"]
    if st != bst:
        status_changes.append((cid, bst, st))
    if st == "all_loss_full" and bst != "all_loss_full":
        newly_full.append(cid)

# ---------------------------------------------------------------- outputs
label = {0: "INDET", 1: "WIN", 2: "LOSS"}
with open(os.path.join(OUT, "ledger-measured-rows.csv"), "w") as f:
    f.write("probe_order,lo,hi,legal,serving_class,verdict,verdict_label,decisive_cap,decisive_nodes,third_verdict,third_nodes,third_cap,third_pair,two_impl,measured_classes,sources\n")
    for row in sorted(ledger):
        m = ledger[row]
        lo, hi = m["key"].split(":")
        s5 = base_rows[row]["s5_index"] if row in base_rows else ""
        f.write(",".join(str(x) for x in [
            row, lo, hi, m["legal"], serving_class(row), m["verdict"], label[m["verdict"]],
            m["cap"] if m["cap"] is not None else "", m["nodes"] if m["nodes"] is not None else "",
            m["tv"] if m["tv"] is not None else "", m["tn"] if m["tn"] is not None else "",
            m["tc"] if m["tc"] is not None else "", m["tp"] if m["tp"] else "",
            m["two_impl"], ";".join(m["meas_classes"]), ";".join(m["tags"])]) + "\n")

with open(os.path.join(OUT, "class-health-refresh.csv"), "w") as f:
    f.write("class_id,root,group_third,rows_total,rows_measured_base,rows_measured_now,win,loss,indef,status_base,status_now\n")
    for cid in sorted(class_by_id):
        d = class_by_id[cid]
        n = now[cid]
        f.write(f"{cid},{d['root']},{d['group_third']},{d['rows_total']},{d['base_measured']},{n['rows_measured']},{n['win']},{n['loss']},{n['indef']},{d['base_status']},{status_of(cid)}\n")

roots = {}
for cid, d in class_by_id.items():
    r = roots.setdefault(d["root"], dict(classes=0, win_hit=0, all_loss_full=0, all_loss_partial=0, unmeasured=0, rows_total=0, rows_measured=0))
    r["classes"] += 1
    r["rows_total"] += d["rows_total"]
    r["rows_measured"] += now[cid]["rows_measured"]
    st = status_of(cid)
    if st == "win_hit": r["win_hit"] += 1
    elif st == "all_loss_full": r["all_loss_full"] += 1
    elif st == "all_loss_partial": r["all_loss_partial"] += 1
    else: r["unmeasured"] += 1
with open(os.path.join(OUT, "per-root-refresh.csv"), "w") as f:
    f.write("root,classes_total,classes_win_hit,classes_all_loss_full,classes_all_loss_partial,classes_unmeasured,rows_total,rows_measured,rows_remaining\n")
    for rt in sorted(roots):
        r = roots[rt]
        f.write(f"{rt},{r['classes']},{r['win_hit']},{r['all_loss_full']},{r['all_loss_partial']},{r['unmeasured']},{r['rows_total']},{r['rows_measured']},{r['rows_total']-r['rows_measured']}\n")

with open(os.path.join(OUT, "dup-key-groups.tsv"), "w") as f:
    f.write("key\tmember_rows\tmember_classes\tverdicts\tall_measured_decisive\n")
    for (key, rows) in dup_groups:
        vs = [str(ledger[r]["verdict"]) for r in rows]
        cls = [str(serving_class(r)) for r in rows]
        allm = all(ledger[r]["verdict"] in (1, 2) for r in rows)
        f.write(f"{key}\t{';'.join(str(r) for r in rows)}\t{';'.join(cls)}\t{';'.join(vs)}\t{allm}\n")

n_rows = len(ledger)
vc = {1: 0, 2: 0, 0: 0}
for m in ledger.values():
    vc[m["verdict"]] += 1
new_rows = sorted(r for r in ledger if r not in base_rows)
indef_rows = sorted(r for r in ledger if ledger[r]["verdict"] == 0)
cross_class = []
for row, m in ledger.items():
    sc = serving_class(row)
    for c in m["meas_classes"]:
        if c.isdigit() and int(c) != sc:
            cross_class.append((row, sc, int(c)))
two_impl_n = sum(1 for m in ledger.values() if m["two_impl"])
hi0 = sum(1 for m in ledger.values() if m["key"].endswith(":0"))

summary = {
    "kit": "n11-public-verdict-ledger-refresh-1015z-20261218",
    "baseline": "n11-verdict-consolidation-ledger-one-hundred-sixtieth-host (snapshot 2026-12-07T01:40Z)",
    "snapshot_utc": "2026-12-18T10:2xZ (fetch time)",
    "worklist_rows": 63758,
    "worklist_distinct_keys": 59962,
    "worklist_sha256_pin": "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
    "measured_rows_total": n_rows,
    "measured_rows_baseline": len(base_rows),
    "measured_rows_new_since_baseline": len(new_rows),
    "verdict_counts": {"WIN": vc[1], "LOSS": vc[2], "INDET": vc[0]},
    "distinct_keys_covered": len(bykey),
    "two_impl_agree_rows": two_impl_n,
    "hi0_keys_measured": hi0,
    "class_health_now": {
        "win_hit": sum(1 for c in class_by_id if status_of(c) == "win_hit"),
        "all_loss_full": sum(1 for c in class_by_id if status_of(c) == "all_loss_full"),
        "all_loss_partial": sum(1 for c in class_by_id if status_of(c) == "all_loss_partial"),
        "unmeasured": sum(1 for c in class_by_id if status_of(c) == "unmeasured"),
    },
    "class_health_base": {
        "win_hit": 44, "all_loss_full": 2, "all_loss_partial": 62, "unmeasured": 681,
    },
    "newly_all_loss_full_classes": newly_full,
    "status_changes": [{"class": c, "base": b, "now": n} for (c, b, n) in status_changes],
    "indef_rows": indef_rows,
    "dup_key_groups_measured": len(dup_groups),
    "dup_key_groups_decisive_agree": sum(1 for (k, rows) in dup_groups
                                         if len(set(ledger[r]["verdict"] for r in rows if ledger[r]["verdict"] in (1, 2))) == 1
                                         and any(ledger[r]["verdict"] in (1, 2) for r in rows)),
    "key_conflicts": len(key_conflicts),
    "row_conflicts": {k: len(v) for k, v in conflicts.items()},
    "cross_class_measurements": [{"row": r, "serving_class": s, "measured_by_class": c} for (r, s, c) in cross_class],
    "x0_inputs_bad": x0_bad,
    "sources_consumed": len(source_files),
    "epistemic": "11x11 empty board UNKNOWN; result=1/2 per-row df-pn engine results, NOT board verdicts; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only",
}
with open(os.path.join(OUT, "coverage-summary.json"), "w") as f:
    json.dump(summary, f, indent=1, sort_keys=False)
    f.write("\n")

with open(os.path.join(OUT, "conflicts.txt"), "w") as f:
    f.write(f"X0_BAD={x0_bad}\n")
    for k, v in conflicts.items():
        f.write(f"{k}={len(v)}\n")
        for line in v:
            f.write("  " + line + "\n")
    f.write(f"KEY_CONFLICTS={len(key_conflicts)}\n")
    for (key, rows, dvs) in key_conflicts:
        f.write(f"  key {key} rows {rows} verdicts {dvs}\n")

with open(os.path.join(OUT, "delta-vs-160th.txt"), "w") as f:
    f.write(f"measured rows: {len(base_rows)} -> {n_rows} (+{len(new_rows)})\n")
    f.write(f"distinct keys: 992 -> {len(bykey)}\n")
    f.write(f"verdicts: WIN 292 -> {vc[1]}, LOSS 848 -> {vc[2]}, INDET 3 -> {vc[0]}\n")
    f.write(f"new rows since baseline: {new_rows}\n")
    f.write(f"newly all_loss_full classes: {newly_full}\n")
    f.write(f"status changes: {len(status_changes)}\n")
    for (c, b, n) in status_changes:
        f.write(f"  class {c}: {b} -> {n}\n")

with open(os.path.join(OUT, "source-inventory.csv"), "w") as f:
    f.write("tag,kit,relpath,csv_class,role\n")
    for (tag, kit, rel, cls, role) in sorted(source_files):
        f.write(f"{tag},{kit},{rel},{cls},{role}\n")

print(f"LEDGER_OK rows={n_rows} (+{len(new_rows)} new) keys={len(bykey)} "
      f"win={vc[1]} loss={vc[2]} indef={vc[0]} two_impl={two_impl_n} "
      f"dup_groups={len(dup_groups)} key_conflicts={len(key_conflicts)} "
      f"x0_bad={x0_bad} conflicts={ {k: len(v) for k, v in conflicts.items()} }")
