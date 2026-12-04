#!/usr/bin/env python3
"""one-hundred-fifth host (audit-only): independent verification of the
104th host's gate-side cost preview, plus a magnitude-conditioned ratio
model the 104th did not publish.

The 104th's gate-cost-preview-one-hundred-fourth-host.py was re-run
unchanged on this host (second host); its output is byte-identical to
the published one (separate output file in this kit). This script is a
deliberately independent implementation: one generic raw parser with
per-line layout auto-detection (instead of per-file hardcoded
indices), integrated per-row CSV cross-checks, and its own arithmetic.

New on this host (all falsifiable, all from published bytes only):

  1. The gate/third ratio is NOT magnitude-free: Pearson(ratio,
     ln(third)) = -0.84 over the 36 clean pairs (-0.83 within class
     12643 alone), i.e. the ratio drifts DOWN as rows get bigger.
     The 104th's single median 0.8677 is therefore an OVERestimate for
     large rows - safe for budgeting, but it skews the 30M-escalation
     predictions.
  2. A fitted line ratio(t) = a + b*ln(t) validated on the six rows
     the 104th had to exclude from the ratio sample (504/508/509/517/
     518 capped->30M reruns, and 574 clean @30M): all six observed
     ratios lie below the clean-sample median and within +-0.013 of
     the fitted line.
  3. Refined falsifiable escalation predictions: r608/r611/r617 need
     a 30M gate budget; r616/r644 are predicted to FIT under 15M
     (conditioned estimates 14.83M / 14.78M, ~1.5% margin). The
     104th's median-based set of five is refined to a robust three
     plus a borderline two.
  4. A free determinism checkpoint for the next measurement host:
     13758 gate-battery row 580 already has published two-impl
     numbers (gate 2,208,019 4/4 @15M, third pair 2,511,005); the
     battery must reproduce both node-exactly.
  5. Fresh-row planning heuristics (labeled heuristic, not
     measurement), now with the legal-count distributions of the
     actual fresh rows from the published frontier-inputs file.

Everything is arithmetic on published bytes only. No measurements, no
verdict consumed; all rows adoption-pending; WIN/LOSS adjudication
belongs to the chain owner. Standard 11x11 empty board: UNKNOWN.

Usage: independent-gate-cost-verification-one-hundred-fifth-host.py <repo_root>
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
FRONT = "research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv"
K104OUT = "research/experiments/n11-gate-cost-preview-and-k103-rerun-one-hundred-fourth-host/reaudit/output/gate-cost-preview.txt"

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return cov / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))


def main():
    root = sys.argv[1]
    j = lambda *p: os.path.join(root, *p)

    # ---------- published CSVs (row identity + expected values) ----------
    seg = {int(r["probe_order"]): r for r in csv.DictReader(open(j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv")))}
    res520 = {int(r["row"]): r for r in csv.DictReader(open(j(R97B, "results-class12643-520-528.csv")))}
    reswr = {int(r["row"]): r for r in csv.DictReader(open(j(WR, "results-class13758-winrows-574-582-585.csv")))}
    key_to_row = {}
    for src in (seg, res520, reswr):
        for r, e in src.items():
            key_to_row[e["key_lo"]] = r
    check(len(seg) == 29, "gate-segment CSV has 29 rows")
    check(len(res520) == 9, "results-520-528 CSV has 9 rows")
    check(len(reswr) == 3, "winrows CSV has 3 rows")

    # ---------- generic raw parser: auto-detect layout per line ----------
    rows = {}
    tot_n = 0
    tot_w = 0.0
    n_pass = 0

    def eat(path, row_of):
        nonlocal tot_n, tot_w, n_pass
        for line in open(path):
            if not line.startswith("replay,"):
                continue
            f = line.rstrip("\n").split(",")
            if len(f) == 12:
                nodes, wall, legal = int(f[8]), float(f[9]), int(f[4])
                row = row_of(f[1])          # id field (rNNN.ppK)
            elif len(f) == 11:
                nodes, wall, legal = int(f[7]), float(f[8]), int(f[3])
                row = row_of(f[9])          # key_lo field
            else:
                check(False, "unexpected field count in %s" % path)
                continue
            ent = rows.setdefault(row, {"nodes": [], "wall": [], "legal": legal})
            ent["nodes"].append(nodes)
            ent["wall"].append(wall)
            tot_n += nodes
            tot_w += wall
            n_pass += 1

    eat(j(R97, "gate-raws-r492-519-580.txt"), lambda idf: int(idf.split(".")[0].lstrip("r")))
    eat(j(R97B, "gate-raws-520-528.txt"), lambda key: key_to_row[key])
    eat(j(WR, "gate-raws-574-582-585.txt"), lambda key: key_to_row[key])
    eat(j(WR, "calibration-k18-gate.txt"), lambda key: -1)

    check(len(rows) == 42, "42 gate rows parsed (got %d)" % len(rows))
    check(n_pass == 168, "168 raw passes parsed (got %d)" % n_pass)
    nonexact = sorted(r for r, e in rows.items() if len(set(e["nodes"])) != 1)
    check(not nonexact, "4/4 node-exact on all rows (violations: %s)" % nonexact)
    check(all(len(e["nodes"]) == 4 for e in rows.values()), "every row has exactly 4 passes")
    print("[A] gate raws: %d rows / %d passes, node-exact violations: %d"
          % (len(rows), n_pass, len(nonexact)))

    # ---------- integrated per-row cross-checks vs published CSVs ----------
    xchk = 0
    for r, e in sorted(rows.items()):
        if r == -1:
            check(e["nodes"][0] == 2794769, "k18 gate nodes 2,794,769 (published calibration)")
            check(e["legal"] == 88, "k18 legal 88")
            xchk += 1
            continue
        src = seg if r in seg else (res520 if r in res520 else reswr)
        check(e["nodes"][0] == int(src[r]["gate_nodes_4of4"]),
              "row %d gate nodes %d == CSV" % (r, e["nodes"][0]))
        check(e["legal"] == int(src[r]["legal"]), "row %d legal %d == CSV" % (r, e["legal"]))
        xchk += 1
    print("[B] per-row CSV cross-checks: %d rows (segment 29 + rows 520-528 x9 + winrows 3 + k18)" % xchk)

    # ---------- throughput ----------
    gate_tp = tot_n / tot_w
    print("[C] gate throughput: %d nodes / %.1f s = %.0f nodes/s" % (tot_n, tot_w, gate_tp))

    # ---------- third nodes per row ----------
    third = {}
    verdict = {}
    for src in (seg, res520, reswr):
        for r, e in src.items():
            third[r] = int(e["third_nodes_pair"])
            verdict[r] = e["verdict"]
    rerun = {}
    for line in open(j(R97, "third-30m-reruns-deferred-rows.txt")):
        if line.startswith("third,"):
            f = line.rstrip("\n").split(",")
            rerun.setdefault(int(f[2]), set()).add(int(f[7]))
    for r, vals in rerun.items():
        check(len(vals) == 1, "30M rerun row %d A/B node-identical" % r)
        third[r] = vals.pop()
    check(sorted(rerun) == [504, 508, 509, 517, 518], "rerun rows are exactly 504/508/509/517/518")
    # the replaced CSV values must have been the 15M cap sentinel
    for r in rerun:
        raw_csv = int((seg if r in seg else res520)[r]["third_nodes_pair"])
        check(raw_csv == 15000001, "row %d pre-replacement third was the cap sentinel 15000001" % r)
    # after replacement, third >= 15M may only remain on rerun rows and 574
    big_left = sorted(r for r, t in third.items() if t >= 15000000 and r not in rerun and r != 574)
    check(not big_left, "no unexplained >=15M third values (%s)" % big_left)
    third[-1] = 3206199   # k18 third pair (97th winrows kit README: 3,206,199/3,206,199)
    verdict[-1] = "2"

    # ---------- ratio sample ----------
    pairs = []
    for r, e in rows.items():
        t = third.get(r)
        if t is None or t >= 15000000:
            continue
        cls = "k18" if r == -1 else ("13758" if r in (574, 580, 582, 585) else "12643")
        pairs.append((e["nodes"][0] / t, r, cls, verdict.get(r), t, e["nodes"][0]))
    pairs.sort()
    vals = [p[0] for p in pairs]
    check(len(vals) == 36, "36 clean pairs (got %d)" % len(vals))
    med = vals[len(vals) // 2]      # 104th convention (lower median of 36)
    print("[D] gate/third ratio over %d clean pairs: min %.4f (row %d) median %.4f max %.4f (row %d)"
          % (len(vals), vals[0], pairs[0][1], med, vals[-1], pairs[-1][1]))

    # ---------- ratio structure ----------
    def stats(subset, label):
        v = sorted(p[0] for p in subset)
        if not v:
            print("    %-24s (no pairs)" % label)
            return
        print("    %-24s n=%2d min %.4f med %.4f max %.4f"
              % (label, len(v), v[0], v[len(v) // 2], v[-1]))
    print("[E] ratio structure (new on this host):")
    stats([p for p in pairs if p[2] == "12643"], "class 12643 (rows 492-528)")
    stats([p for p in pairs if p[2] == "13758"], "class 13758 (rows 580/582/585)")
    stats([p for p in pairs if p[2] == "k18"], "k18 calibration")
    stats([p for p in pairs if p[3] == "1"], "verdict WIN (clean)")
    stats([p for p in pairs if p[3] == "2"], "verdict LOSS (clean)")
    gsort = sorted(p[5] for p in pairs)
    stats([p for p in pairs if p[5] >= gsort[len(gsort) // 2]], "larger half by gate nodes")
    stats([p for p in pairs if p[5] < gsort[len(gsort) // 2]], "smaller half by gate nodes")
    r_all = pearson([math.log(p[4]) for p in pairs], [p[0] for p in pairs])
    sub126 = [p for p in pairs if p[2] == "12643"]
    r_126 = pearson([math.log(p[4]) for p in sub126], [p[0] for p in sub126])
    print("    Pearson(ratio, ln third) all clean pairs: %+.4f; within class 12643 alone: %+.4f"
          % (r_all, r_126))
    check(r_all < -0.7 and r_126 < -0.7,
          "ratio magnitude drift is strong both overall and within class 12643")

    # ---------- magnitude-conditioned model (new) ----------
    xs = [math.log(p[4]) for p in pairs]
    ys = [p[0] for p in pairs]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = cov / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    fit = lambda t: a + b * math.log(t)
    print("[F] magnitude-conditioned ratio model (new):")
    print("    fitted on 36 clean pairs: ratio(t) = %.4f %+.5f * ln(t)" % (a, b))
    print("    ratio(5M)=%.4f ratio(10M)=%.4f ratio(15M)=%.4f ratio(20M)=%.4f ratio(28.3M)=%.4f"
          % (fit(5e6), fit(10e6), fit(15e6), fit(20e6), fit(28.3e6)))
    print("    held-out validation on the six rows excluded from the sample:")
    held = []
    for r in (504, 508, 509, 517, 518):
        g = int(seg[r]["gate_nodes_4of4"])
        t = third[r]
        held.append((r, g / t, fit(t)))
        print("      r%d: gate@15M %d / third@30M %d = %.4f  fitted %.4f  resid %+.4f"
              % (r, g, t, g / t, fit(t), g / t - fit(t)))
    g574, t574 = int(reswr[574]["gate_nodes_4of4"]), third[574]
    held.append((574, g574 / t574, fit(t574)))
    print("      r574: gate@30M %d / third@30M %d = %.4f  fitted %.4f  resid %+.4f"
          % (g574, t574, g574 / t574, fit(t574), g574 / t574 - fit(t574)))
    check(all(h[1] < med for h in held),
          "all six held-out large rows lie below the clean-sample median")
    check(max(abs(h[1] - h[2]) for h in held) <= 0.013,
          "held-out residuals within +-0.013 of the fitted line")

    # ---------- premeasure batteries ----------
    pm13758 = {int(r["row"]): r for r in csv.DictReader(open(j(PM13758)))}
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(j(PM14103)))}
    bat13758 = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    loss14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    check(len(bat13758) == 50, "13758 battery = 50 LOSS rows")
    check(len(win14103) == 11, "14103 WIN candidates = 11 rows")
    check(len(loss14103) == 40, "14103 LOSS = 40 rows")
    check(580 in bat13758, "row 580 is inside the 13758 gate battery")

    # ---------- budget estimates: median vs conditioned, with min/max ----------
    print("[G] budget estimates (4 passes, gate tp %.0f nodes/s):" % gate_tp)
    for label, rws, pm, fld in [
        ("13758 gate battery (50 LOSS)", bat13758, pm13758, "third_expansions"),
        ("14103 WIN candidates (11)", win14103, pm14103, "nodes"),
        ("14103 LOSS rows (40)", loss14103, pm14103, "nodes"),
    ]:
        t_tot = sum(int(pm[r][fld]) for r in rws)
        cond = sum(fit(int(pm[r][fld])) * int(pm[r][fld]) for r in rws)
        h = lambda g: 4 * g / gate_tp / 3600
        print("    %s: third %d nodes" % (label, t_tot))
        print("      median-ratio  : gate/pass %.0fM  ~%.2f h   (min %.2f / max %.2f h)"
              % (med * t_tot / 1e6, h(med * t_tot), h(vals[0] * t_tot), h(vals[-1] * t_tot)))
        print("      conditioned   : gate/pass %.0fM  ~%.2f h   (%.1f%% below median-based)"
              % (cond / 1e6, h(cond), 100 * (1 - cond / (med * t_tot))))

    # ---------- escalation predictions: robustness + conditioned ----------
    print("[H] 30M-escalation predictions (falsifiable; est gate nodes >= 15M/pass):")
    robust, borderline, conditioned_30m, conditioned_fit = [], [], [], []
    for r in sorted(pm14103):
        t = int(pm14103[r]["nodes"])
        lo, mi, hi = vals[0] * t, med * t, vals[-1] * t
        c = fit(t) * t
        if mi >= 15000000:
            tag = "ROBUST" if lo >= 15000000 else "BORDERLINE"
            print("    r%d third %d -> median-est %.2fM [lo %.2f / hi %.2f] %s; conditioned-est %.2fM -> %s"
                  % (r, t, mi / 1e6, lo / 1e6, hi / 1e6, tag, c / 1e6,
                     "30M" if c >= 15000000 else "fits @15M"))
            (robust if tag == "ROBUST" else borderline).append(r)
            (conditioned_30m if c >= 15000000 else conditioned_fit).append(r)
    print("    median-based set: %s robust, %s borderline (within observed ratio band)"
          % (robust, borderline))
    print("    conditioned prediction: 30M needed for %s; %s fit under 15M (~1.5%% margin)"
          % (conditioned_30m, conditioned_fit))
    print("    next host: budget 30M for %s; run %s at 15M first and escalate only if capped"
          % (conditioned_30m, conditioned_fit))
    mx = max(med * int(pm13758[r]["third_expansions"]) for r in bat13758)
    mx_row = max(bat13758, key=lambda r: int(pm13758[r]["third_expansions"]))
    hi13758 = vals[-1] * int(pm13758[mx_row]["third_expansions"])
    cond13758 = fit(int(pm13758[mx_row]["third_expansions"])) * int(pm13758[mx_row]["third_expansions"])
    check(hi13758 < 15000000,
          "13758 battery: no 30M row at any observed ratio (max median-est %.2fM at r%d, max-ratio %.2fM, conditioned %.2fM)"
          % (mx / 1e6, mx_row, hi13758 / 1e6, cond13758 / 1e6))
    print("    13758 battery: none at median (max %.2fM at r%d); none at max observed ratio (%.2fM); conditioned %.2fM"
          % (mx / 1e6, mx_row, hi13758 / 1e6, cond13758 / 1e6))

    # ---------- row 580 determinism checkpoint ----------
    print("[I] determinism checkpoint for the next measurement host (new):")
    print("    13758 battery row 580 (key_lo %s, legal %s) already has published two-impl numbers:"
          % (seg[580]["key_lo"], seg[580]["legal"]))
    print("      gate %s nodes 4/4 node-exact @15M (95th-host raws, recovered in the 97th kit)"
          % seg[580]["gate_nodes_4of4"])
    print("      third pair %s clean @15M" % seg[580]["third_nodes_pair"])
    print("    the 102nd-kit input r580.input.csv carries the same key_lo, so the battery")
    print("    run must reproduce both numbers node-exactly or something is wrong.")

    # ---------- fresh-row heuristics ----------
    fr = [l.rstrip("\n").split(",") for l in open(j(FRONT)) if l.startswith("target,")]
    check(len(fr) == 175, "frontier-inputs has 175 rows (529-703)")
    # row indexing pinned at three independent points (r545/r580/r598 keys)
    check(fr[51][3] == "1189231845321998368", "frontier row 580 key matches 102nd-kit r580 input")
    check(fr[16][3] == "10412322407200063520", "frontier row 545 key matches 13758 premeasure")
    check(fr[69][3] == "1189794726555942944", "frontier row 598 key matches 14103 premeasure")
    print("[J] fresh-row planning heuristics (NOT measurements - distribution transfer):")
    l530 = [int(fr[i][5]) for i in range(1, 16)]
    l12643_hist = [int(seg[r]["legal"]) for r in seg if 492 <= r <= 519] + \
                  [int(res520[r]["legal"]) for r in res520]
    print("    rows 530-544 legal: min %d med %d max %d (class 12643 rows 492-528: min %d med %d max %d - similar)"
          % (min(l530), sorted(l530)[len(l530) // 2], max(l530),
             min(l12643_hist), sorted(l12643_hist)[len(l12643_hist) // 2], max(l12643_hist)))
    c12643 = sorted(t for r, t in third.items() if 492 <= r <= 528 and t < 15000000)
    est = c12643[len(c12643) // 2] * 15
    print("    if rows 530-544 are typical of class 12643 clean rows (third med %.2fM): third ~%.0fM (~%.2f h at 146,204 nodes/s)"
          % (c12643[len(c12643) // 2] / 1e6, est / 1e6, est / 146204 / 3600))
    print("      gate side: ~%.0fM/pass, 4-pass ~%.2f h (conditioned ratio at that magnitude)"
          % (fit(est) * est / 1e6, 4 * fit(est) * est / gate_tp / 3600))
    l648 = int(fr[119][5])
    l650 = int(fr[121][5])
    hi14103 = sorted(int(pm14103[r]["nodes"]) for r in pm14103 if int(pm14103[r]["legal"]) >= 95)
    print("    rows 648/650 legal: %d/%d - the TOP of the class 14103 range (78-100, med 91);"
          % (l648, l650))
    print("      class rows with legal>=95 (n=%d) have third nodes min %.2fM med %.2fM max %.2fM (vs class med %.2fM)"
          % (len(hi14103), hi14103[0] / 1e6, hi14103[len(hi14103) // 2] / 1e6, hi14103[-1] / 1e6,
             sorted(int(pm14103[r]["nodes"]) for r in pm14103)[25] / 1e6))
    est648 = 2 * hi14103[len(hi14103) // 2]
    print("      typical-of-high-legal third ~%.1fM for the pair; legal is only a weak cost predictor (Pearson(ln third, legal)=0.50 in 12643)"
          % (est648 / 1e6,))
    l16513 = [int(fr[i][5]) for i in range(122, 175)]
    print("    16513 rows 651-703 (x%d): no class history at all; legal min %d med %d max %d;"
          % (len(l16513), min(l16513), sorted(l16513)[len(l16513) // 2], max(l16513)))
    print("      only the 104th per-row bound applies (15.41M nodes/pass gate, ~624 s/row 4-pass)")
    print("    caveat: coordinator-selected rows may be atypically hard; treat as planning hints only.")

    # ---------- cross-check vs the 104th's published output ----------
    print("[K] cross-check vs the 104th's published gate-cost-preview.txt:")
    pub = open(j(K104OUT)).read()

    def pub_has(fragment):
        check(fragment in pub, "published output contains: %s" % fragment)
        print("    MATCH  %s" % fragment)

    pub_has("gate raws: 42 rows, 4/4 node-exact on all (0 violations)")
    pub_has("gate throughput (all raw passes): 1024541424 nodes / 10373.0 s = 98770 nodes/s")
    pub_has("gate/third ratio over 36 published pairs: min 0.8446 (row 497) median 0.8677 max 0.8842 (row 501)")
    pub_has("13758 gate battery (50 LOSS rows): third 289939989 nodes -> gate est 252M/pass, 4-pass 1.01G nodes, ~2.83 h at gate throughput")
    pub_has("14103 WIN candidates (11 rows): third 136446993 nodes -> gate est 118M/pass, 4-pass 0.47G nodes, ~1.33 h at gate throughput")
    pub_has("14103 LOSS rows (40): third 282001931 nodes -> gate est 245M/pass, 4-pass 0.98G nodes, ~2.75 h at gate throughput")
    pub_has("r608 (third 28316904 -> est 24.57M), r611 (third 20139304 -> est 17.48M), r616 (third 17520496 -> est 15.20M), r617 (third 18610085 -> est 16.15M), r644 (third 17463843 -> est 15.15M)")
    pub_has("13758 predicted gate-30M rows: none (max est 13.11M at row 597)")
    check(tot_n == 1024541424, "this host's total nodes == published 1,024,541,424")
    check(abs(gate_tp - 98770) < 1.0, "this host's throughput rounds to published 98,770")
    check(abs(vals[0] - 0.8446) < 0.00005 and abs(med - 0.8677) < 0.00005
          and abs(vals[-1] - 0.8842) < 0.00005,
          "this host's ratio min/median/max round to published 0.8446/0.8677/0.8842")
    print("    independent arithmetic agrees with every published number")

    print()
    print("FAILURES: %d%s" % (len(FAIL), ("; " + "; ".join(FAIL)) if FAIL else ""))
    print("nodes/wall_s are df-pn bookkeeping; no verdict is consumed.")
    print("Standard 11x11 empty board: UNKNOWN. All rows adoption-pending.")


if __name__ == "__main__":
    main()
