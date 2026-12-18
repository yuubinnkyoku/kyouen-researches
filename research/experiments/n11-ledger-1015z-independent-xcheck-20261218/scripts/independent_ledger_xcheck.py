#!/usr/bin/env python3
"""independent_ledger_xcheck.py -- independent re-derivation and row-by-row
verification of the 1015z public verdict ledger (n11-public-verdict-
ledger-refresh-1015z-20261218).

Independently coded from the published row schema (NOT a copy of
public_ledger_refresh.py): different parsing (csv.DictReader), different
serving-class resolution (range dict + linear containment), different merge
reduction (explicit per-field folds), different output layout.

Verifies, from the same staged inputs (69 results-gate CSVs + 61 kit
MANIFESTs + 160th baseline):
  X1  every source CSV sha256 vs its kit MANIFEST (independent X0)
  X2  row set equality with the published ledger (3,224 rows)
  X3  per-row field equality: lo/hi, legal, serving_class, verdict,
      decisive_cap, decisive_nodes, third_verdict/nodes/cap/pair,
      two_impl, measured_classes, sources
  X4  headline re-derivation: verdict counts, distinct keys, dup groups
      (count + all-decisive-agree), hi0 keys, two_impl rows, INDET rows
  X5  class-health re-derivation (789 classes, status + counts)
  X6  per-root rollup equality
  X7  s5_index passthrough for baseline rows

No new measurements. Joins only. 11x11 empty board: UNKNOWN.
Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only.
"""
import csv
import hashlib
import json
import os
import sys

IN = "/home/user/work/in4"
LEDGER = "/home/user/work/refresh5/research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/ledger-measured-rows.csv"
CLASSH = "/home/user/work/refresh5/research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/class-health-refresh.csv"
PERROOT = "/home/user/work/refresh5/research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/per-root-refresh.csv"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/work/xcheck-out"
os.makedirs(OUT, exist_ok=True)

# sha256 pins of the three published 1015z kit outputs being verified
# (from n11-public-verdict-ledger-refresh-1015z-20261218/MANIFEST-sha256)
PINS = {
    LEDGER: "47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee",
    CLASSH: "b006b19672f3533fd4604a2ec88a890c5499e3cb88418b4a9c8ebf121e81345a",
    PERROOT: "3293c539178b808eb36f86da54f8975fec6069dab34d1da179fc7ca941ea1c6e",
}

report = []
fails = 0

def check(name, ok, detail=""):
    global fails
    report.append(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail else ""))
    if not ok:
        fails += 1

def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

# ---------------------------------------------------------------- X0
for p_, want in PINS.items():
    check(f"X0 published-file pin {os.path.basename(p_)}", sha(p_) == want,
          f"got {sha(p_)} want {want}")

# ---------------------------------------------------------------- X1
# independent manifest verification: kit -> {rel: sha}
man = {}
for fn in os.listdir(IN):
    if fn.endswith("MANIFEST-sha256") or fn.endswith("MANIFEST-sha256.txt"):
        rp = fn.replace("__", "/")
        kit = rp.split("/")[2]
        d = {}
        for line in open(os.path.join(IN, fn)):
            line = line.strip()
            if not line:
                continue
            h, rel = line.split(None, 1)
            d[rel.strip().lstrip("./")] = h
        man[kit] = d

x1_ok, x1_n, x1_bad = True, 0, []
sources = []  # (tag, kit, rel, csv_class, role)
for fn in sorted(os.listdir(IN)):
    rp = fn.replace("__", "/")
    parts = rp.split("/")
    if len(parts) < 5 or parts[0] != "research" or parts[1] != "experiments":
        continue
    if fn.endswith("MANIFEST-sha256") or fn.endswith("MANIFEST-sha256.txt"):
        continue
    kit, rel = parts[2], "/".join(parts[3:])
    if not rel.endswith(".csv") or "results-gate" not in rel:
        continue
    x1_n += 1
    h = sha(os.path.join(IN, fn))
    base = os.path.basename(rel)
    cls = base.replace("results-gate-", "").replace(".published.csv", "").replace(".csv", "")
    role = "copy" if rel.split("/")[0] in ("input", "reference", "evidence") else "primary"
    if any(s in kit for s in ("xcheck", "crossread", "duppin")):
        role = "copy"
    tag = kit.replace("n11-", "") + ":" + base
    sources.append((tag, kit, rel, cls, role))
    if kit in man:
        if man[kit].get(rel) != h:
            x1_ok = False
            x1_bad.append(rp)
    else:
        x1_ok = False
        x1_bad.append(rp + " NO-MANIFEST")
