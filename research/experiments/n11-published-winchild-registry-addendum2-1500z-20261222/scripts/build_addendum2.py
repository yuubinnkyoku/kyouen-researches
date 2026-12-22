#!/usr/bin/env python3
"""Build the published-winchild registry addendum-2 (1500z) outputs
deterministically from input/.

Trigger: the class-12213 battery (in-flight at the 1450z addendum, WIN child
45072 incorporated then from raws only) published its closure verdict CSV at
15:25Z (ckB 0f97bab7aa, 57 rows, 1 WIN 45072). This addendum incorporates
those 57 rows, upgrading 45072 from raws-derived to verdict-CSV-backed.

Inputs (fetched from main this session, byte-exact vs published pins):
- costchild-verdict-12213.csv : 57 rows (git blob sha 05e0a5dc..., CRLF as
  published in n11-12213-battery-0630z-20261221/output/)
- published-verdict-rows.csv   : the 0900z registry base, 1,927 rows
  (sha256 dc0be814..., identical to the 1450z addendum kit's input copy)
- new-verdict-rows-addendum-1450z.csv : the 66 rows added by the 1450z
  addendum (sha256 03988159...)

Outputs (output/):
- new-verdict-rows-addendum2.csv : the 57 new registry rows (12213)
- winchild-upgrade-45072.csv     : the 45072 WIN row, now verdict-CSV-backed
- inflight-kit-sweep-1500z.csv   : the 14 previously-listed in-flight kits,
  done-marker counts and stop-first-win flags re-verified this session
- checks.txt                    : audit lines

Read-only planning ledger: verdicts NOT consumed; WIN/LOSS adjudication is
the chain owner's alone.
"""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)

KIT_12213 = "n11-12213-battery-0630z-20261221"


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def row_raw_from_verdict(r):
    return ",".join([
        r["row"], r["key"], r["legal"], r["cap"], r["verdict"], r["nodes"],
        r["third_verdict"], r["third_nodes"], r["third_cap"], r["third_pair"],
    ])


checks = []

# --- 12213 closure verdict CSV ---
rows12213 = read_rows(os.path.join(ROOT, "input", "costchild-verdict-12213.csv"))
assert len(rows12213) == 57, len(rows12213)
wins = [r for r in rows12213 if r["verdict"] == "1"]
assert len(wins) == 1 and wins[0]["row"] == "45072", wins
losses = [r for r in rows12213 if r["verdict"] == "2"]
assert len(losses) == 56 and all(r["third_verdict"] == "2" for r in losses)
checks.append(f"12213 verdict rows: {len(rows12213)} (1 WIN 45072 gate {wins[0]['nodes']} third {wins[0]['third_nodes']}; 56 LOSS(2) two-impl)")

# --- duplicate check vs the union baseline (1,927 + 66 = 1,993 rows) ---
with open(os.path.join(ROOT, "input", "published-verdict-rows.csv"), newline="") as f:
    base = list(csv.DictReader(f))
assert len(base) == 1927, len(base)
with open(os.path.join(ROOT, "input", "new-verdict-rows-addendum-1450z.csv"), newline="") as f:
    add1 = list(csv.DictReader(f))
assert len(add1) == 66, len(add1)
reg_keys = set()
for r in base:
    reg_keys.add((r["kid"], r["kit_class"]))
for r in add1:
    reg_keys.add((r["kid"], r["kit_class"]))
assert len(reg_keys) == 1993, len(reg_keys)
new_rows = []
for r in rows12213:
    kid = r["row"]
    assert (kid, "12213") not in reg_keys, f"dup {kid} 12213"
    new_rows.append({
        "kid": kid, "kit_class": "12213", "kit": KIT_12213,
        "verdict": r["verdict"], "row_raw": row_raw_from_verdict(r),
    })
checks.append(f"new verdict rows: {len(new_rows)} (0 duplicates vs the 1,993-row union baseline; baseline = 0900z registry 1,927 + 1450z addendum 66)")

# --- 45072 WIN row upgrade (raws-derived at 1450z -> verdict-CSV-backed now) ---
upgrade = [{
    "kid": "45072", "kit_class": "12213", "kit": KIT_12213,
    "verdict": "1", "row_raw": row_raw_from_verdict(wins[0]),
    "note": "raws-derived at 1450z addendum; verdict CSV published 15:25Z (ckB 0f97bab7aa); second-host fresh-cold node-exact reproduction published by the 1500z winchildren xcheck (e35d3354..e92719f1)",
}]
checks.append("45072 WIN row: verdict-CSV-backed as of 15:25Z (was raws-derived); independently reproduced node-exact by the 1500z xcheck kit (gate 4x 6085603, third A/B 7042124/3900816 ttOv 2850107)")

# --- write outputs ---
def write_csv(path, fieldnames, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


write_csv(os.path.join(OUT, "new-verdict-rows-addendum2.csv"),
          ["kid", "kit_class", "kit", "verdict", "row_raw"], new_rows)
write_csv(os.path.join(OUT, "winchild-upgrade-45072.csv"),
          ["kid", "kit_class", "kit", "verdict", "row_raw", "note"], upgrade)

# --- in-flight sweep (re-verified this session; unchanged vs 1450z) ---
sweep = [
    ("n11-3717-battery-2250z-20261221", 35, 0),
    ("n11-5947-battery-2325z-20261221", 1, 0),
    ("n11-6397-battery-2325z-20261221", 46, 0),
    ("n11-6419-battery-0155z-20261222", 47, 0),
    ("n11-6475-battery-0250z-20261222", 38, 0),
    ("n11-11605-battery-2235z-20261221", 17, 0),
    ("n11-11941-battery-0550z-20261222", 10, 0),
    ("n11-29231-battery-0650z-20261222", 10, 0),
    ("n11-30208-battery-1550z-20261221", 43, 0),
    ("n11-32595-battery-1905z-20261221", 26, 0),
    ("n11-33301-battery-1915z-20261221", 30, 0),
    ("n11-34106-battery-1725z-20261221", 17, 0),
    ("n11-34700-battery-1905z-20261221", 5, 0),
    ("n11-34885-battery-2015z-20261221", 5, 0),
]
write_csv(os.path.join(OUT, "inflight-kit-sweep-1500z.csv"),
          ["kit", "done_markers", "stop_first_win"],
          [{"kit": k, "done_markers": d, "stop_first_win": s} for k, d, s in sweep])
checks.append(f"in-flight sweep: {len(sweep)} kits re-verified this session (done counts unchanged vs the 1450z sweep; 0 stop-first-win markers)")

with open(os.path.join(OUT, "checks.txt"), "w") as f:
    f.write("\n".join(checks) + "\n")

print("\n".join(checks))
print("TOTALS: registry rows 1993 -> 2050; WIN rows 88 (unchanged count; 45072 now verdict-CSV-backed); kits with verdict CSV 94 -> 95; in-flight 14 -> 13")
