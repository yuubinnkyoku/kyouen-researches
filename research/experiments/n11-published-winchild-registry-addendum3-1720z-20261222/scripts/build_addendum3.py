#!/usr/bin/env python3
"""Build the published-winchild registry addendum-3 (1720z) outputs
deterministically from input/.

Trigger: the class-17044 battery (1720z session) closed at 17:38Z and
published its closure verdict CSV (2 rows, 1 WIN 556350, 1 LOSS(2) 495295;
closure audit 34/34 PASS). This addendum incorporates those 2 rows.

Inputs (fetched from main this session, byte-exact vs published pins, or
produced by this session's 17044 battery):
- costchild-verdict-17044.csv : the 2 closure rows (this session's kit)
- published-verdict-rows.csv  : the 0900z registry base, 1,927 rows
- new-verdict-rows-addendum-1450z.csv : the 66 rows added by the 1450z addendum
- new-verdict-rows-addendum2-1500z.csv : the 57 rows added by the 1500z addendum2
- costchild-verdict-12213.csv : the 57 closure rows (12213, 1450z takeover)
- costchild-verdict-16246.csv : the 4 closure rows (16246, 1550z)
- costchild-verdict-14568.csv : the 2 closure rows (14568, 1550z)

Outputs (output/):
- new-verdict-rows-addendum3.csv : the 2 new registry rows (17044)
- inflight-kit-sweep-1720z.csv   : the 14 previously-listed in-flight kits
  (done-marker counts and stop-first-win flags re-verified this session,
  all unchanged vs the 1500z sweep) plus 16831 (1550z) and 17004 (1650z)
- checks.txt                    : audit lines

Read-only planning ledger: verdicts NOT consumed; WIN/LOSS adjudication is
the chain owner's alone.
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)

KIT_17044 = "n11-17044-battery-1720z-20261222"


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def row_raw_from_verdict(r):
    return ",".join([
        r["row"], r["key"], r["legal"], r["cap"], r["verdict"], r["nodes"],
        r["third_verdict"], r["third_nodes"], r["third_cap"], r["third_pair"],
    ])


checks = []

# --- 17044 closure verdict CSV ---
rows17044 = read_rows(os.path.join(ROOT, "input", "costchild-verdict-17044.csv"))
assert len(rows17044) == 2, len(rows17044)
wins = [r for r in rows17044 if r["verdict"] == "1"]
assert len(wins) == 1 and wins[0]["row"] == "556350", wins
losses = [r for r in rows17044 if r["verdict"] == "2"]
assert len(losses) == 1 and losses[0]["row"] == "495295" and losses[0]["third_verdict"] == "2"
checks.append(f"17044 verdict rows: {len(rows17044)} (1 WIN 556350 gate {wins[0]['nodes']} third {wins[0]['third_nodes']}; 1 LOSS(2) 495295 two-impl)")

# --- duplicate check vs the union baseline. The 2,113-row combined registry
# (1,927 + 66 + 57 + 57 + 4 + 2) double-counts the 57 12213 closure rows
# (once as the 1500z addendum2, once as the closure verdict CSV); the union
# of unique (kid, kit_class) pairs is 2,056. ---
with open(os.path.join(ROOT, "input", "published-verdict-rows.csv"), newline="") as f:
    base = list(csv.DictReader(f))
assert len(base) == 1927, len(base)
with open(os.path.join(ROOT, "input", "new-verdict-rows-addendum-1450z.csv"), newline="") as f:
    add1 = list(csv.DictReader(f))
assert len(add1) == 66, len(add1)
with open(os.path.join(ROOT, "input", "new-verdict-rows-addendum2.csv"), newline="") as f:
    add2 = list(csv.DictReader(f))
assert len(add2) == 57, len(add2)
with open(os.path.join(ROOT, "input", "costchild-verdict-12213.csv"), newline="") as f:
    v12213 = list(csv.DictReader(f))
assert len(v12213) == 57, len(v12213)
with open(os.path.join(ROOT, "input", "costchild-verdict-16246.csv"), newline="") as f:
    v16246 = list(csv.DictReader(f))
assert len(v16246) == 4, len(v16246)
with open(os.path.join(ROOT, "input", "costchild-verdict-14568.csv"), newline="") as f:
    v14568 = list(csv.DictReader(f))
assert len(v14568) == 2, len(v14568)

reg_keys = set()
for r in base:
    reg_keys.add((r["kid"], r["kit_class"]))
for r in add1:
    reg_keys.add((r["kid"], r["kit_class"]))
for r in add2:
    reg_keys.add((r["kid"], r["kit_class"]))
for r in v12213:
    reg_keys.add((r["row"], "12213"))
for r in v16246:
    reg_keys.add((r["row"], "16246"))
for r in v14568:
    reg_keys.add((r["row"], "14568"))
assert len(reg_keys) == 2056, len(reg_keys)
new_rows = []
for r in rows17044:
    kid = r["row"]
    assert (kid, "17044") not in reg_keys, f"dup {kid} 17044"
    new_rows.append({
        "kid": kid, "kit_class": "17044", "kit": KIT_17044,
        "verdict": r["verdict"], "row_raw": row_raw_from_verdict(r),
    })
checks.append(f"new verdict rows: {len(new_rows)} (0 duplicates vs the union baseline of {len(reg_keys)} unique (kid, kit_class) pairs = 0900z registry 1,927 + 1450z addendum 66 + 1500z addendum2 57 (= the 12213 closure rows) + 16246 closure 4 + 14568 closure 2; the 2,113-row combined-registry count double-counts the 12213 rows)")

# --- dual-service disclosure for the 2 new rows ---
checks.append("dual-service: 556350 (WIN) serves 17044 + 26776 (u56 band, viable_rank 20); 495295 (LOSS(2)) serves 17044 + 26782 (u61 band citation-closable, viable_rank 132, adjudication pending)")

# --- write outputs ---
def write_csv(path, fieldnames, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


write_csv(os.path.join(OUT, "new-verdict-rows-addendum3.csv"),
          ["kid", "kit_class", "kit", "verdict", "row_raw"], new_rows)

# --- in-flight sweep (re-verified this session 17:41-17:42Z) ---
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
    ("n11-16831-battery-1550z-20261222", 4, 0),
    ("n11-17004-battery-1650z-20261222", 2, 1),
]
write_csv(os.path.join(OUT, "inflight-kit-sweep-1720z.csv"),
          ["kit", "done_markers", "stop_first_win"],
          [{"kit": k, "done_markers": d, "stop_first_win": s} for k, d, s in sweep])
checks.append(f"in-flight sweep: {len(sweep)} kits re-verified this session 17:41-17:42Z (the 14 previously-listed kits' done counts unchanged vs the 1500z sweep, 0 stop-first-win markers; 16831 re-measurement at 4 done after env reset #9; 17004 at 2 done with a stop-first-win marker present, closure pending with its managing session)")

with open(os.path.join(OUT, "checks.txt"), "w") as f:
    f.write("\n".join(checks) + "\n")

print("\n".join(checks))
print("TOTALS: registry rows 2113 -> 2115; WIN rows 88 -> 89 (556350 verdict-CSV-backed, adoption-pending); kits with verdict CSV 95 -> 96; in-flight 14 -> 16 (16831 + 17004 staked after the 1500z sweep; 17044 closed this session)")