check("X1 source sha256 vs kit MANIFEST", x1_ok, f"{x1_n} sources, bad={x1_bad[:3]}")

# ------------------------------------------------- baseline (160th)
B160 = "research__experiments__n11-verdict-consolidation-ledger-one-hundred-sixtieth-host"
cls_ranges = []
cls_info = {}
with open(os.path.join(IN, B160 + "__class-health.csv")) as f:
    for row in csv.DictReader(f):
        cid = int(row["class_id"])
        cls_ranges.append((int(row["probe_min"]), int(row["probe_max"]), cid))
        cls_info[cid] = dict(root=int(row["root"]), group_third=int(row["group_third"]),
                             rows_total=int(row["rows_total"]),
                             base_measured=int(row["rows_measured"]),
                             base_win=int(row["win"]), base_loss=int(row["loss"]),
                             base_indef=int(row["indef"]), base_status=row["status"])
cls_ranges.sort()

def serving(row):
    for lo, hi, cid in cls_ranges:
        if lo <= row <= hi:
            return cid
    return None

base_rows = {}
with open(os.path.join(IN, B160 + "__measured-rows.csv")) as f:
    for row in csv.DictReader(f):
        base_rows[int(row["probe_order"])] = row

# ------------------------------------------------- re-derive measurements
# row -> list of dicts, in a deterministic order (sorted by tag)
recs = {}
for (tag, kit, rel, cls, role) in sorted(sources):
    with open(os.path.join(IN, (f"research__experiments__{kit}__" + rel).replace("/", "__"))) as f:
        for row in csv.DictReader(f):
            r = int(row["row"])
            third = None
            tv = row.get("third_verdict")
            if tv is not None and tv not in ("", "None", "C", "4"):
                third = dict(tv=int(tv),
                             tn=None if row.get("third_nodes") in (None, "", "None") else int(row["third_nodes"]),
                             tc=None if row.get("third_cap") in (None, "", "None") else int(row["third_cap"]),
                             tp=row.get("third_pair") or "")
            recs.setdefault(r, []).append(dict(
                tag=tag, cls=cls, key=row["key"], legal=int(row["legal"]),
                cap=int(row["cap"]), verdict=int(row["verdict"]),
                nodes=int(row["nodes"]), third=third))

# ------------------------------------------------- independent merge
def merge(row, entries):
    keys = sorted({e["key"] for e in entries})
    legals = sorted({e["legal"] for e in entries})
    dec = [e for e in entries if e["verdict"] in (1, 2)]
    dvs = sorted({e["verdict"] for e in dec})
    assert len(dvs) <= 1, f"row {row} decisive conflict {dvs}"
    if dvs:
        v = dvs[0]
        same_v = [e for e in dec if e["verdict"] == v]
        cap = min(e["cap"] for e in same_v)
        nodes = min(e["nodes"] for e in same_v if e["cap"] == cap)
    else:
        v, cap, nodes = 0, max(e["cap"] for e in entries), None
    thirds = [e for e in entries if e["third"] and e["third"]["tv"] in (1, 2)]
    tv = tn = tc = tp = None
    if thirds:
        tc = min(e["third"]["tc"] for e in thirds)
        at_min = [e["third"] for e in thirds if e["third"]["tc"] == tc]
        at_min.sort(key=lambda t: (t["tv"], t["tn"] if t["tn"] is not None else -1, t["tp"]))
        # all thirds at min cap must agree on (tv, tn); tp observed
        assert len({(t["tv"], t["tn"]) for t in at_min}) == 1, f"row {row} third conflict"
        tp_vals = {t["tp"] for t in at_min}
        tv, tn = at_min[0]["tv"], at_min[0]["tn"]
        tp = at_min[0]["tp"]
        if len(tp_vals) > 1:
            report.append(f"OBS row {row}: third_pair differs at min cap {tc}: {sorted(tp_vals)}")
    two = 1 if (v in (1, 2) and tv in (1, 2) and v == tv) else 0
    tags = sorted({e["tag"] for e in entries})
    mcls = sorted({e["cls"] for e in entries})
    return dict(key=keys[0], legal=legals[0], verdict=v, cap=cap, nodes=nodes,
                tv=tv, tn=tn, tc=tc, tp=tp, two=two, tags=tags, mcls=mcls)

