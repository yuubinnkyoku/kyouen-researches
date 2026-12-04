#!/usr/bin/env python3
"""one-hundred-sixth host (audit-only): LOO-calibrated per-row
prediction ledger for the whole ready-to-run backlog (rows 529-703).

The 104th published the gate-side cost preview (single median ratio
0.8677, gate throughput 98,770 nodes/s, battery budgets, a five-row
30M-escalation set). The 105th verified it independently, showed the
gate/third ratio is NOT magnitude-free (Pearson -0.84), fitted
ratio(t) = 1.1229 - 0.01657 ln(t), validated on the six rows excluded
from the sample, and refined the escalation set to {608, 611, 617}
robust + {616, 644} predicted to fit @15M with ~1.5% margin.

This host adds what neither published: an honest error envelope for
the ratio model and a complete per-row, machine-scoreable prediction
ledger for all 175 frontier rows.

New on this host (all falsifiable, published bytes only):

  1. Leave-one-out calibration over the 36 clean pairs: LOO residual
     max |r| = 0.0191 (r512), RMS 0.0063, median 0.0035. The six
     held-out rows the 105th validated (max |resid| 0.0123) all sit
     INSIDE this LOO envelope - the envelope is honest, not tight.
  2. Under the LOO envelope the 30M-escalation set refines again:
     {608, 611, 617} robustly need 30M (entire LOO band above 15M),
     but {616, 644} have their LOO upper band ABOVE 15M
     (15.17M / 15.12M): the 105th's "~1.5% margin" is smaller than
     the model's own +-2.2% error bar, so "fits @15M" is NOT a
     robust prediction for these two - run at 15M first, but an
     escalation there would not falsify the model.
  3. A per-row ledger CSV for all 175 rows (529-703): 101 rows with
     measured third (conditioned gate prediction + observed-ratio
     band + LOO band + 4-pass totals + escalation flag), 3 rows
     already gate-measured (574/582/585), 18 heuristic class-transfer
     rows (529-544, 648/650), 53 bound-only rows (651-703).
  4. Position-level dedup accounting: the one cross-class duplicate
     (row 580 == row 628, s5 index 473519, byte-identical kit inputs)
     is double-counted in the published battery sums; dedup-adjusted
     totals are published alongside.
  5. A --score mode: given a measurement CSV (row,gate_nodes_4of4),
     scores every measured row against the ledger (relative
     deviation, in/out of observed band, in/out of LOO band).

Everything is arithmetic on published bytes only. No measurements, no
verdict consumed; all rows adoption-pending; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s are df-pn bookkeeping.
Standard 11x11 empty board: UNKNOWN.

Usage: backlog-prediction-ledger-one-hundred-sixth-host.py <repo_root> [--score <csv>]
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
FACTS = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv"
IN580 = "research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery/r580.input.csv"
IN628 = "research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650/r628.input.csv"

GATE_TP = 98770.0          # 104th/105th published gate throughput
PUB_A, PUB_B = 1.1229, -0.01657   # 105th published ratio fit
PUB_MINR, PUB_MEDR, PUB_MAXR = 0.8446, 0.8677, 0.8842
BOUND_16513 = 15410000     # 104th per-row observed-max gate bound

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def fit_line(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return my - b * mx, b


def sha1_blob(data):
    import hashlib
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def main():
    root = sys.argv[1]
    j = lambda *p: os.path.join(root, *p)
    score_path = None
    if len(sys.argv) > 3 and sys.argv[2] == "--score":
        score_path = sys.argv[3]

    # ---------- [A] sample rebuild + replication of the 105th fit ----------
    seg = {int(r["probe_order"]): r for r in csv.DictReader(open(j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv")))}
    res520 = {int(r["row"]): r for r in csv.DictReader(open(j(R97B, "results-class12643-520-528.csv")))}
    reswr = {int(r["row"]): r for r in csv.DictReader(open(j(WR, "results-class13758-winrows-574-582-585.csv")))}
    third, gate = {}, {}
    for src in (seg, res520, reswr):
        for r, e in src.items():
            third[r] = int(e["third_nodes_pair"])
            gate[r] = int(e["gate_nodes_4of4"])
    rerun = {}
    for line in open(j(R97, "third-30m-reruns-deferred-rows.txt")):
        if line.startswith("third,"):
            f = line.rstrip("\n").split(",")
            rerun[int(f[2])] = int(f[7])
    check(sorted(rerun) == [504, 508, 509, 517, 518], "rerun rows are 504/508/509/517/518")
    for r, v in rerun.items():
        third[r] = v
    third[-1], gate[-1] = 3206199, 2794769   # k18 calibration
    clean = sorted(r for r in gate if third.get(r, 0) < 15000000)
    xs = [math.log(third[r]) for r in clean]
    ys = [gate[r] / third[r] for r in clean]
    a, b = fit_line(xs, ys)
    vals = sorted(ys)
    check(len(vals) == 36, "36 clean pairs")
    check(abs(a - PUB_A) < 0.00005 and abs(b - PUB_B) < 0.000005,
          "ratio fit replicates the 105th's published a/b (got %.4f %+.5f)" % (a, b))
    check(abs(vals[0] - PUB_MINR) < 0.00005 and abs(vals[18] - PUB_MEDR) < 0.00005
          and abs(vals[-1] - PUB_MAXR) < 0.00005,
          "ratio min/median/max replicate the published 0.8446/0.8677/0.8842")
    fit = lambda t: a + b * math.log(t)
    print("[A] sample rebuilt: 36 clean pairs; fit ratio(t) = %.4f %+.5f ln(t) (105th published values replicated)"
          % (a, b))

    # ---------- [B] LOO calibration (new) ----------
    loo = []
    for i in range(len(xs)):
        a2, b2 = fit_line(xs[:i] + xs[i + 1:], ys[:i] + ys[i + 1:])
        loo.append((clean[i], ys[i] - (a2 + b2 * xs[i])))
    absr = sorted(abs(r) for _, r in loo)
    mx_r = absr[-1]
    rms = math.sqrt(sum(r * r for _, r in loo) / len(loo))
    med_r = absr[len(absr) // 2]
    p90 = absr[int(0.9 * len(absr))]
    worst = max(loo, key=lambda t: abs(t[1]))
    print("[B] LOO calibration (new): n=%d  max|resid|=%.4f (row %d)  RMS=%.4f  median=%.4f  p90=%.4f"
          % (len(loo), mx_r, worst[0], rms, med_r, p90))
    held = [(504, 0.8470), (508, 0.8545), (509, 0.8444), (517, 0.8591), (518, 0.8507), (574, 0.8334)]
    inside = all(abs(obs - fit(third[r])) <= mx_r for r, obs in held)
    check(inside, "all six 105th held-out rows lie inside the LOO envelope")
    print("    the 105th's six held-out rows (max |resid| 0.0123) all lie inside the LOO envelope")
    print("    relative node-level envelope: +-%.1f%% (ratio envelope / typical ratio)"
          % (100 * mx_r / 0.86))

    # ---------- [C] escalation decisions under the LOO band (new) ----------
    pm13758 = {int(r["row"]): r for r in csv.DictReader(open(j(PM13758)))}
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(j(PM14103)))}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    loss = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    check(len(bat) == 50 and len(win) == 11 and len(loss) == 40,
          "battery 50 / WIN 11 / LOSS 40 row sets")
    print("[C] 30M-escalation decisions under the LOO band (refines the 105th set):")
    esc = {}
    for r in sorted(pm14103):
        t = int(pm14103[r]["nodes"])
        c = fit(t) * t
        lo, hi = c - mx_r * t, c + mx_r * t
        if c >= 15000000 or lo >= 15000000:
            esc[r] = "30M"
        elif hi >= 15000000:
            esc[r] = "15M-then-30M"
        else:
            esc[r] = "15M"
        if r in (608, 611, 616, 617, 644):
            print("    r%d: conditioned %.2fM  LOO band [%.2fM, %.2fM]  -> %s"
                  % (r, c / 1e6, lo / 1e6, hi / 1e6, esc[r]))
    robust = [r for r in (608, 611, 616, 617, 644) if esc[r] == "30M"]
    borderline = [r for r in (608, 611, 616, 617, 644) if esc[r] == "15M-then-30M"]
    check(robust == [608, 611, 617], "robust 30M set is exactly 608/611/617")
    check(borderline == [616, 644], "borderline set is exactly 616/644")
    print("    robust 30M: %s; borderline (LOO upper band > 15M, point est < 15M): %s"
          % (robust, borderline))
    print("    -> the 105th's ~1.5% margin on 616/644 is INSIDE the model's LOO error bar;")
    print("       an escalation there would not falsify the model.")
    for r in bat:
        t = int(pm13758[r]["third_expansions"])
        esc[r] = "30M" if (fit(t) + mx_r) * t >= 15000000 else "15M"
    check(all(esc[r] == "15M" for r in bat),
          "13758 battery: no row reaches 15M even at the LOO upper band")
    mxrow = max(bat, key=lambda r: int(pm13758[r]["third_expansions"]))
    print("    13758 battery: no row reaches 15M even at the LOO upper band (max r%d %.2fM)"
          % (mxrow, (fit(int(pm13758[mxrow]["third_expansions"])) + mx_r)
             * int(pm13758[mxrow]["third_expansions"]) / 1e6))

    # ---------- [D] frontier/facts integrity + the one duplicate ----------
    fr = [l.rstrip("\n").split(",") for l in open(j(FRONT)) if l.startswith("target,")]
    check(len(fr) == 175, "frontier has 175 rows")
    facts = {int(r["probe_order"]): r for r in csv.DictReader(open(j(FACTS)))}
    check(sorted(facts) == list(range(492, 704)), "facts CSV covers 492-703 without gaps")
    check(all(facts[529 + i]["lo"] == fr[i][3] and facts[529 + i]["hi"] == fr[i][4]
              and facts[529 + i]["legal"] == fr[i][5] for i in range(175)),
          "frontier lines agree with the facts CSV on lo/hi/legal for all 175 rows")
    from collections import Counter
    cls = Counter(f["serving_class"] for f in facts.values())
    check(sorted(cls.values()) == [53, 53, 53, 53] and sorted(cls) ==
          ["12643", "13758", "14103", "16513"], "four serving classes x 53 rows")
    inch = sorted(r for r in facts if facts[r]["in_chain_r528end"] == "1")
    check(inch == list(range(492, 529)), "in-chain rows are exactly 492-528")
    pairs = Counter((f["lo"], f["hi"]) for f in facts.values())
    dups = {k: v for k, v in pairs.items() if v > 1}
    check(list(dups) == [("1189231845321998368", "0")],
          "exactly one duplicate (lo,hi) in 492-703: the 102nd's published 580==628")
    duprows = sorted(r for r in facts if (facts[r]["lo"], facts[r]["hi"]) == ("1189231845321998368", "0"))
    check(duprows == [580, 628], "duplicate rows are 580 and 628")
    check(facts[580]["s5_index"] == facts[628]["s5_index"] == "473519",
          "duplicate s5 index 473519")
    check(facts[580]["serving_class"] == "13758" and facts[628]["serving_class"] == "14103",
          "duplicate serves 13758 and 14103 (cross-class)")
    b580 = open(j(IN580), "rb").read()
    b628 = open(j(IN628), "rb").read()
    check(b580 == b628, "kit inputs r580.input.csv and r628.input.csv are byte-identical")
    check(sha1_blob(b580) == "bfaa04c56257e881179d1fe08bbbcbe27ca2925a",
          "duplicate kit input blob sha bfaa04c5 (102nd-published)")
    check(third.get(580) == 2511005 and int(pm14103[628]["nodes"]) == 2511005,
          "both premeasure entries of position 473519 are node-identical (2,511,005)")
    lo_only = Counter(f["lo"] for f in facts.values())
    n_lo_coll = sum(1 for v in lo_only.values() if v > 1)
    print("[D] integrity: 175 frontier rows == facts CSV; classes 4x53; in-chain = 492-528;")
    print("    one duplicate position: rows 580/628 (s5 473519, 13758+14103, byte-identical inputs,")
    print("    node-identical premeasure 2,511,005) - re-derived independently, matches the 102nd's finding.")
    print("    lo-only collisions: %d lo values (33 extra rows) - row identity requires (lo,hi), not lo"
          % n_lo_coll)

    # ---------- [E] ledger build ----------
    rows_out = []
    # already gate-measured rows
    for r in (574, 582, 585):
        f = facts[r]
        rows_out.append(dict(row=r, cls=f["serving_class"], seg="13758-winrows", s5=f["s5_index"],
                             lo=f["lo"], hi=f["hi"], legal=f["legal"], basis="ALREADY_GATE_MEASURED",
                             verdict="WIN(premeasure)", third=third[r], cond="", pred=gate[r],
                             lo_obs="", hi_obs="", lo_loo="", hi_loo="", p4="",
                             esc="", dup=""))
    # measured-third backlog rows
    for r, pm, fld, vfld, segname in (
            [(r, pm13758, "third_expansions", "result", "13758-battery") for r in bat] +
            [(r, pm14103, "nodes", "verdict", "14103-WIN") for r in win] +
            [(r, pm14103, "nodes", "verdict", "14103-LOSS") for r in loss]):
        f = facts[r]
        t = int(pm[r][fld])
        c = fit(t) * t
        v = pm[r][vfld]
        vname = "WIN" if v == "1" else ("LOSS" if v == "2" else v)
        rows_out.append(dict(row=r, cls=f["serving_class"], seg=segname, s5=f["s5_index"],
                             lo=f["lo"], hi=f["hi"], legal=f["legal"], basis="MEASURED_THIRD",
                             verdict=vname, third=t, cond="%.4f" % fit(t), pred=int(round(c)),
                             lo_obs=int(round(vals[0] * t)), hi_obs=int(round(vals[-1] * t)),
                             lo_loo=int(round(c - mx_r * t)), hi_loo=int(round(c + mx_r * t)),
                             p4=int(round(4 * c)), esc=esc[r],
                             dup="473519==r628" if r == 580 else ("473519==r580" if r == 628 else "")))
    # heuristic rows: 529-544 (12643 transfer), 648/650 (14103 high-legal transfer)
    c12643 = sorted(t for r, t in third.items() if 492 <= r <= 528 and t < 15000000)
    t_med = c12643[len(c12643) // 2]
    hi14103 = sorted(int(pm14103[r]["nodes"]) for r in pm14103 if int(pm14103[r]["legal"]) >= 95)
    t_hl = hi14103[len(hi14103) // 2]
    for r in list(range(529, 545)) + [648, 650]:
        f = facts[r]
        t = t_med if r <= 544 else t_hl
        c = fit(t) * t
        basis = "HEURISTIC_12643_TRANSFER" if r <= 544 else "HEURISTIC_14103_HIGHLEGAL"
        rows_out.append(dict(row=r, cls=f["serving_class"],
                             seg="12643-fresh" if r <= 544 else "14103-fresh",
                             s5=f["s5_index"], lo=f["lo"], hi=f["hi"], legal=f["legal"],
                             basis=basis, verdict="", third="HEURISTIC:%d" % t,
                             cond="%.4f" % fit(t), pred=int(round(c)),
                             lo_obs=int(round(fit(c12643[0]) * c12643[0])),
                             hi_obs=int(round(fit(c12643[-1]) * c12643[-1])),
                             lo_loo=int(round(c - mx_r * t)), hi_loo=int(round(c + mx_r * t)),
                             p4=int(round(4 * c)), esc="", dup=""))
    # bound-only rows 651-703
    for r in range(651, 704):
        f = facts[r]
        rows_out.append(dict(row=r, cls=f["serving_class"], seg="16513-fresh", s5=f["s5_index"],
                             lo=f["lo"], hi=f["hi"], legal=f["legal"], basis="BOUND_ONLY",
                             verdict="", third="", cond="", pred="", lo_obs="", hi_obs="",
                             lo_loo="", hi_loo="", p4="", esc="",
                             dup=""))
    rows_out.sort(key=lambda e: e["row"])
    check(len(rows_out) == 175, "ledger has 175 rows (got %d)" % len(rows_out))
    check(sum(1 for e in rows_out if e["basis"] == "MEASURED_THIRD") == 101,
          "101 measured-third rows (3 + 50 + 11 + 40 = 104 premeasured minus 3 winrows)")
    cols = ["row", "serving_class", "segment", "s5_index", "lo", "hi", "legal", "basis",
            "verdict_premeasure", "third_nodes", "cond_ratio", "pred_gate_nodes_pass",
            "pred_gate_lo_obs", "pred_gate_hi_obs", "pred_gate_lo_loo", "pred_gate_hi_loo",
            "pred_4pass_nodes", "escalate", "duplicate_position"]
    ledger_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output",
                               "prediction-ledger-529-703.csv")
    os.makedirs(os.path.dirname(ledger_path), exist_ok=True)
    with open(ledger_path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(cols)
        for e in rows_out:
            w.writerow([e["row"], e["cls"], e["seg"], e["s5"], e["lo"], e["hi"], e["legal"],
                         e["basis"], e["verdict"], e["third"], e["cond"], e["pred"],
                         e["lo_obs"], e["hi_obs"], e["lo_loo"], e["hi_loo"], e["p4"],
                         e["esc"], e["dup"]])
    print("[E] ledger written: %d rows -> %s" % (len(rows_out), os.path.relpath(ledger_path, root)))

    # ---------- [F] roll-ups + dedup adjustment ----------
    print("[F] backlog roll-ups (gate side, 4 passes; hours at the flat 98,770 nodes/s are")
    print("    host-dependent planning values - node counts are the only robust currency):")
    tot_third = {"13758-battery": sum(int(pm13758[r]["third_expansions"]) for r in bat),
                 "14103-WIN": sum(int(pm14103[r]["nodes"]) for r in win),
                 "14103-LOSS": sum(int(pm14103[r]["nodes"]) for r in loss)}
    check(tot_third["13758-battery"] == 289939989, "13758 battery third sum reproduces 289,939,989")
    check(tot_third["14103-WIN"] == 136446993, "14103 WIN third sum reproduces 136,446,993")
    check(tot_third["14103-LOSS"] == 282001931, "14103 LOSS third sum reproduces 282,001,931")
    grand = 0
    for segname in ("13758-battery", "14103-WIN", "14103-LOSS"):
        sub = [e for e in rows_out if e["seg"] == segname]
        p = sum(e["pred"] for e in sub)
        lo = sum(e["lo_loo"] for e in sub)
        hi = sum(e["hi_loo"] for e in sub)
        grand += p
        print("    %-14s %3d rows: third %d  pred gate/pass %dM  LOO band [%dM, %dM]  4-pass ~%.2f h"
              % (segname, len(sub), tot_third[segname], p // 10**6, lo // 10**6, hi // 10**6,
                 4 * p / GATE_TP / 3600))
    dup_pred = fit(2511005) * 2511005
    print("    dedup: position 473519 (rows 580+628) is counted twice above; one copy is")
    print("      gate/pass ~%d nodes (~%.2fM 4-pass, ~%.4f h) - subtract once for a"
          % (int(round(dup_pred)), 4 * dup_pred / 10**6, 4 * dup_pred / GATE_TP / 3600))
    print("      dedup-adjusted backlog: gate/pass %dM (4-pass %dM, ~%.2f h flat-rate)"
          % ((grand - dup_pred) // 10**6, 4 * (grand - dup_pred) // 10**6,
             4 * (grand - dup_pred) / GATE_TP / 3600))
    print("    fresh rows: 529-544 heuristic (class-12643 transfer, third med %.2fM x16),"
          % (t_med / 1e6))
    print("      648/650 heuristic (14103 legal>=95 transfer, third med %.2fM x2),"
          % (t_hl / 1e6))
    print("      651-703 bound-only (104th per-row observed-max %dM gate/pass)" % (BOUND_16513 // 10**6))

    # ---------- [G] negative controls ----------
    print("[G] negative controls:")
    t2 = int(pm14103[608]["nodes"]) * 101 // 100     # +1% tamper on r608's third
    c2 = fit(t2) * t2
    orig = fit(int(pm14103[608]["nodes"])) * int(pm14103[608]["nodes"])
    check(abs(c2 - orig) > 200000, "tamper control: +1%% on r608 third moves the prediction by >0.2M nodes")
    print("    +1%% tamper on r608's third: prediction %.2fM -> %.2fM (detected)"
          % (orig / 1e6, c2 / 1e6))
    ys_t = list(ys)
    ys_t[0] += 0.05                                   # tamper one sample ratio
    a3, b3 = fit_line(xs, ys_t)
    check(abs(a3 - a) > 0.02, "tamper control: one corrupted sample ratio shifts the fit intercept (got %+.4f)" % (a3 - a))
    print("    one corrupted sample ratio (+0.05): fit a %.4f -> %.4f (shift %+.4f, detected)"
          % (a, a3, a3 - a))

    # ---------- [H] score mode ----------
    if score_path:
        print("[H] scoring %s against the ledger:" % score_path)
        meas = {int(r["row"]): int(r["gate_nodes_4of4"]) for r in csv.DictReader(open(score_path))}
        n_in_loo = n_out_loo = n_in_obs = 0
        for e in rows_out:
            if e["basis"] != "MEASURED_THIRD" or e["row"] not in meas:
                continue
            m = meas[e["row"]]
            dev = (m - e["pred"]) / e["pred"]
            in_loo = e["lo_loo"] <= m <= e["hi_loo"]
            in_obs = e["lo_obs"] <= m <= e["hi_obs"]
            n_in_loo += in_loo
            n_out_loo += not in_loo
            n_in_obs += in_obs
            print("    r%d: measured %d vs pred %d (dev %+.2f%%)  LOO band %s  obs band %s%s"
                  % (e["row"], m, e["pred"], 100 * dev, "IN" if in_loo else "OUT",
                     "IN" if in_obs else "OUT",
                     "  <-- OUT OF LOO BAND (model falsified on this row)" if not in_loo else ""))
        print("    scored %d rows: %d inside / %d outside the LOO band; %d inside the observed band"
              % (n_in_loo + n_out_loo, n_in_loo, n_out_loo, n_in_obs))
    else:
        print("[H] score mode available: --score <csv with row,gate_nodes_4of4>")

    print()
    print("FAILURES: %d%s" % (len(FAIL), ("; " + "; ".join(FAIL)) if FAIL else ""))
    print("nodes/wall_s are df-pn bookkeeping; no verdict is consumed.")
    print("Standard 11x11 empty board: UNKNOWN. All rows adoption-pending.")


if __name__ == "__main__":
    main()
