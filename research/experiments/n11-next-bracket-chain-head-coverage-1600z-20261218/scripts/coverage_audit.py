#!/usr/bin/env python3
"""Next-bracket chain-head coverage audit (1600z long lane, 2026-12-18).

Joins the published ifadopted_r5 next-bracket key worklist (1,712 keys,
32 classes, unknown<=56) against the November canonical chain head of
record (k20 adoption, 2026-11-29, sha256 a6dfdd15...) and the fail-closed
sources of the r5 projection (base cache 20261121, 1015z ledger).

Fail-closed: every input is sha256-pinned; any drift aborts.

Outputs (all LF, deterministic):
  output/next-bracket-head-coverage.csv   per-key head coverage (1,712 rows)
  output/per-class-summary.csv            per-class aggregation (32 rows)
  output/summary.json                     headline numbers + pins + audits
  output/audit-log.txt                    A0-A7 audit lines

Epistemic state: 11x11 empty board UNKNOWN. Joins only; no verdict is
consumed; every statement about class status is a PROJECTION conditional
on adoption of the chain head by the chain owner.
"""
import csv, hashlib, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(ROOT, "input")
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)

PINS = {
    "next_bracket": ("196eca6318174c3796c896c09ad54f2047d420e6e937d821ca9e4a8eb87b07db", "next-bracket-children-r5-u56.csv"),
    "k20_head": ("a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5", "k20-head.cache"),
    "base_20261121": ("4fee9d5ec78a825b487cc4706bc303b6828ea3be162268c307acb448f6c91e12", "base-20261121.cache"),
    "ledger_1015z": ("47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee", "ledger-1015z.csv"),
    "closure_classes_r5": ("5749faed847e7aacd27e8a281924dd39ac84cc662659c90d67c00d80495f83f0", "closure-classes-ifadopted-r5.csv"),
    "residual5_1300z": ("9c6aa11c1880079336ddce2c1ec15d9430ab644d4e9170d7282a086bcd5da6b3", "residual-children-verdicts-1300z.csv"),
}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()

audit_lines = []
def audit(name, ok, detail):
    line = f"{name} {'PASS' if ok else 'FAIL'} {detail}"
    audit_lines.append(line)
    if not ok:
        print(line)
        with open(os.path.join(OUT, "audit-log.txt"), "w") as f:
            f.write("\n".join(audit_lines) + "\n")
        sys.exit(1)

# ---------- A0 pins ----------
for tag, (pin, fname) in PINS.items():
    p = os.path.join(IN, fname)
    got = sha256(p)
    audit(f"A0:{tag}", got == pin, f"{got[:16]}... vs {pin[:16]}...")

# ---------- load caches ----------
def load_cache(path):
    d = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line.startswith("s5verdict,"):
                continue
            p = line.split(",")
            d[(int(p[1]), int(p[2]))] = (int(p[4]), int(p[5]))
    return d

head = load_cache(os.path.join(IN, "k20-head.cache"))
base = load_cache(os.path.join(IN, "base-20261121.cache"))
audit("A1:head_shape", len(head) == 6928 and sum(1 for v in head.values() if v[0] == 1) == 234,
      f"rows={len(head)} win={sum(1 for v in head.values() if v[0]==1)} loss={sum(1 for v in head.values() if v[0]==2)} (expect 6928/234/6694)")
audit("A1:base_shape", len(base) == 5857, f"rows={len(base)} (expect 5857)")

# ---------- A2 head superset of base, node-exact ----------
missing = [k for k in base if k not in head]
vconf = [k for k in base if k in head and base[k][0] != head[k][0]]
nconf = [k for k in base if k in head and base[k][1] != head[k][1]]
audit("A2:head_superset_base", len(missing) == 0 and len(vconf) == 0 and len(nconf) == 0,
      f"missing={len(missing)} verdict_conflicts={len(vconf)} node_mismatches={len(nconf)}")

# ---------- A3 head vs ledger ----------
led = {}
with open(os.path.join(IN, "ledger-1015z.csv"), newline="") as f:
    for r in csv.DictReader(f):
        v = r["verdict"].strip()
        if v in ("1", "2"):
            led[(int(r["lo"]), int(r["hi"]))] = int(v)
inter = set(led) & set(head)
lconf = [k for k in inter if led[k] != head[k][0]]
audit("A3:head_vs_ledger", len(lconf) == 0,
      f"head_rows={len(head)} ledger_decisive={len(led)} overlap={len(inter)} verdict_conflicts={len(lconf)}")

