#!/usr/bin/env python3
"""one-hundred-third host addendum: battery cost preview for the next
measurement host, derived by arithmetic from published premeasure
evidence only (96th 13758 results CSV, recovered 14103 premeasure
CSV + raws, 96th 13758 raw-passA). No new measurements.

Outputs the third-implementation node totals for the two premeasured
batteries and an observed third-impl clean-pass throughput
(nodes/wall-second, computed from the clean raw lines of both
premeasure raw files), so the next measurement host can budget the
run order before starting. Gate-side (4-pass fresh-cold) node counts
are NOT in the premeasure evidence and are not estimated here beyond
noting the escalation advisories. Fresh segments (12643 rows 530-544,
14103 rows 648/650, 16513 rows 651-703) have no premeasure and no
estimate.

Usage: battery-cost-preview.py <repo_root>

Standard 11x11 empty board: UNKNOWN. All rows adoption-pending.
"""
import csv
import os
import sys


def main():
    root = sys.argv[1]

    pm13758 = {int(r["row"]): r for r in csv.DictReader(open(os.path.join(
        root, "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv")))}
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(os.path.join(
        root, "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv")))}

    bat13758 = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    assert len(bat13758) == 50
    win14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    loss14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    assert len(win14103) == 11 and len(loss14103) == 40

    tot_nodes = 0
    tot_wall = 0.0
    for line in open(os.path.join(root, "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-raws.txt")):
        f = line.rstrip("\n").split(",")
        if f[12] == "clean":
            tot_nodes += int(f[7])
            tot_wall += float(f[9])
    for line in open(os.path.join(root, "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/raw-passA-13758.txt")):
        f = line.rstrip("\n").split(",")
        if f[11] == "clean":
            tot_nodes += int(f[6])
            tot_wall += float(f[8])
    rate = tot_nodes / tot_wall

    s13758 = sum(int(pm13758[r]["third_expansions"]) for r in bat13758)
    swin = sum(int(pm14103[r]["nodes"]) for r in win14103)
    sloss = sum(int(pm14103[r]["nodes"]) for r in loss14103)
    big13758 = max(bat13758, key=lambda r: int(pm13758[r]["third_expansions"]))
    big14103 = max(win14103 + loss14103, key=lambda r: int(pm14103[r]["nodes"]))

    print("third-impl clean-pass throughput: %d nodes / %.1f s = %.0f nodes/s"
          % (tot_nodes, tot_wall, rate))
    print("13758 gate battery (50 LOSS rows): third nodes %d = %.2f h at rate"
          % (s13758, s13758 / rate / 3600))
    print("  largest row %d (%s nodes); 30M advisory rows: 572 (near cap), 597"
          % (big13758, pm13758[big13758]["third_expansions"]))
    print("14103 WIN candidates (11 rows, run first): third nodes %d = %.2f h at rate"
          % (swin, swin / rate / 3600))
    print("14103 LOSS rows (40): third nodes %d = %.2f h at rate"
          % (sloss, sloss / rate / 3600))
    print("  largest row %d (%s nodes); 30M advisory rows: 606 608 611 616 617 618 644"
          % (big14103, pm14103[big14103]["nodes"]))
    print("14103 fresh rows 648/650: no premeasure (full two-impl battery)")
    print("12643 rows 530-544 (15) + 16513 rows 651-703 (53): no premeasure")
    print("12643 row 529: single-pass LOSS 10,897,398 nodes (re-pair needed)")
    print("gate-side (4-pass fresh-cold) node counts are not in the premeasure evidence;")
    print("budget them from the 97th gate raws (rows 520-528: 2.0M-9.0M nodes @15M).")
    print("nodes/wall_s are df-pn bookkeeping; no verdict is consumed.")


if __name__ == "__main__":
    main()
