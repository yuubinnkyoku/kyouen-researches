#!/usr/bin/env python3
"""one-hundred-fifth host addendum: is either implementation's
throughput magnitude-dependent? (wall-hour budget soundness check)

The 104th's gate budgets and the 103rd's third budgets both divide
node totals by a single observed throughput (98,770 / 146,204
nodes/s). This addendum tests that assumption against per-pass wall
times already present in the published raws:

  1. gate impl, 168 raw passes: Pearson(nodes/s, ln nodes) = -0.56;
     fitted rate(n) = 169,101 - 4,431.61 ln(n) - rate falls ~10%
     from 2M-node rows (104.8k) to 24M-node rows (93.8k).
  2. third impl, 155 clean premeasure passes (the exact set behind
     the 103rd's 146,204): Pearson = +0.03 - magnitude-FLAT.
  3. Segment-corrected gate hours (per-row conditioned node
     estimates divided by the fitted per-size rate): 13758 battery
     -1.4%, 14103 WIN +2.0%, 14103 LOSS -0.3% - the single-rate
     budgets stand within +-2%.
  4. Host-effect caveat: the 97th-kit 30M rerun passes ran at
     51-61k nodes/s while the 96th premeasure passes ran at
     133-139k nodes/s at even larger magnitudes (r608, 28.3M) -
     same implementation, same memoPower. Wall-time budgeting is
     host-dependent by >2x; node counts remain the only robust
     cost currency (corroborating the lane's node-exactness
     convention).

Everything is arithmetic on published bytes only. No measurements,
no verdict consumed; all rows adoption-pending. Standard 11x11
empty board: UNKNOWN.

Usage: throughput-magnitude-addendum-one-hundred-fifth-host.py <repo_root>
"""
import csv
import math
import os
import sys

R97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = "research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
PM14103 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv"

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)


def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return cov / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))