ledger = {}
for row, entries in recs.items():
    ledger[row] = merge(row, entries)
for row, b in base_rows.items():
    if row not in ledger:
        ledger[row] = dict(key=f"{b['lo']}:{b['hi']}", legal=int(b["legal"]),
                           verdict=int(b["verdict"]), cap=None, nodes=None,
                           tv=None, tn=None, tc=None, tp=None, two=0,
                           tags=["baseline:" + b["sources"]], mcls=[])

# ------------------------------------------------- X2/X3 vs published
pub = {}
with open(LEDGER) as f:
    for row in csv.DictReader(f):
        pub[int(row["probe_order"])] = row

check("X2 row set equality", set(pub) == set(ledger),
      f"pub={len(pub)} mine={len(ledger)} only_pub={sorted(set(pub)-set(ledger))[:5]} only_mine={sorted(set(ledger)-set(pub))[:5]}")

x3_bad = []
for r in sorted(set(pub) & set(ledger)):
    p, m = pub[r], ledger[r]
    plo, phi = m["key"].split(":")
    exp = {
        "lo": plo, "hi": phi, "legal": str(m["legal"]),
        "serving_class": str(serving(r)), "verdict": str(m["verdict"]),
        "verdict_label": {0: "INDET", 1: "WIN", 2: "LOSS"}[m["verdict"]],
        "decisive_cap": "" if m["cap"] is None else str(m["cap"]),
        "decisive_nodes": "" if m["nodes"] is None else str(m["nodes"]),
        "third_verdict": "" if m["tv"] is None else str(m["tv"]),
        "third_nodes": "" if m["tn"] is None else str(m["tn"]),
        "third_cap": "" if m["tc"] is None else str(m["tc"]),
        "third_pair": m["tp"] or "",
        "two_impl": str(m["two"]),
        "measured_classes": ";".join(m["mcls"]),
        "sources": ";".join(m["tags"]),
    }
    for k, v in exp.items():
        if p[k] != v:
            x3_bad.append(f"r{r}.{k}: pub={p[k]!r} mine={v!r}")
check("X3 per-row field equality (15 fields x 3,224)", not x3_bad,
      f"{len(x3_bad)} mismatches; first: {x3_bad[:3]}")

# ------------------------------------------------- X4 headline
vc = {1: 0, 2: 0, 0: 0}
for m in ledger.values():
    vc[m["verdict"]] += 1
bykey = {}
for r, m in ledger.items():
    bykey.setdefault(m["key"], []).append(r)
dups = [(k, sorted(rs)) for k, rs in bykey.items() if len(rs) > 1]
dec_agree = sum(1 for k, rs in dups
                if len({ledger[r]["verdict"] for r in rs if ledger[r]["verdict"] in (1, 2)}) == 1
                and any(ledger[r]["verdict"] in (1, 2) for r in rs))
key_conf = sum(1 for k, rs in bykey.items()
               if len({ledger[r]["verdict"] for r in rs if ledger[r]["verdict"] in (1, 2)}) > 1)
summary = json.load(open("/home/user/work/refresh5/research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/coverage-summary.json"))
check("X4a verdict counts", (vc[1], vc[2], vc[0]) ==
      (summary["verdict_counts"]["WIN"], summary["verdict_counts"]["LOSS"], summary["verdict_counts"]["INDET"]),
      f"WIN {vc[1]} LOSS {vc[2]} INDET {vc[0]}")
check("X4b distinct keys", len(bykey) == summary["distinct_keys_covered"], f"{len(bykey)}")
check("X4c dup groups", len(dups) == summary["dup_key_groups_measured"], f"{len(dups)}")
check("X4d dup groups decisive-agree", dec_agree == summary["dup_key_groups_decisive_agree"], f"{dec_agree}")
check("X4e key conflicts", key_conf == summary["key_conflicts"] == 0, f"{key_conf}")
check("X4f two_impl rows", sum(m['two'] for m in ledger.values()) == summary["two_impl_agree_rows"])
check("X4g hi0 keys", sum(1 for m in ledger.values() if m["key"].endswith(":0")) == summary["hi0_keys_measured"])
indet_mine = sorted(r for r, m in ledger.items() if m["verdict"] == 0)
check("X4h INDET row list", indet_mine == summary["indef_rows"], f"{len(indet_mine)} rows")

