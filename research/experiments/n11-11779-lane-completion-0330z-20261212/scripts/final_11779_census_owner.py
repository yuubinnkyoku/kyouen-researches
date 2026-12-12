#!/usr/bin/env python3
"""final_11779_census_owner.py -- owner-side final census arithmetic for the
completed class-11779 lane, checked 12/12 against the PRE-REGISTERED stage-4
expectations (1810z pre-registration b1818757 + 2100z erratum b3666a6a,
republished in the prereg kit abe53e12 and the 11426 final-census kit).

Recreated 2026-12-12 after a container reset wiped the original work dir;
source identical to the version whose in-flight partial run (C2 only BAD)
preceded the lane landing."""
import csv
import hashlib
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT = os.path.join(BASE, "input")
LANE = "/home/user/knowledge/kyouen-research/_n11-188th-class11779-lane"
OUT = os.path.join(LANE, "output")
ROWS = list(range(7899, 7958))

OK = 0
BAD = 0
LINES = []


def rec(ok, label, detail=""):
    global OK, BAD
    if ok:
        OK += 1
        LINES.append("OK   %s | %s" % (label, detail))
    else:
        BAD += 1
        LINES.append("BAD  %s | %s" % (label, detail))


def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def sha_pin(rel, pin):
    p = os.path.join(INPUT, rel)
    if not os.path.exists(p):
        rec(False, "C1.pin %s present" % rel)
        return
    h = sha_file(p)
    rec(h == pin, "C1.pin %s" % rel, "MATCH" if h == pin else h)


sha_pin("queue-drain-expectations.corrected.csv",
        "ff447325b7e0f1e7e6e281156b75cbf01fa7f02e5e28f7a348fdd74e138d5628")
sha_pin("stage4-11779-census-expectations.txt",
        "376822970877d94340c932356314ae64960a5b0de5b3c88258ef99314d6ec1a3")
sha_pin("obligations-prereg-11779.csv",
        "9ecbedf6faaa720f0ad4c50a6f6f7fb2d1a659775383cf91bdb2e383ae505626")

gate_done = [r for r in ROWS if os.path.exists(os.path.join(OUT, "r%d.done" % r))]
third_done = [r for r in ROWS if os.path.exists(os.path.join(OUT, "r%d.third.done" % r))]
rec(len(gate_done) == 59, "C2 gate done 59/59", "got %d" % len(gate_done))
rec(len(third_done) == 59, "C2 third done 59/59", "got %d" % len(third_done))
log_term = False
log_path = os.path.join(OUT, "lane11779.log")
if os.path.exists(log_path):
    with open(log_path, errors="replace") as f:
        for ln in f:
            if "LANE11779_DONE" in ln:
                log_term = True
rec(log_term, "C2 LANE11779_DONE terminal line present")

facts = {}
with open(os.path.join(LANE, "input", "rows7899-7957-facts.txt")) as f:
    for ln in f:
        p = ln.strip().split(",")
        if len(p) >= 3:
            facts[int(p[0])] = p[1]
keys = [facts[r] for r in ROWS]
rec(len(set(keys)) == 59, "C3 intra-segment 59 distinct keys",
    "distinct=%d" % len(set(keys)))

oblig_rows, oblig_keys = [], []
with open(os.path.join(INPUT, "obligations-prereg-11779.csv")) as f:
    for ln in f:
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        p = ln.split(",")
        if p[0] == "id":
            continue
        oblig_rows.append(int(p[1]))
        oblig_keys.append(p[3])
rec(sorted(oblig_rows) == [7901, 7903, 7904, 7906, 7911, 7931],
    "C4 obligation rows", str(sorted(oblig_rows)))
rec(all(facts[r] == k for r, k in zip(oblig_rows, oblig_keys)),
    "C4 obligation keys == lane facts keys")
new_keys = 59 - len(oblig_rows)
rec(new_keys == 53, "C4 new keys = 59 rows - 6 dup rows = 53", "got %d" % new_keys)
rec(len(set(oblig_keys)) == 6, "C4 six distinct obligation keys")

stages = {}
with open(os.path.join(INPUT, "queue-drain-expectations.corrected.csv")) as f:
    for row in csv.DictReader(f):
        stages[row["stage"]] = row
s3, s4 = stages["3"], stages["4"]

exp = {}
with open(os.path.join(INPUT, "stage4-11779-census-expectations.txt")) as f:
    for ln in f:
        ln = ln.strip()
        if "=" in ln and not ln.startswith("#"):
            k, v = ln.split("=", 1)
            exp[k] = v


def col(row, name):
    return int(row[name])


checks = [
    ("raw_gate_after", col(s4, "raw_gate_after"), col(s3, "raw_gate_after") + 59),
    ("raw_third_after", col(s4, "raw_third_after"), col(s3, "raw_third_after") + 59),
    ("ledger_only_after", col(s4, "ledger_only_after"), 674),
    ("measured_rows_after", col(s4, "measured_rows_after"),
     col(s3, "measured_rows_after") + 59),
    ("measured_keys_after", col(s4, "measured_keys_after"),
     col(s3, "measured_keys_after") + 53),
    ("row_secured_after", col(s4, "row_secured_after"), col(s3, "row_secured_after") + 1),
    ("key_secured_after", col(s4, "key_secured_after"), col(s3, "key_secured_after") + 1),
    ("closed_groups_after", col(s4, "closed_groups_after"), col(s3, "closed_groups_after") + 6),
]
for name, got, want in checks:
    rec(got == want, "C5 arithmetic %s" % name, "got %d want %d" % (got, want))
rec(col(s4, "measured_rows_after") == col(s4, "raw_gate_after") + col(s4, "ledger_only_after"),
    "C5 census semantics measured_rows == raw_gate + ledger_only")
exp_map = {
    "raw_gate_after": "raw_gate_after", "raw_third_after": "raw_third_after",
    "ledger_only_after": "ledger_only_after",
    "measured_rows_after": "measured_rows_after",
    "measured_keys_after": "measured_keys_after",
    "row_secured_after": "row_secured_after",
    "key_secured_after": "key_secured_after",
    "closed_groups_after": "closed_groups_after",
    "new_raw_rows": "new_raw_rows", "new_measured_keys": "new_measured_keys",
    "rows_total": "rows_total", "rows_measured_before": "rows_measured_before",
}
for ekey, s4col in exp_map.items():
    rec(exp.get(ekey, "?") == str(col(s4, s4col)),
        "C5 prereg expectation %s == corrected-CSV stage-4" % ekey,
        "%s vs %s" % (exp.get(ekey), col(s4, s4col)))
rec(exp.get("rows_total") == "59" and exp.get("rows_measured_before") == "0",
    "C5 prereg rows_total/measured_before", "%s/%s" % (exp.get("rows_total"), exp.get("rows_measured_before")))

print("\n".join(LINES))
print("FINAL11779CENSUS_OK=%d BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
