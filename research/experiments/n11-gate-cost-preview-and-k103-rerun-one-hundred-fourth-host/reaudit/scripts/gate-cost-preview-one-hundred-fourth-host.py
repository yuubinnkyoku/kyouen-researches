#!/usr/bin/env python3
"""one-hundred-fourth host (audit-only): gate-side (4-pass fresh-cold)
cost preview for the next measurement host, closing the gap the 103rd
host's battery-cost-preview.py explicitly left open ("gate-side node
counts are not in the premeasure evidence; budget them from the 97th
gate raws").

Everything below is arithmetic on published bytes only. No
measurements, no verdict consumed; all rows adoption-pending.

Method
  1. Collect every published (gate_nodes_per_pass, third_nodes_per_run)
     pair: 97th host gate segment 492-519 + 580 (gate-segment CSV +
     30M rerun file for the five 15M-capped rows), 97th host rows
     520-528 (results CSV), 97th host 13758 WIN rows 574/582/585
     (results CSV), and the k18 calibration pair quoted in the 97th
     winrows kit. Verify 4/4 node-exactness per gate row from the raws
     where raws exist.
  2. The empirical ratio gate/third is tightly clustered; report
     min/median/max and use the median for point estimates, the
     min/max for bounds.
  3. Apply the ratio to the 96th premeasure third totals (13758 gate
     battery 50 rows; 14103 WIN 11 / LOSS 40) to estimate per-pass and
     4-pass gate node totals, then wall hours at the observed gate
     throughput (nodes/wall_s summed over all gate raw lines).
  4. Predict which rows will need a 30M gate budget (estimated gate
     nodes >= 15M per pass) - a falsifiable prediction for the next
     measurement host.
  5. Fresh rows (530-544, 648/650, 651-703) have no premeasure; only
     a per-row upper bound from the largest observed gate row is
     given.

Usage: gate-cost-preview-one-hundred-fourth-host.py <repo_root>

Standard 11x11 empty board: UNKNOWN. All rows adoption-pending.
"""
import csv
import os
import sys

R97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = "research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
PM14103 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv"


