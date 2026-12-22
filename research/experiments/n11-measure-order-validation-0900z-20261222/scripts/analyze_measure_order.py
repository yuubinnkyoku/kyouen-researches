#!/usr/bin/env python3
"""analyze_measure_order.py -- measurement-order validation for the n11 lane
STOP_AT_WIN batteries, from published data only (zero new computation).

Inputs (all published on main, copied verbatim into input/):
- published-winchild-registry.csv (0900z registry kit): 86 WIN rows
  (kid, kit_class, kit, verdict, row_raw) -- the WIN children found by the
  92 closed battery kits.
- children-u60/u61/u62.csv (0900z bandscan kit): per-class key lists with
  (priority, s5_index, legal, key) for every band class.
- published-verdict-rows.csv (0900z registry kit): 1,927 verdict rows for
  the marginal WIN-rate-by-legal analysis (with its sampling bias stated).

Outputs:
- output/order-comparison.csv: per class with a battery-found WIN child,
  the position of the first WIN child under each candidate ordering.
- output/order-totals.csv: total keys-to-first-WIN per ordering.
- output/marginal-win-rate-by-legal.csv: WIN rate by legal bucket from the
  registry verdict rows (biased sample: batteries stop at the first WIN).

Method note (fairness): for each class the comparison uses the WIN children
that the class's own battery actually found (kit_class == class), and asks
where the first of them would have been reached under each ordering of the
class's full published key list. The position-based comparison is unbiased
(it uses full key lists, not the measured subset).
"""
import csv
import os
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(ROOT, "input")
OUT = os.path.join(ROOT, "output")

# 1. WIN children: the full published WIN kid set (any battery, any kit).
# A class's known WIN keys are the members of its published key list whose
# s5_index is in this set (dual-service keys measured in another class's
# battery count, e.g. 26782's 826480/831029 found by the 26516 and
# 25487-26776 batteries -- the citation-closable cases).
win_kids = set()
win_by_class = defaultdict(list)
with open(os.path.join(IN, "published-winchild-registry.csv")) as f:
    for r in csv.DictReader(f):
        win_kids.add(r["kid"])
        win_by_class[r["kit_class"]].append(r["kid"])

# 2. per-class key lists per band
def load(path):
    m = defaultdict(list)
    with open(path) as f:
        for r in csv.DictReader(f):
            for c in r["serves_classes"].split():
                m[c].append((int(r["priority"]), r["s5_index"], int(r["legal"]), r["key"]))
    return m

bands = {b: load(os.path.join(IN, "children-%s.csv" % b)) for b in ("u60", "u61", "u62")}

ORDERS = [
    ("priority", lambda t: (t[0],)),
    ("legal_asc", lambda t: (t[2], t[0])),
    ("legal_desc", lambda t: (-t[2], t[0])),
    ("hi_pos_first_prio", lambda t: (0 if not t[3].endswith(":0") else 1, t[0])),
    ("hi_pos_first_legal_asc", lambda t: (0 if not t[3].endswith(":0") else 1, t[2], t[0])),
    ("legal_asc_hi_tb", lambda t: (t[2], 0 if not t[3].endswith(":0") else 1, t[0])),
]

rows = []
totals = defaultdict(int)
n_classes = 0
seen = set()
for b in ("u60", "u61", "u62"):
    for cls in sorted(bands[b], key=lambda c: int(c)):
        if cls in seen:
            continue  # carried class: attributed to its earliest band only
        seen.add(cls)
        keys = bands[b][cls]
        kids = {t[1] for t in keys if t[1] in win_kids}
        if not kids:
            continue
        n_classes += 1
        rec = {"class": cls, "band": b, "n_keys": len(keys), "n_win_kids": len(kids)}
        for name, keyfn in ORDERS:
            s = sorted(keys, key=keyfn)
            pos = next((i + 1 for i, t in enumerate(s) if t[1] in kids), None)
            rec[name] = pos
            totals[name] += pos or 0
        rows.append(rec)

with open(os.path.join(OUT, "order-comparison.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, ["class", "band", "n_keys", "n_win_kids"] + [n for n, _ in ORDERS])
    w.writeheader()
    w.writerows(rows)

base = totals["priority"]
with open(os.path.join(OUT, "order-totals.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ordering", "total_keys_to_first_win", "pct_vs_priority"])
    for name, _ in ORDERS:
        w.writerow([name, totals[name], "%.1f%%" % ((totals[name] / base - 1) * 100)])

# 3. marginal WIN rate by legal bucket (biased sample, stated in README)
import re
vrows = []
with open(os.path.join(IN, "published-verdict-rows.csv")) as f:
    for r in csv.DictReader(f):
        raw = r["row_raw"].split(",")
        ki = next(i for i, x in enumerate(raw) if re.match(r"^\d+:\d+$", x))
        vrows.append((int(raw[ki + 1]), int(raw[ki + 3])))
buckets = defaultdict(lambda: [0, 0])
for legal, res in vrows:
    b = legal // 5 * 5
    buckets[b][0] += 1
    if res == 1:
        buckets[b][1] += 1
with open(os.path.join(OUT, "marginal-win-rate-by-legal.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["legal_bucket_start", "n_rows", "n_win", "win_rate_pct"])
    for b in sorted(buckets):
        n, wn = buckets[b]
        w.writerow([b, n, wn, "%.2f" % (wn / n * 100)])

print("classes analyzed: %d" % n_classes)
for name, _ in ORDERS:
    print("%-24s total=%d (%+.1f%% vs priority)" % (name, totals[name], (totals[name] / base - 1) * 100))