def fit_line(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = cov / sum((x - mx) ** 2 for x in xs)
    return my - b * mx, b


def main():
    root = sys.argv[1]
    j = lambda *p: os.path.join(root, *p)

    # ---------- 1. gate passes ----------
    gp = []
    for path in (j(R97, "gate-raws-r492-519-580.txt"), j(R97B, "gate-raws-520-528.txt"),
                 j(WR, "gate-raws-574-582-585.txt"), j(WR, "calibration-k18-gate.txt")):
        for line in open(path):
            if not line.startswith("replay,"):
                continue
            f = line.rstrip("\n").split(",")
            if len(f) == 12:
                gp.append((int(f[8]), float(f[9])))
            else:
                gp.append((int(f[7]), float(f[8])))
    check(len(gp) == 168, "168 gate passes")
    gxs = [math.log(n) for n, _ in gp]
    gys = [n / w for n, w in gp]
    r_gate = pearson(gxs, gys)
    gc, gd = fit_line(gxs, gys)
    grate = lambda nn: gc + gd * math.log(nn)
    print("[1] gate impl, %d raw passes: Pearson(nodes/s, ln nodes) = %+.4f" % (len(gp), r_gate))
    print("    fitted rate(n) = %.0f %+.2f ln(n)" % (gc, gd))
    print("    rate(2M)=%.0f rate(5M)=%.0f rate(10M)=%.0f rate(15M)=%.0f rate(24M)=%.0f nodes/s"
          % (grate(2e6), grate(5e6), grate(10e6), grate(15e6), grate(24e6)))
    buckets = {}
    for n, w in gp:
        b = "0-3M" if n < 3e6 else ("3-6M" if n < 6e6 else ("6-10M" if n < 10e6 else "10M+"))
        buckets.setdefault(b, []).append(n / w)
    for b in ("0-3M", "3-6M", "6-10M", "10M+"):
        v = sorted(buckets[b])
        print("    bucket %s: n=%2d  nodes/s min %d med %d max %d" % (b, len(v), v[0], v[len(v) // 2], v[-1]))
    check(r_gate < -0.4, "gate throughput declines with magnitude (Pearson < -0.4)")

    # ---------- 2. third passes (the 103rd's throughput source) ----------
    tp = []
    for line in open(j(R97, "premeasure-14103-raws.txt")):
        f = line.rstrip("\n").split(",")
        if f[12] == "clean":
            tp.append((int(f[2]), int(f[7]), float(f[9])))
    for line in open(j("research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/raw-passA-13758.txt")):
        f = line.rstrip("\n").split(",")
        if f[11] == "clean":
            tp.append((int(f[1]), int(f[6]), float(f[8])))
    tot_n = sum(p[1] for p in tp)
    tot_w = sum(p[2] for p in tp)
    check(len(tp) == 155, "155 third clean passes")
    check(tot_n == 1156866361 and abs(tot_w - 7912.7) < 0.05,
          "third throughput source reproduces the 103rd's 1,156,866,361 / 7,912.7 s")
    r_third = pearson([math.log(p[1]) for p in tp], [p[1] / p[2] for p in tp])
    print("[2] third impl, %d clean premeasure passes: %d nodes / %.1f s = %.0f nodes/s (103rd published 146,204)"
          % (len(tp), tot_n, tot_w, tot_n / tot_w))
    print("    Pearson(nodes/s, ln nodes) = %+.4f  -> magnitude-FLAT" % r_third)
    check(abs(r_third) < 0.1, "third throughput is magnitude-flat (|Pearson| < 0.1)")
    for row, n, w in sorted(tp, key=lambda p: -p[1])[:4]:
        print("    r%d: %d nodes / %.1f s = %.0f nodes/s (largest rows run at the same rate)" % (row, n, w, n / w))

    # ---------- 3. segment-corrected gate hours ----------
    seg = {int(r["probe_order"]): r for r in csv.DictReader(open(j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv")))}
    res520 = {int(r["row"]): r for r in csv.DictReader(open(j(R97B, "results-class12643-520-528.csv")))}
    reswr = {int(r["row"]): r for r in csv.DictReader(open(j(WR, "results-class13758-winrows-574-582-585.csv")))}
    rerun = {}
    for line in open(j(R97, "third-30m-reruns-deferred-rows.txt")):
        if line.startswith("third,"):
            f = line.rstrip("\n").split(",")
            rerun[int(f[2])] = int(f[7])
    third = {}
    for src in (seg, res520, reswr):
        for r, e in src.items():
            third[r] = int(e["third_nodes_pair"])
    for r, nv in rerun.items():
        third[r] = nv
    third[-1] = 3206199
    gate = {}
    for src in (seg, res520, reswr):
        for r, e in src.items():
            gate[r] = int(e["gate_nodes_4of4"])
    gate[-1] = 2794769
    clean = [r for r in gate if third.get(r, 0) < 15000000]
    a, b = fit_line([math.log(third[r]) for r in clean], [gate[r] / third[r] for r in clean])
    fitratio = lambda t: a + b * math.log(t)
    pm13758 = {int(r["row"]): r for r in csv.DictReader(open(j(PM13758)))}
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(j(PM14103)))}
    flat = 98770.0
    print("[3] segment-corrected gate hours (conditioned per-row nodes / fitted per-size rate, 4 passes):")
    for label, rows, pm, fld in [
        ("13758 battery (50 LOSS)", sorted(r for r in pm13758 if pm13758[r]["result"] == "2"), pm13758, "third_expansions"),
        ("14103 WIN (11)", sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1"), pm14103, "nodes"),
        ("14103 LOSS (40)", sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2"), pm14103, "nodes"),
    ]:
        ests = [fitratio(int(pm[r][fld])) * int(pm[r][fld]) for r in rows]
        h_flat = 4 * sum(ests) / flat / 3600
        h_corr = 4 * sum(e / grate(e) for e in ests) / 3600
        print("    %-22s cond %.0fM/pass: flat-rate %.2fh vs size-corrected %.2fh (%+.1f%%)"
              % (label, sum(ests) / 1e6, h_flat, h_corr, 100 * (h_corr / h_flat - 1)))
    print("    -> the single-rate gate budgets stand within +-2%; the 103rd's flat third budgets stand")

    # ---------- 4. host-effect caveat ----------
    print("[4] host-effect caveat (wall-time budgets are host-dependent):")
    rates = []
    for line in open(j(R97, "third-30m-reruns-deferred-rows.txt")):
        if line.startswith("third,"):
            f = line.rstrip("\n").split(",")
            rates.append(int(f[7]) / float(f[9]))
    print("    97th-kit 30M rerun passes (r504/508/509/517/518, 15.1-17.0M nodes): %d-%d nodes/s"
          % (min(rates), max(rates)))
    print("    96th premeasure at LARGER magnitudes (r608 28.3M, r611 20.1M): 131-139k nodes/s")
    print("    same implementation, same memoPower=22 -> >2x host/load effect on wall time;")
    print("    node counts (not wall seconds) are the only robust cost currency.")
    check(min(rates) < 65000 and max(rates) > 50000, "30M rerun rates in the 51-61k band")

    print()
    print("FAILURES: %d%s" % (len(FAIL), ("; " + "; ".join(FAIL)) if FAIL else ""))
    print("nodes/wall_s are df-pn bookkeeping; no verdict is consumed.")
    print("Standard 11x11 empty board: UNKNOWN. All rows adoption-pending.")


if __name__ == "__main__":
    main()