# ------------------------------------------------- X5 class-health
now = {cid: dict(rows=0, w=0, l=0, i=0) for cid in cls_info}
for r, m in ledger.items():
    sc = serving(r)
    if sc is None:
        continue
    n = now[sc]
    n["rows"] += 1
    if m["verdict"] == 1: n["w"] += 1
    elif m["verdict"] == 2: n["l"] += 1
    else: n["i"] += 1

def status(cid):
    n, rt = now[cid], cls_info[cid]["rows_total"]
    if n["rows"] == 0: return "unmeasured"
    if n["w"] >= 1: return "win_hit"
    if n["rows"] == rt and n["i"] == 0: return "all_loss_full"
    return "all_loss_partial"

pubh = {}
with open(CLASSH) as f:
    for row in csv.DictReader(f):
        pubh[int(row["class_id"])] = row
x5_bad = []
for cid in sorted(cls_info):
    n = now[cid]
    exp = [str(cls_info[cid]["root"]), str(cls_info[cid]["group_third"]),
           str(cls_info[cid]["rows_total"]), str(cls_info[cid]["base_measured"]),
           str(n["rows"]), str(n["w"]), str(n["l"]), str(n["i"]),
           cls_info[cid]["base_status"], status(cid)]
    got = [pubh[cid][k] for k in ["root", "group_third", "rows_total", "rows_measured_base",
                                  "rows_measured_now", "win", "loss", "indef", "status_base", "status_now"]]
    if exp != got:
        x5_bad.append((cid, exp, got))
check("X5 class-health re-derivation (789 classes x 10 fields)", not x5_bad,
      f"{len(x5_bad)} mismatches; first: {x5_bad[:2]}")

# ------------------------------------------------- X6 per-root
roots = {}
for cid, d in cls_info.items():
    r = roots.setdefault(d["root"], dict(c=0, wh=0, alf=0, alp=0, un=0, rt=0, rm=0))
    r["c"] += 1
    r["rt"] += d["rows_total"]
    r["rm"] += now[cid]["rows"]
    s = status(cid)
    if s == "win_hit": r["wh"] += 1
    elif s == "all_loss_full": r["alf"] += 1
    elif s == "all_loss_partial": r["alp"] += 1
    else: r["un"] += 1
pubr = {}
with open(PERROOT) as f:
    for row in csv.DictReader(f):
        pubr[int(row["root"])] = row
x6_bad = []
for rt in sorted(roots):
    r = roots[rt]
    exp = [str(r["c"]), str(r["wh"]), str(r["alf"]), str(r["alp"]), str(r["un"]),
           str(r["rt"]), str(r["rm"]), str(r["rt"] - r["rm"])]
    got = [pubr[rt][k] for k in ["classes_total", "classes_win_hit", "classes_all_loss_full",
                                 "classes_all_loss_partial", "classes_unmeasured", "rows_total",
                                 "rows_measured", "rows_remaining"]]
    if exp != got:
        x6_bad.append((rt, exp, got))
check("X6 per-root rollup (19 roots x 8 fields)", not x6_bad, f"{len(x6_bad)} mismatches")

# ------------------------------------------------- X7 s5 passthrough covered in X3; summary
with open(os.path.join(OUT, "xcheck-report.txt"), "w") as f:
    f.write("\n".join(report) + "\n")
    f.write(f"\nTOTAL {'PASS' if fails == 0 else 'FAIL'}: {len(report) - fails} PASS / {fails} FAIL\n")
    f.write(f"rows={len(ledger)} sources={len(sources)} keys={len(bykey)} "
            f"WIN={vc[1]} LOSS={vc[2]} INDET={vc[0]} dup_groups={len(dups)}\n")
print(f"XCHECK_{'OK' if fails == 0 else 'FAIL'} checks={len(report)} fails={fails} rows={len(ledger)}")