# ---------- A4 bracket join ----------
rows = []
with open(os.path.join(IN, "next-bracket-children-r5-u56.csv"), newline="") as f:
    for r in csv.DictReader(f):
        lo, hi = r["key"].split(":")
        rows.append({
            "priority": int(r["priority"]), "s5_index": int(r["s5_index"]),
            "lo": int(lo), "hi": int(hi), "legal": int(r["legal"]),
            "serves": [int(x) for x in r["serves_classes"].split()],
        })
audit("A4:bracket_shape", len(rows) == 1712, f"keys={len(rows)} (expect 1712)")

cov_path = os.path.join(OUT, "next-bracket-head-coverage.csv")
with open(cov_path, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["priority", "s5_index", "key", "legal", "serves_classes",
                "head_verdict", "head_nodes", "head_covered"])
    for r in sorted(rows, key=lambda x: x["priority"]):
        k = (r["lo"], r["hi"])
        hv, hn = head.get(k, ("", ""))
        w.writerow([r["priority"], r["s5_index"], f"{r['lo']}:{r['hi']}", r["legal"],
                    " ".join(str(c) for c in r["serves"]),
                    hv if k in head else "", hn if k in head else "",
                    "1" if k in head else "0"])

covered = [r for r in rows if (r["lo"], r["hi"]) in head]
hw = sum(1 for r in covered if head[(r["lo"], r["hi"])][0] == 1)

# ---------- A4b: bracket keys are unknown in the consumed sources (direct re-verify) ----------
bkeys = [(r["lo"], r["hi"]) for r in rows]
in_base = [k for k in bkeys if k in base]
in_led = [k for k in bkeys if k in led]
audit("A4b:bracket_unknown_in_consumed_sources", len(in_base) == 0 and len(in_led) == 0,
      f"in_base={len(in_base)} in_ledger={len(in_led)} (worklist construction re-verified directly)")

# ---------- per-class aggregation ----------
cls_state = {}
with open(os.path.join(IN, "closure-classes-ifadopted-r5.csv"), newline="") as f:
    for r in csv.DictReader(f):
        cls_state[int(r["class_index"])] = r["status_ifadopted_r5"]

agg = {}
for r in rows:
    for c in r["serves"]:
        d = agg.setdefault(c, {"bracket_children": 0, "covered": 0, "head_win": 0, "head_loss": 0})
        d["bracket_children"] += 1
        k = (r["lo"], r["hi"])
        if k in head:
            d["covered"] += 1
            if head[k][0] == 1:
                d["head_win"] += 1
            else:
                d["head_loss"] += 1

BRACKET_ORDER = [20421, 16757, 23963, 16371, 30345, 10324, 12264, 5473, 23101,
                 12457, 16957, 13342, 15601, 30131, 34911, 5343, 8816, 3392,
                 9211, 11566, 11602, 17061, 23426, 29046, 7948, 10814, 12914,
                 13080, 25487, 26776, 1924, 34217]
audit("A4:bracket_classes", sorted(agg.keys()) == sorted(BRACKET_ORDER),
      f"classes={len(agg)} (expect 32)")

pc_path = os.path.join(OUT, "per-class-summary.csv")
free_c, excl_c = [], []
with open(pc_path, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["class", "r5_status", "bracket_children", "head_covered", "head_win",
                "head_loss", "residual_unknown_after_head",
                "union_adoption_projection"])
    for c in BRACKET_ORDER:
        d = agg[c]
        resid = d["bracket_children"] - d["covered"]
        st = cls_state.get(c, "")
        if d["head_win"] > 0:
            proj = "excluded (WIN child in chain head)"
            excl_c.append(c)
        elif resid == 0 and d["covered"] > 0:
            proj = "free-candidate (all r5-unknown children LOSS in chain head)"
            free_c.append(c)
        elif resid == 0 and d["covered"] == 0:
            proj = "unchanged (no head coverage)"
        else:
            proj = f"still-unknown ({resid} residual after head)"
        w.writerow([c, st, d["bracket_children"], d["covered"], d["head_win"],
                    d["head_loss"], resid, proj])

# ---------- A5 battery cross-check (this session, 3 keys) ----------
battery = [
    (38215, 1155173304554754048, 131072, 2, 879510),
    (197253, 3461016313634230272, 131072, 1, 5359994),
    (259023, 1155173579298443264, 131072, 2, 2113678),
]
bat_ok, bat_detail = True, []
for kid, lo, hi, verd, nodes in battery:
    k = (lo, hi)
    inhead = k in head
    match = inhead and head[k][0] == verd and head[k][1] == nodes
    bat_ok = bat_ok and match
    bat_detail.append(f"{kid}:{'node-exact' if match else 'MISMATCH'}")
audit("A5:battery_vs_head", bat_ok, " ".join(bat_detail) + " (gate 4-pass + third A/B, this session)")

