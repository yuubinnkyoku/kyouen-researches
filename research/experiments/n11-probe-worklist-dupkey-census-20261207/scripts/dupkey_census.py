#!/usr/bin/env python3
"""dupkey_census.py -- worklist-wide duplicate-key census + measured-rows
cross-check ledger for the n11 probe worklist (sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa).

Reads ONLY the locally gathered snapshot files in this directory
(csv-*.txt = lane assemblers' results-gate CSVs; done-*.txt = per-row
.done / .third.done markers gathered with grep -H), plus the pinned
worklist copy. No network-mount random access (the first version of
this script timed out opening ~9,000 raw transcript files over the
mount; the snapshot gather is sequential and fast).

Part 1 (census, pure worklist structure): all duplicate keys across the
full 63,758-row worklist, string-compared (never compare lo numerically:
keys beyond 2^53 collide -- 154th session pitfall).

Part 2 (ledger): for every duplicate group with >=2 locally measured
members, check gate verdict agreement, gate node-count equality
(node-exact cross-check), third verdict + third node agreement.
Rows measured only by older repo kits outside the local lane snapshot
(rows 1..703 region and others) are coverage gaps, not disagreements.

Verdicts are NOT consumed; all rows are adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner. Standard 11x11
empty board: UNKNOWN at all times; nodes are df-pn bookkeeping.
"""
import csv
import os
import sys
from collections import defaultdict, Counter

HERE = os.path.abspath(os.curdir)
WL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "worklist.csv")



def load_worklist():
    wl = {}
    with open(WL) as f:
        r = csv.reader(f)
        next(r)
        for line in r:
            wl[int(line[0])] = dict(key=line[2] + ":" + line[3],
                                    legal=int(line[4]),
                                    serving_class=int(line[5]))
    return wl


def load_csvs():
    """results-gate CSVs -> {row: (gres, gnodes, tres, tnodes)}"""
    measured = {}
    for fn in sorted(os.listdir(os.path.join(HERE, "input"))):
        if not fn.startswith("csv-") or not fn.endswith(".txt"):
            continue
        with open(os.path.join(HERE, "input", fn)) as f:
            r = csv.reader(f)
            next(r)
            for line in r:
                row = int(line[0])
                gres = int(line[4]) if line[4] not in ("", "None") else None
                gnodes = int(line[5]) if line[5] not in ("", "None") else None
                tres = int(line[6]) if line[6] not in ("", "None") else None
                tnodes = int(line[7]) if line[7] not in ("", "None") else None
                measured[row] = (gres, gnodes, tres, tnodes)
    return measured


def load_dones():
    """grep -H snapshots of .done / .third.done -> {row: (gres, gnodes, tres, tnodes)}"""
    measured = {}
    for fn in sorted(os.listdir(os.path.join(HERE, "input"))):
        if not fn.startswith("done-") or not fn.endswith(".txt"):
            continue
        gate = {}
        third = {}
        with open(os.path.join(HERE, "input", fn)) as f:
            for line in f:
                line = line.strip()
                if not line or ":" not in line:
                    continue
                fname, content = line.split(":", 1)
                if fname.endswith(".third.done"):
                    p = content.split()
                    row = int(fname[1:].split(".")[0])
                    third[row] = (int(p[0]), int(p[1]), int(p[2]))
                elif fname.endswith(".done"):
                    p = content.split()
                    row = int(fname[1:].split(".")[0])
                    gate[row] = (int(p[0]), int(p[1]), int(p[2]))
        for row, (gres, gnodes, gcap) in gate.items():
            t = third.get(row)
            measured[row] = (gres, gnodes, t[0] if t else None,
                             t[1] if t else None)
    return measured


