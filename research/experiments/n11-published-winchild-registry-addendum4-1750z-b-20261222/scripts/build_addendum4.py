#!/usr/bin/env python3
"""build_addendum4.py - canonical merge of the dual-published addendum-3 kits.

Merges the two valid but separately published addendum-3 kits
(1650z: 8 new rows, 1720z: 2 new rows) into the single canonical
addendum-4 delta, per the 1720z reconciliation log
(research/log/2026-12-22-registry-addendum3-dual-publication-reconciliation-1720z.md).

Baseline chain (2,054 pair-unique rows):
  published-verdict-rows.csv (0900z registry, 1,927)
  + new-verdict-rows-addendum-1450z.csv (66)
  + new-verdict-rows-addendum2.csv (57)
  + costchild-verdict-16246.csv closure (4)

Addendum-4 delta (10 rows, 0 overlapping (kid, kit_class) pairs):
  addendum3-1650z rows (8: 14568 closure 2 + 17004 closure 2
                        + 16831 in-flight raws-derived 4)
  + addendum3-1720z rows (2: 17044 closure 2)

Post-state targets (machine-checked by the 1720z reconciliation and
re-derived here from the published files):
  2,064 pair-unique rows / 2,019 unique kids / 94 WIN rows
  / 100 distinct kit names of which 99 have a published verdict CSV
  (16831 is raws-derived only).

All rows are adoption-pending scratch. Verdicts are NOT consumed.
11x11 empty board remains UNKNOWN.
"""

import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
INPUT = os.path.join(KIT, "input")
OUTPUT = os.path.join(KIT, "output")

KIT_16246 = "n11-16246-battery-1550z-20261222"

# In-flight sweep re-verified this session (1750z-b) via GitHub directory
# listings of each kit's output/raw: done-marker counts unchanged vs the
# 1650z addendum-3 sweep; 0 stop-first-win markers anywhere.
# 16831: 4 done keys (rows already incorporated via the 1650z addendum-3).
# 17180 (staked 17:43:26Z) and 23763 (staked 17:47:50Z): 0 measured keys
# (only k18cal raws exist at sweep time).
SWEEP = [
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
    ("n11-17180-battery-1650z-20261222", 0, 0),
    ("n11-23763-battery-1750z-20261222", 0, 0),
]


def read_text(name):
    with open(os.path.join(INPUT, name), "r", newline="") as f:
        return f.read()


def parse_registry_rows(text):
    """Parse kid,kit_class,kit,verdict,"row_raw" rows (CRLF or LF)."""
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("kid,"):
            continue
        m = None
        if line.count('"') == 2:
            head, raw = line.rsplit(',', 1)[0], line  # fallback, unused
        # kid,kit_class,kit,verdict,"row_raw"
        first_quote = line.index('"')
        head = line[:first_quote].rstrip(',')
        raw = line[first_quote + 1:line.rindex('"')]
        parts = head.split(',')
        if len(parts) != 4:
            raise ValueError("bad row head: %r" % line[:80])
        rows.append((parts[0], parts[1], parts[2], parts[3], raw))
    return rows


def parse_closure_rows(text, kit_class, kit):
    """Parse closure CSV (row,key,legal,cap,verdict,...) into registry rows."""
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("row,"):
            continue
        f = line.split(',')
        rows.append((f[0], kit_class, kit, f[4], line))
    return rows