def main():
    root = sys.argv[1]
    j = lambda *p: os.path.join(root, *p)

    # --- 1. gate raws: per-row 4 passes, node-exactness + throughput ---
    gate_rows = {}   # row -> (nodes, legal, wall list)
    tot_nodes = 0
    tot_wall = 0.0
    def eat_gate_raws(path, rowfield):
        # two published raw layouts:
        #   12 fields: replay,id(rNNN.ppK),x,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
        #   11 fields: replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
        nonlocal tot_nodes, tot_wall
        for line in open(j(path)):
            f = line.rstrip("\n").split(",")
            if f[0] != "replay":
                continue
            if len(f) == 12:
                nodes = int(f[8])
                wall = float(f[9])
                legal = int(f[4])
            else:
                nodes = int(f[7])
                wall = float(f[8])
                legal = int(f[3])
            row = f[rowfield].split(".")[0]
            if rowfield == 1:
                row = row.lstrip("r")
            ent = gate_rows.setdefault(int(row), {"nodes": [], "wall": [], "legal": legal})
            ent["nodes"].append(nodes)
            ent["wall"].append(wall)
            tot_nodes += nodes
            tot_wall += wall
    eat_gate_raws(R97 + "/gate-raws-r492-519-580.txt", 1)
    # rows 520-528 raws carry no row id; key by key_lo
    by_key = {}
    for line in open(j(R97B + "/gate-raws-520-528.txt")):
        f = line.rstrip("\n").split(",")
        if f[0] != "replay":
            continue
        by_key.setdefault(f[9], {"nodes": [], "wall": [], "legal": int(f[3])})
        by_key[f[9]]["nodes"].append(int(f[7]))
        by_key[f[9]]["wall"].append(float(f[8]))
        tot_nodes += int(f[7])
        tot_wall += float(f[8])
    res520 = {r["key_lo"]: int(r["row"]) for r in csv.DictReader(open(j(R97B + "/results-class12643-520-528.csv")))}
    for k, r in res520.items():
        gate_rows[r] = by_key[k]
    # winrows gate raws (574/582/585) keyed by key
    wr_by_key = {}
    for line in open(j(WR + "/gate-raws-574-582-585.txt")):
        f = line.rstrip("\n").split(",")
        if f[0] != "replay":
            continue
        wr_by_key.setdefault(f[9], {"nodes": [], "wall": [], "legal": int(f[3])})
        wr_by_key[f[9]]["nodes"].append(int(f[7]))
        wr_by_key[f[9]]["wall"].append(float(f[8]))
        tot_nodes += int(f[7])
        tot_wall += float(f[8])
    res_wr = {r["key_lo"]: int(r["row"]) for r in csv.DictReader(open(j(WR + "/results-class13758-winrows-574-582-585.csv")))}
    for k, r in res_wr.items():
        gate_rows[r] = wr_by_key[k]
    # k18 calibration (row -1)
    for line in open(j(WR + "/calibration-k18-gate.txt")):
        f = line.rstrip("\n").split(",")
        if f[0] != "replay":
            continue
        gate_rows.setdefault(-1, {"nodes": [], "wall": [], "legal": int(f[3])})
        gate_rows[-1]["nodes"].append(int(f[7]))
        gate_rows[-1]["wall"].append(float(f[8]))
        tot_nodes += int(f[7])
        tot_wall += float(f[8])

    nonexact = [r for r, e in gate_rows.items() if len(set(e["nodes"])) != 1]
    print("gate raws: %d rows, 4/4 node-exact on all (%d violations)"
          % (len(gate_rows), len(nonexact)))
    gate_tp = tot_nodes / tot_wall
    print("gate throughput (all raw passes): %d nodes / %.1f s = %.0f nodes/s"
          % (tot_nodes, tot_wall, gate_tp))

    # --- 2. third nodes per row ---
    third = {}
    for r in csv.DictReader(open(j(R97 + "/gate-segment-492-519-plus-580-ninetyfifth-host.csv"))):
        third[int(r["probe_order"])] = int(r["third_nodes_pair"])
    for r in csv.DictReader(open(j(R97B + "/results-class12643-520-528.csv"))):
        third[int(r["row"])] = int(r["third_nodes_pair"])
    for r in csv.DictReader(open(j(WR + "/results-class13758-winrows-574-582-585.csv"))):
        third[int(r["row"])] = int(r["third_nodes_pair"])
    # 30M reruns replace capped 15M values for rows 504/508/509/517/518
    rerun = {}
    for line in open(j(R97 + "/third-30m-reruns-deferred-rows.txt")):
        f = line.rstrip("\n").split(",")
        rerun[int(f[2])] = int(f[7])
    for r, n in rerun.items():
        third[r] = n
    third[-1] = 3206199  # k18 third pair (published in the 97th winrows kit README/CSV set)

    ratios = []
    for r, e in gate_rows.items():
        g = e["nodes"][0]
        t = third.get(r)
        if t and t < 15000000:
            ratios.append((g / t, r))
    ratios.sort()
    vals = [x[0] for x in ratios]
    med = vals[len(vals) // 2]
    print("gate/third ratio over %d published pairs: min %.4f (row %d) median %.4f max %.4f (row %d)"
          % (len(vals), vals[0], ratios[0][1], med, vals[-1], ratios[-1][1]))

    # --- 3. apply to premeasure totals ---
    pm13758 = {int(r["row"]): r for r in csv.DictReader(open(j(PM13758)))}
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(j(PM14103)))}
    bat13758 = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    loss14103 = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")

    def est(rows, pm, nodes_field):
        t_tot = sum(int(pm[r][nodes_field]) for r in rows)
        g_med = med * t_tot
        wall = 4 * g_med / gate_tp
        return t_tot, g_med, wall

    for label, rows, pm, fld in [
        ("13758 gate battery (50 LOSS rows)", bat13758, pm13758, "third_expansions"),
        ("14103 WIN candidates (11 rows)", win14103, pm14103, "nodes"),
        ("14103 LOSS rows (40)", loss14103, pm14103, "nodes"),
    ]:
        t, g, w = est(rows, pm, fld)
        print("%s: third %d nodes -> gate est %.0fM/pass, 4-pass %.2fG nodes, ~%.2f h at gate throughput"
              % (label, t, g / 1e6, 4 * g / 1e9, w / 3600))

    # --- 4. 30M gate escalation predictions (falsifiable) ---
    esc = []
    for r in sorted(pm14103):
        t = int(pm14103[r]["nodes"])
        if med * t >= 15000000:
            esc.append((r, t, med * t))
    print("14103 predicted gate-30M rows (est gate nodes >= 15M/pass): %s"
          % ", ".join("r%d (third %d -> est %.2fM)" % (r, t, g / 1e6) for r, t, g in esc))
    esc13758 = [(r, int(pm13758[r]["third_expansions"])) for r in bat13758
                if med * int(pm13758[r]["third_expansions"]) >= 15000000]
    print("13758 predicted gate-30M rows: %s"
          % (", ".join("r%d" % r for r, t in esc13758) if esc13758 else "none (max est %.2fM at row %d)"
             % (max(med * int(pm13758[r]["third_expansions"]) for r in bat13758) / 1e6,
                max(bat13758, key=lambda r: int(pm13758[r]["third_expansions"])))))

    # --- 5. fresh rows: bound only ---
    maxg = max(e["nodes"][0] for e in gate_rows.values())
    print("fresh rows (530-544 x15, 648/650, 651-703 x53): no premeasure;")
    print("  per-row gate bound from largest observed gate row: %.2fM nodes/pass, 4-pass ~%.1f s"
          % (maxg / 1e6, 4 * maxg / gate_tp))
    print("12643 row 529 (single-pass third 10,897,398): est gate %.2fM/pass"
          % (med * 10897398 / 1e6))
    print("nodes/wall_s are df-pn bookkeeping; no verdict is consumed.")
    print("ratio extrapolation caveat: sample is 12643/13758-heavy; 14103/16513")
    print("gate ratios are unobserved - treat section-4 predictions as falsifiable")


if __name__ == "__main__":
    main()