def main():
    wl = load_worklist()
    groups = defaultdict(list)
    for row, info in wl.items():
        groups[info["key"]].append(row)
    dup_groups = {k: sorted(v) for k, v in groups.items() if len(v) > 1}

    measured = load_csvs()
    dones = load_dones()
    # done markers take precedence for rows both sources cover (fresher)
    for row, m in dones.items():
        measured[row] = m

    # ---- coverage summary ----
    cov = Counter()
    for row in measured:
        if row <= 703:
            cov["1-703"] += 1
        elif row <= 1341:
            cov["704-1341"] += 1
        elif row <= 2000:
            cov["1342-2000"] += 1
        else:
            cov["2001+"] += 1

    # ---- ledger ----
    ledger = []
    for key, rows in sorted(dup_groups.items(), key=lambda kv: kv[1][0]):
        have = [r for r in rows if r in measured]
        if len(have) < 2:
            continue
        verdicts = set(measured[r][0] for r in have)
        nodes = set(measured[r][1] for r in have)
        tverdicts = set(measured[r][2] for r in have)
        tnodes = set(measured[r][3] for r in have)
        ok = (None not in verdicts and len(verdicts) == 1 and
              len(nodes) == 1 and
              None not in tverdicts and len(tverdicts) == 1 and
              len(tnodes) == 1)
        ledger.append((key, rows, have, ok,
                       [(r, measured[r]) for r in have]))

    n_pass = sum(1 for e in ledger if e[3])
    n_fail = sum(1 for e in ledger if not e[3])

    pending = []
    for key, rows in sorted(dup_groups.items(), key=lambda kv: kv[1][0]):
        have = [r for r in rows if r in measured]
        if len(have) == 1:
            pending.append((key, rows, have[0]))

    # escalation stats over locally measured rows
    n_meas = len(measured)
    n_win = sum(1 for m in measured.values() if m[0] == 1)
    n_loss = sum(1 for m in measured.values() if m[0] == 2)
    n_indef = sum(1 for m in measured.values() if m[0] == 0)
    n_undone = sum(1 for m in measured.values() if m[0] is None)
    indef_rows = sorted(r for r, m in measured.items() if m[0] == 0)

    # ---- upcoming-lane cross-check density ----
    # For the frontier lanes still in progress, split their queue rows into
    # (a) already measured, (b) unmeasured but dup key with a measured
    # member (expected node-exact fresh-run reproduction = free cross-check),
    # (c) unmeasured novel keys.
    lane_queues = {
        "5535 (rows 1671-1725)": range(1671, 1726),
        "6040 (rows 1726-1780)": range(1726, 1781),
        "11641 (rows 1781-1835)": range(1781, 1836),
        "14295 (rows 1836-1890)": range(1836, 1891),
        "14338 (rows 1891-1945)": range(1891, 1946),
        "16686 (rows 1946-2000)": range(1946, 2001),
        "16513 (rows 651-703, staged)": range(651, 704),
    }
    key_to_rows = defaultdict(list)
    for row, info in wl.items():
        key_to_rows[info["key"]].append(row)
    density = []
    for label, rng in lane_queues.items():
        a = b = c = 0
        for row in rng:
            if row in measured:
                a += 1
                continue
            key = wl[row]["key"]
            others = [r for r in key_to_rows[key] if r != row and r in measured]
            if others:
                b += 1
            else:
                c += 1
        density.append((label, a, b, c))

    out = []
    out.append("=== n11 probe worklist dupkey census + cross-check ledger (snapshot 2026-12-07 ~18:0xZ) ===")
    out.append("worklist sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa")
    out.append("")
    out.append("--- Part 1: census (pure worklist structure) ---")
    out.append("worklist rows: %d (1..%d)" % (len(wl), max(wl)))
    out.append("unique keys: %d" % len(groups))
    out.append("dup keys: %d (size histogram: %s)" % (
        len(dup_groups),
        dict(sorted(Counter(len(v) for v in dup_groups.values()).items()))))
    out.append("rows in dup groups: %d" % sum(len(v) for v in dup_groups.values()))
    out.append("dup groups fully within rows 1..2000: %d" % sum(
        1 for v in dup_groups.values() if all(r <= 2000 for r in v)))
    out.append("dup groups with >=1 member in rows 1..2000: %d" % sum(
        1 for v in dup_groups.values() if any(r <= 2000 for r in v)))
    out.append("dup groups with >=1 member in rows 1..1341 (measured frontier core): %d" % sum(
        1 for v in dup_groups.values() if any(r <= 1341 for r in v)))
    out.append("")
    out.append("--- Part 2: ledger (local snapshot; verdicts NOT consumed) ---")
    out.append("locally measured rows: %d (coverage by region: %s)" % (n_meas, dict(cov)))
    out.append("gate resolved WIN=%d LOSS=%d INDET@cap=%d gate-incomplete=%d" %
               (n_win, n_loss, n_indef, n_undone))
    out.append("INDET@cap rows (local snapshot): %s" % indef_rows)
    out.append("dup groups with >=2 measured members: %d  PASS(node-exact, both impls): %d  FAIL: %d" %
               (len(ledger), n_pass, n_fail))
    for key, rows, have, ok, entries in ledger:
        out.append("%s rows=%s -> %s %s" % (key, rows, "PASS" if ok else "FAIL",
                                            " ".join("r%d(g=%s,n=%s,t=%s,tn=%s)" % (r, e[0], e[1], e[2], e[3]) for r, e in entries)))
    out.append("")
    out.append("--- upcoming-lane cross-check density (snapshot-time) ---")
    out.append("lane | already-measured | unmeasured-dup-with-measured-member (expected free cross-check) | unmeasured-novel")
    for label, a, b, c in density:
        out.append("%s | %d | %d | %d" % (label, a, b, c))
    out.append("")
    out.append("--- pending cross-checks (exactly 1 measured member) ---")
    out.append("groups pending: %d" % len(pending))
    for key, rows, have in pending:
        out.append("%s rows=%s measured=r%d" % (key, rows, have))
    out.append("")
    out.append("NOTE: rows 1..703 and other segments measured only by older repo kits are")
    out.append("outside this local snapshot; their dup groups appear as pending, not as")
    out.append("disagreements. All rows adoption-pending scratch; 11x11 UNKNOWN.")

    report = "\n".join(out) + "\n"
    with open(os.path.join(HERE, "output", "census-report.txt"), "w") as f:
        f.write(report)
    print(report)
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