def main():
    pub = parse_registry_rows(read_text("published-verdict-rows.csv"))
    add1450 = parse_registry_rows(read_text("new-verdict-rows-addendum-1450z.csv"))
    add2 = parse_registry_rows(read_text("new-verdict-rows-addendum2.csv"))
    c16246 = parse_closure_rows(read_text("costchild-verdict-16246.csv"), "16246", KIT_16246)
    d1650 = parse_registry_rows(read_text("new-verdict-rows-addendum3-1650z.csv"))
    d1720 = parse_registry_rows(read_text("new-verdict-rows-addendum3-1720z.csv"))

    assert len(pub) == 1927, len(pub)
    assert len(add1450) == 66, len(add1450)
    assert len(add2) == 57, len(add2)
    assert len(c16246) == 4, len(c16246)
    assert len(d1650) == 8, len(d1650)
    assert len(d1720) == 2, len(d1720)

    baseline = pub + add1450 + add2 + c16246
    base_pairs = set((r[0], r[1]) for r in baseline)
    assert len(base_pairs) == 2054, len(base_pairs)

    delta = d1650 + d1720
    delta_pairs = [(r[0], r[1]) for r in delta]
    assert len(set(delta_pairs)) == 10, delta_pairs
    overlap = [p for p in delta_pairs if p in base_pairs]
    assert not overlap, overlap

    union = baseline + delta
    pairs = set((r[0], r[1]) for r in union)
    kids = set(r[0] for r in union)
    kits = set(r[2] for r in union)
    wins = [r for r in union if r[3] == "1"]
    assert len(pairs) == 2064, len(pairs)
    assert len(kids) == 2019, len(kids)
    assert len(wins) == 94, len(wins)
    assert len(kits) == 100, len(kits)
    # 16831 rows are raws-derived (no published closure verdict CSV yet)
    csv_kits = set(k for k in kits if not k.startswith("n11-16831-"))
    assert len(csv_kits) == 99, len(csv_kits)

    os.makedirs(OUTPUT, exist_ok=True)

    # new-verdict-rows-addendum4.csv: 10 rows sorted by kid, CRLF
    delta_sorted = sorted(delta, key=lambda r: int(r[0]))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(["kid", "kit_class", "kit", "verdict", "row_raw"])
    for r in delta_sorted:
        w.writerow([r[0], r[1], r[2], r[3], r[4]])
    with open(os.path.join(OUTPUT, "new-verdict-rows-addendum4.csv"), "wb") as f:
        f.write(buf.getvalue().encode("utf-8"))

    # inflight-kit-sweep-addendum4.csv
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(["kit", "done_markers", "stop_first_win"])
    for kit, done, sfw in SWEEP:
        w.writerow([kit, done, sfw])
    with open(os.path.join(OUTPUT, "inflight-kit-sweep-addendum4.csv"), "wb") as f:
        f.write(buf.getvalue().encode("utf-8"))

    # checks.txt
    checks = []
    checks.append("baseline rows: 2054 (0900z registry 1927 + 1450z addendum 66 + addendum2 57 + 16246 closure 4)")
    checks.append("merged addendum-3 deltas: 10 rows = 1650z addendum-3 8 rows + 1720z addendum-3 2 rows (0 overlapping (kid,kit_class) pairs, machine-checked)")
    checks.append("  14568 closure CSV: 2 rows (WIN 392668; LOSS 474840 @30M escalation)")
    checks.append("  17004 closure CSV: 2 rows (WIN 561903; LOSS 561868 @30M battery)")
    checks.append("  17044 closure CSV: 2 rows (WIN 556350; LOSS 495295)")
    checks.append("  16831 in-flight raws-derived: 4 rows (559751/495097/533570/507216, all LOSS(2) two-impl)")
    checks.append("new verdict rows vs baseline: 10 (0 duplicates vs baseline, machine-checked on kid+kit_class)")
    checks.append("post-state: 2064 pair-unique rows / 2019 unique kids / 94 WIN rows (all adoption-pending, verdicts NOT consumed) / 100 distinct kit names of which 99 with a published verdict CSV (16831 raws-derived only)")
    checks.append("reconciliation cross-check (1720z log 2026-12-22-registry-addendum3-dual-publication-reconciliation-1720z.md): 2064/2019/94/99 all reproduced machine-checked this session from the published files")
    checks.append("in-flight sweep: 14 legacy kits re-verified this session via directory listings (done counts unchanged vs the 1650z addendum-3 sweep; 0 stop-first-win markers) + 16831 (4 done, incorporated) + 17180 (0 measured, staked 17:43:26Z) + 23763 (0 measured, staked 17:47:50Z)")
    checks.append("0 new raws-derived rows beyond the merged addendum-3 deltas (17180/23763 batteries have no measured keys at build time)")
    with open(os.path.join(OUTPUT, "checks.txt"), "wb") as f:
        f.write(("\n".join(checks) + "\n").encode("utf-8"))

    print("BUILD-ADDENDUM4: PASS")
    print("baseline 2054, delta 10, union 2064 pairs / 2019 kids / 94 WIN / 99 CSV kits")


if __name__ == "__main__":
    sys.exit(main())