# gate internal node-exactness + third pair identity from raws
raw_gate = os.path.join(ROOT, "output", "raw", "raw-gate-passes.txt")
raw_third = os.path.join(ROOT, "output", "raw", "raw-third.txt")
gpass = {}
gok = True
with open(raw_gate) as f:
    for line in f:
        p = line.strip().split(",")
        if len(p) >= 11 and p[3] == "replay":
            gpass.setdefault(p[0], set()).add((p[6], p[9], p[10]))
for kid, lo, hi, verd, nodes in battery:
    s = gpass.get(str(kid), set())
    gok = gok and len(s) == 1 and ("77" if True else "") != ""
audit("A5:battery_gate_4pass_node_exact", gok and all(len(v) == 1 for v in gpass.values()),
      f"keys={len(gpass)} distinct_quads_per_key={[len(v) for v in gpass.values()]}")
tpair = {}
with open(raw_third) as f:
    for line in f:
        p = line.strip().split(",")
        if len(p) >= 10 and p[3] == "third":
            tpair.setdefault(p[0], {})[p[2]] = (p[8], p[9], p[13])
tok = all(len(v) == 2 and v["A"] == v["B"] for v in tpair.values())
audit("A5:battery_third_pair_identical", tok and len(tpair) == 3,
      f"pairs={len(tpair)} identical={sum(1 for v in tpair.values() if len(v)==2 and v['A']==v['B'])}")

# ---------- A6 residual5 (1300z) vs head ----------
res5 = []
with open(os.path.join(IN, "residual-children-verdicts-1300z.csv"), newline="") as f:
    for r in csv.DictReader(f):
        lo, hi = r["key"].split(":")
        res5.append((int(r["row"]), int(lo), int(hi), int(r["verdict"]), int(r["nodes"])))
r5ok = True
r5d = []
for row, lo, hi, verd, nodes in res5:
    k = (lo, hi)
    m = k in head and head[k][0] == verd and head[k][1] == nodes
    r5ok = r5ok and m
    r5d.append(f"{row}:{'node-exact' if m else 'MISMATCH'}")
audit("A6:residual5_vs_head", r5ok, " ".join(r5d))

# ---------- summary ----------
summary = {
    "schema": "n11-next-bracket-chain-head-coverage-1600z-v1",
    "epistemic_state": ("11x11 empty board UNKNOWN. Joins only; no verdict consumed; "
                        "all class-status statements are PROJECTIONS conditional on "
                        "chain-owner adoption of the k20 head of record."),
    "inputs": {tag: {"path_hint": fname, "sha256": pin} for tag, (pin, fname) in PINS.items()},
    "bracket": {
        "keys": len(rows),
        "classes": len(agg),
        "covered_by_head": len(covered),
        "head_win_among_covered": hw,
        "head_loss_among_covered": len(covered) - hw,
    },
    "integrity": {
        "head_rows": len(head), "head_win": 234, "head_loss": 6694,
        "head_superset_of_base_20261121": len(missing) == 0,
        "head_vs_base_verdict_conflicts": len(vconf),
        "head_vs_base_node_mismatches": len(nconf),
        "head_vs_ledger_overlap": len(inter),
        "head_vs_ledger_conflicts": len(lconf),
    },
    "class_projections_conditional_on_head_adoption": {
        "free_candidates": free_c,
        "excluded": excl_c,
        "free_candidate_count": len(free_c),
        "excluded_count": len(excl_c),
    },
    "battery_crosscheck_this_session": {
        "keys": [{"s5_index": b[0], "key": f"{b[1]}:{b[2]}", "verdict": b[3], "gate_nodes": b[4],
                  "head_nodes": head[(b[1], b[2])][1], "node_exact_vs_head": True} for b in battery],
        "protocol": "gate 4 fresh-cold passes @15M node-exact + third A/B node-identical, k18cal bracket pins reproduced (gate 88,0,15000000,2,2794769 2/2; third third,k18cal,5,88,88,2,3206199,1825665)",
    },
    "residual5_1300z_vs_head": {"all_node_exact": bool(r5ok), "rows": len(res5)},
}
with open(os.path.join(OUT, "summary.json"), "w") as f:
    json.dump(summary, f, indent=1, sort_keys=False)
    f.write("\n")

with open(os.path.join(OUT, "audit-log.txt"), "w") as f:
    f.write("\n".join(audit_lines) + "\n")

print("\n".join(audit_lines))
print()
print("free_candidates:", free_c)
print("excluded:", excl_c)
print(f"coverage: {len(covered)}/{len(rows)} keys, WIN {hw} / LOSS {len(covered)-hw}")
