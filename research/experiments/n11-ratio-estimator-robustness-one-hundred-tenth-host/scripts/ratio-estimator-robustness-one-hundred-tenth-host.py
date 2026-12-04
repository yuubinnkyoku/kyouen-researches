#!/usr/bin/env python3
"""one-hundred-tenth host (audit-only): estimator robustness of the
published ratio model + source closure of the k18 calibration constants.

Host context: 110th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). No measurements; everything below is machine-verified
arithmetic on published bytes only. Standard 11x11 empty board: UNKNOWN.
All rows adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

Session verifications recorded in output/audit-logs.txt (performed before
this analysis): second-host unchanged re-run of the 109th kit (report
byte-identical, md5 a47e763b...), third-host unchanged re-run of the 108th
kit (report md5 629f761c... and addendum md5 76f83610... byte-identical),
both deterministic across two runs.

This script adds four independent layers on the same blob-verified inputs:

  1. K18 SOURCE CLOSURE (new). The 108th and 109th scripts both hardcode
     third[-1]=3206199, gate[-1]=2794769 as "k18 calibration" - the 109th
     verified the r529 hardcoded watch value against its source but left
     the k18 pair implicit. Here both constants are verified against
     their primary sources: the 96th host's calibration-k18.txt (third
     pair 3206199/3206199, node-identical, clean) with the 93rd host's
     copy as an independent second source, and the 97th winrows kit's
     calibration-k18-gate.txt (4/4 passes 2794769 node-exact) with the
     four k18cal.pp*.out raws.
  2. EXACT LEDGER ANCHOR. The 36-clean-pair rebuild (normal-equation OLS,
     a third structural variant after the 106th's centered-sum slope and
     the 109th's Pearson form) reproduces the 106th ledger's prediction
     columns on ALL 101 MEASURED_THIRD rows exactly: pred, lo_obs, hi_obs,
     lo_loo, hi_loo, p4 - 606 cells, 0 mismatches.
  3. ESTIMATOR ROBUSTNESS (new). Theil-Sen (median of 630 pairwise
     slopes), a leave-two-out envelope (630 refits), and a pairs
     bootstrap (random.Random seed 110, 2000 resamples) with percentile
     CIs for the fit parameters, the five escalation-candidate rows
     (608/611/616/617/644), the 13758 battery, and the 16513 battery
     total.
  4. DECISION STABILITY. Under Theil-Sen and the bootstrap CI: do the
     published decisions survive the estimator change? robust-30M
     {608,611,617}, borderline {616,644}, 13758-battery-no-15M, and the
     16513 pre-registration [264M, 414M] with its 414M falsification
     threshold. Plus the same check on the legal-conditioned 12643
     model that scores rows 529-544 (addendum lc anchor exact, TS
     shift vs the lc80 band).
  5. NEGATIVE CONTROLS on this host's own verifiers: a tampered k18 gate
     pass, a tampered ledger third, and a tampered pool median must each
     be caught.

Usage: ratio-estimator-robustness-one-hundred-tenth-host.py <repo_root>
"""
import csv
import math
import random
import re
import sys

R97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = "research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
K18T96 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/calibration-k18.txt"
K18T93 = "research/experiments/n11-class5687-thirdimpl-premeasure-ninety-third-host/output/calibration-k18.txt"
FACTS = R97B + "/worklist-facts-492-703-r528end.csv"
LEDGER = "research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
PUB_ADDENDUM = "research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/output/prediction-addendum-529-703.csv"
K108S = "research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py"
K109S = "research/experiments/n11-class-transfer-holdout-second-host-audit-one-hundred-ninth-host/scripts/independent-recheck-one-hundred-ninth-host.py"

CAP = 15000000
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def ols(x, y):
    """Normal-equation OLS: b = (n*Sxy - Sx*Sy)/(n*Sxx - Sx^2)."""
    n = len(x)
    sx, sy = sum(x), sum(y)
    sxx = sum(v * v for v in x)
    sxy = sum(a * b for a, b in zip(x, y))
    b = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    return (sy - b * sx) / n, b


def q_lin(vals, q):
    s = sorted(vals)
    x = q * (len(s) - 1)
    i = int(x)
    w = x - i
    j = i + 1 if i + 1 < len(s) else i
    return s[i] * (1.0 - w) + s[j] * w


def main():
    root = sys.argv[1]
    j = lambda *p: "/".join([root] + list(p))

    # ---------- [1] k18 source closure ----------
    k18t96 = [l.rstrip("\n").split(",") for l in open(j(K18T96)) if l.startswith("third,")]
    k18t93 = [l.rstrip("\n").split(",") for l in open(j(K18T93)) if l.startswith("third,")]
    check(len(k18t96) == 2 and all(int(f[6]) == 3206199 for f in k18t96),
          "96th calibration-k18.txt: third pair 3206199/3206199 (got %s)"
          % [f[6] for f in k18t96])
    check(k18t96[0][6] == k18t96[1][6] and k18t96[0][11] == "clean" and k18t96[1][11] == "clean",
          "96th k18 third pair node-identical and clean")
    check(len(k18t93) == 2 and all(int(f[6]) == 3206199 for f in k18t93),
          "93rd calibration-k18.txt agrees on 3206199 (independent second source)")
    check(k18t96[0][9] == k18t96[1][9] and k18t96[0][10] == k18t96[1][10],
          "k18 third key stable across the pair")
    k18g = [l.rstrip("\n").split(",") for l in open(j(WR, "calibration-k18-gate.txt"))
            if l.startswith("replay,")]
    check(len(k18g) == 4 and all(int(f[7]) == 2794769 for f in k18g),
          "97th calibration-k18-gate.txt: 4/4 passes 2794769 node-exact (got %s)"
          % [f[7] for f in k18g])
    pp = []
    for i in (1, 2, 3, 4):
        rows = [l.rstrip("\n").split(",") for l in open(j(WR, "k18cal.pp%d.out" % i))
                if l.startswith("replay,")]
        check(len(rows) == 1 and int(rows[0][7]) == 2794769,
              "k18cal.pp%d.out raw agrees on 2794769" % i)
        pp.append(int(rows[0][7]) if rows else None)
    check(pp == [2794769] * 4, "all four k18cal raws are 2794769")
    for name, path in (("108th", K108S), ("109th", K109S)):
        src = open(j(path)).read()
        m = re.search(r"third\[-1\], gate\[-1\] = (\d+), (\d+)", src)
        check(m is not None and int(m.group(1)) == 3206199 and int(m.group(2)) == 2794769,
              "%s script's hardcoded k18 pair == the source-verified 3206199/2794769" % name)
    print("[1] k18 source closure: third 3206199 pair node-identical clean (96th,")
    print("    second source 93rd agrees); gate 2794769 4/4 node-exact (raws agree);")
    print("    the 108th/109th hardcoded pair matches both sources")

    # ---------- [2] rebuild + exact ledger anchor ----------
    third, gate = {}, {}
    for src, rk in ((j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv"), "probe_order"),
                    (j(R97B, "results-class12643-520-528.csv"), "row"),
                    (j(WR, "results-class13758-winrows-574-582-585.csv"), "row")):
        for r in csv.DictReader(open(src)):
            k = int(r[rk])
            third[k] = int(r["third_nodes_pair"])
            gate[k] = int(r["gate_nodes_4of4"])
    for line in open(j(R97, "third-30m-reruns-deferred-rows.txt")):
        f = line.rstrip("\n").split(",")
        if f[0] == "third":
            third[int(f[2])] = int(f[7])
    third[-1], gate[-1] = 3206199, 2794769  # now source-verified, see [1]
    clean = sorted(k for k in gate if third[k] < CAP)
    check(len(clean) == 36, "36 clean pairs (got %d)" % len(clean))
    xs = [math.log(third[k]) for k in clean]
    ys = [gate[k] / third[k] for k in clean]
    a, b = ols(xs, ys)
    check(abs(a - 1.1229) < 0.00005 and abs(b + 0.01657) < 0.000005,
          "normal-equation OLS replicates a=1.1229 b=-0.01657 (got %.4f %+.5f)" % (a, b))
    loo = []
    for i in range(len(xs)):
        a2, b2 = ols(xs[:i] + xs[i + 1:], ys[:i] + ys[i + 1:])
        loo.append(ys[i] - (a2 + b2 * xs[i]))
    mx_r = max(abs(r) for r in loo)
    check(abs(mx_r - 0.0191) < 0.00005, "LOO envelope 0.0191 (got %.4f)" % mx_r)
    fit = lambda t: a + b * math.log(t)
    vals = sorted(ys)

    pm13758 = {int(r["row"]): r for r in csv.DictReader(open(j(PM13758)))}
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(j(R97, "premeasure-14103-598-649-ninetysixth-host.csv")))}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    loss = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    check(len(bat) == 50 and len(win) == 11 and len(loss) == 40,
          "battery 50 / WIN 11 / LOSS 40 row sets")
    led = {int(r["row"]): r for r in csv.DictReader(open(j(LEDGER)))}
    mt = sorted(k for k in led if led[k]["basis"] == "MEASURED_THIRD")
    check(len(mt) == 101, "ledger MEASURED_THIRD = 101")
    D = {}
    for k in range(492, 529):
        D[k] = third[k]
    for r, e in pm13758.items():
        D[r] = int(e["third_expansions"])
    for r, e in pm14103.items():
        D[r] = int(e["nodes"])
    check(len(D) == 141, "141-row primary dataset (got %d)" % len(D))
    cell_bad = 0
    for k in mt:
        t = D[k]
        c = fit(t) * t
        e = led[k]
        mine = (int(round(c)), int(round(vals[0] * t)), int(round(vals[-1] * t)),
                int(round(c - mx_r * t)), int(round(c + mx_r * t)), int(round(4 * c)))
        pub = (int(e["pred_gate_nodes_pass"]), int(e["pred_gate_lo_obs"]),
               int(e["pred_gate_hi_obs"]), int(e["pred_gate_lo_loo"]),
               int(e["pred_gate_hi_loo"]), int(e["pred_4pass_nodes"]))
        if mine != pub:
            cell_bad += 1
            FAIL.append("ledger anchor row %d: %s vs %s" % (k, mine, pub))
    check(cell_bad == 0, "ledger anchor: 101 rows x 6 prediction cells exact (bad %d)" % cell_bad)
    print("[2] rebuild: 36 clean pairs, normal-equation OLS %.4f %+.5f, LOO env %.4f;"
          % (a, b, mx_r))
    print("    ledger anchor: 101 MEASURED_THIRD rows x 6 prediction cells, 0 mismatches")

    # ---------- [3] Theil-Sen + leave-two-out envelope ----------
    slopes = []
    for i in range(len(xs)):
        for j2 in range(i + 1, len(xs)):
            slopes.append((ys[j2] - ys[i]) / (xs[j2] - xs[i]))
    slopes.sort()
    b_ts = (slopes[314] + slopes[315]) / 2.0
    ints = sorted(y - b_ts * x for x, y in zip(xs, ys))
    a_ts = (ints[17] + ints[18]) / 2.0
    fit_ts = lambda t: a_ts + b_ts * math.log(t)
    lto = 0.0
    for i in range(len(xs)):
        for j2 in range(i + 1, len(xs)):
            restx = [xs[k] for k in range(len(xs)) if k != i and k != j2]
            resty = [ys[k] for k in range(len(xs)) if k != i and k != j2]
            a3, b3 = ols(restx, resty)
            lto = max(lto, abs(ys[i] - (a3 + b3 * xs[i])), abs(ys[j2] - (a3 + b3 * xs[j2])))
    check(lto < 2 * mx_r, "leave-two-out envelope sane (< 2x LOO; got %.4f vs %.4f)" % (lto, mx_r))
    print("[3] Theil-Sen: a=%.4f b=%+.5f (OLS %.4f %+.5f); leave-two-out envelope %.4f"
          % (a_ts, b_ts, a, b, lto))

    # ---------- [4] pairs bootstrap ----------
    rng = random.Random(110)
    trials = 2000
    bs_a, bs_b = [], []
    bs_pred = {k: [] for k in (608, 611, 616, 617, 644)}
    bs_batmax, bs_tot = [], []
    pool = sorted(D.values())
    for _ in range(trials):
        idx = [rng.randrange(36) for _ in range(36)]
        bx = [xs[i] for i in idx]
        by = [ys[i] for i in idx]
        ab, bb = ols(bx, by)
        bs_a.append(ab)
        bs_b.append(bb)
        for k in bs_pred:
            t = D[k]
            bs_pred[k].append((ab + bb * math.log(t)) * t)
        bs_batmax.append(max((ab + bb * math.log(int(pm13758[r]["third_expansions"])))
                             * int(pm13758[r]["third_expansions"]) for r in bat))
        bs_tot.append(53 * sum((ab + bb * math.log(t)) * t for t in pool) / len(pool))
    ci = lambda v, q: q_lin(v, q)
    a_lo, a_hi = ci(bs_a, 0.05), ci(bs_a, 0.95)
    b_lo, b_hi = ci(bs_b, 0.05), ci(bs_b, 0.95)
    check(a_lo <= a_ts <= a_hi and b_lo <= b_ts <= b_hi,
          "Theil-Sen (a,b) lies inside the bootstrap CI of the OLS fit")
    check(a_lo <= a <= a_hi and b_lo <= b <= b_hi,
          "OLS point lies inside its own bootstrap CI")
    print("[4] pairs bootstrap (seed 110, %d trials): a in [%.4f, %.4f], b in [%+.5f, %+.5f];"
          % (trials, a_lo, a_hi, b_lo, b_hi))
    print("    Theil-Sen inside the CI (estimator choice is not a hidden systematic)")

    # ---------- [5] decision stability ----------
    # Two distinct uncertainty bands are kept separate on purpose:
    #   - the LOO residual envelope (mx_r, ratio-level +-0.0191) is the
    #     PREDICTION band for a new row (includes row-level noise);
    #   - the pairs bootstrap CI is the FIT-parameter uncertainty only
    #     (the mean function), which is much narrower and must not be
    #     used alone for escalation decisions.
    print("[5] decision stability under the estimator change:")
    for k in (608, 611, 617):
        t = D[k]
        p_ols, p_ts = fit(t) * t, fit_ts(t) * t
        q05 = ci(bs_pred[k], 0.05)
        stable = p_ts > CAP and (p_ts - mx_r * t) > CAP and q05 > CAP
        print("    r%d: OLS %.2fM TS %.2fM TS-LOO-lo %.2fM boot q05 %.2fM -> robust 30M %s"
              % (k, p_ols / 1e6, p_ts / 1e6, (p_ts - mx_r * t) / 1e6, q05 / 1e6,
                 "STABLE" if stable else "UNSTABLE"))
        check(stable, "r%d stays robustly above 15M under TS point, TS LOO lower, and bootstrap q05" % k)
    for k in (616, 644):
        t = D[k]
        p_ols, p_ts = fit(t) * t, fit_ts(t) * t
        q95 = ci(bs_pred[k], 0.95)
        same = (p_ols < CAP) == (p_ts < CAP)
        borderline = same and (p_ts + mx_r * t) > CAP
        print("    r%d: OLS %.2fM TS %.2fM TS-LOO-hi %.2fM boot-fit q95 %.2fM -> borderline %s"
              % (k, p_ols / 1e6, p_ts / 1e6, (p_ts + mx_r * t) / 1e6, q95 / 1e6,
                 "RETAINED (point<15M, LOO-hi>15M)" if borderline else "CHANGED"))
        check(same, "r%d stays on the same side of 15M under TS" % k)
        check(borderline, "r%d borderline status retained under the TS LOO band" % k)
        check(q95 < CAP,
              "r%d bootstrap fit-CI q95 is below 15M: the borderline flag is driven by"
              " the residual envelope, not by fit uncertainty (recorded)" % k)
    bat_max_ols = max(fit(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_max_ts = max(fit_ts(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_hi_ts = max(fit_ts(int(pm13758[r]["third_expansions"])) * int(pm13758[r]["third_expansions"])
                    + mx_r * int(pm13758[r]["third_expansions"]) for r in bat)
    bat_q95 = ci(bs_batmax, 0.95)
    check(bat_max_ts < CAP and bat_hi_ts < CAP and bat_q95 < CAP,
          "13758 battery: no row reaches 15M under TS point (max %.2fM), TS LOO upper"
          " (%.2fM), or bootstrap q95 (%.2fM)"
          % (bat_max_ts / 1e6, bat_hi_ts / 1e6, bat_q95 / 1e6))
    print("    13758 battery (50 LOSS rows): OLS max %.2fM, TS max %.2fM, TS LOO-hi %.2fM,"
          " boot q95 %.2fM" % (bat_max_ols / 1e6, bat_max_ts / 1e6, bat_hi_ts / 1e6, bat_q95 / 1e6))
    tot_ols = 53 * sum(fit(t) * t for t in pool) / len(pool)
    tot_ts = 53 * sum(fit_ts(t) * t for t in pool) / len(pool)
    tot_lo, tot_hi = ci(bs_tot, 0.05), ci(bs_tot, 0.95)
    check(264e6 <= tot_ts <= 414e6 and 264e6 <= tot_lo and tot_hi <= 414e6,
          "16513 battery total: TS %.0fM and bootstrap [%.0fM, %.0fM] inside the"
          " pre-registered [264M, 414M]" % (tot_ts / 1e6, tot_lo / 1e6, tot_hi / 1e6))
    check(abs(tot_ts - tot_ols) / tot_ols < 0.01,
          "TS battery total within 1%% of OLS (got %.2f%%)"
          % (100 * abs(tot_ts - tot_ols) / tot_ols))
    print("    16513 battery total: OLS %.0fM, TS %.0fM, bootstrap fit-CI [%.0fM, %.0fM]"
          " vs pre-registered [264M, 414M], falsification at 414M"
          % (tot_ols / 1e6, tot_ts / 1e6, tot_lo / 1e6, tot_hi / 1e6))
    print("    (the bootstrap fit-CI is parameter uncertainty only; the dominant")
    print("     uncertainty remains the class-transfer systematic already covered")
    print("     by the pre-registered band)")

    # ---------- [5b] legal-conditioned model robustness (529-544 scoring) ----------
    # The addendum's secondary band for rows 529-544 is the 12643-internal
    # legal-conditioned fit ln(third) ~ legal with the lc80 log-resid band.
    # The next measurement host will score 529-544 against it, so its
    # estimator robustness is checked here the same way.
    facts = {int(r["probe_order"]): r for r in csv.DictReader(open(j(FACTS)))}
    add = {int(r["row"]): r for r in csv.DictReader(open(j(PUB_ADDENDUM)))}
    ks12643 = sorted(k for k in third if 492 <= k <= 528)
    check(len(ks12643) == 37, "12643 class history = 37 rows")
    lg = [int(facts[k]["legal"]) for k in ks12643]
    lt = [math.log(third[k]) for k in ks12643]
    aa, bb = ols(lg, lt)
    lres = []
    for i in range(len(lg)):
        a2, b2 = ols(lg[:i] + lg[i + 1:], lt[:i] + lt[i + 1:])
        lres.append(abs(lt[i] - (a2 + b2 * lg[i])))
    lres.sort()
    lc80 = lres[int(0.8 * len(lres))]
    check(abs(lc80 - 0.849) < 0.0005, "lc80 replicates 0.849 (got %.3f)" % lc80)
    lc_bad = 0
    for k in range(529, 545):
        L = int(facts[k]["legal"])
        if int(add[k]["pred_third_point_lc"]) != int(round(math.exp(aa + bb * L))):
            lc_bad += 1
            FAIL.append("addendum lc anchor row %d" % k)
    check(lc_bad == 0, "addendum lc anchor: 16 rows exact (bad %d)" % lc_bad)
    sl2 = []
    for i in range(len(lg)):
        for j2 in range(i + 1, len(lg)):
            if lg[j2] != lg[i]:
                sl2.append((lt[j2] - lt[i]) / (lg[j2] - lg[i]))
    sl2.sort()
    b_tl = (sl2[len(sl2) // 2 - 1] + sl2[len(sl2) // 2]) / 2.0
    ints2 = sorted(y - b_tl * x for x, y in zip(lg, lt))
    a_tl = (ints2[len(ints2) // 2 - 1] + ints2[len(ints2) // 2]) / 2.0
    mx_shift = 0.0
    for k in range(529, 545):
        L = int(facts[k]["legal"])
        shift = abs((a_tl + b_tl * L) - (aa + bb * L))
        mx_shift = max(mx_shift, shift)
    check(mx_shift <= 0.25 * lc80,
          "legal-model TS shift %.3f <= 25%% of the lc80 band %.3f" % (mx_shift, lc80))
    print("[5b] legal-conditioned model (529-544 scoring secondary): OLS a=%.4f b=%.5f,"
          " lc80 %.3f;" % (aa, bb, lc80))
    print("    addendum lc anchor: 16 rows exact; Theil-Sen (638 of 666 pairs usable,"
          " same-legal pairs skipped) a=%.4f b=%.5f;" % (a_tl, b_tl))
    print("    max TS-vs-OLS lc shift %.3f in log space = %.0f%% of the lc80 band"
          " -> the scoring band absorbs the estimator systematic"
          % (mx_shift, 100 * mx_shift / lc80))

    # ---------- [6] negative controls ----------
    g_tam = [l.rstrip("\n").split(",") for l in open(j(WR, "calibration-k18-gate.txt"))
             if l.startswith("replay,")]
    g_tam[0][7] = "2994769"
    fired = any(int(f[7]) != 2794769 for f in g_tam) and not all(int(f[7]) == 2794769 for f in g_tam)
    check(fired, "control A: tampered k18 gate pass caught by the 4/4 node-exact verifier")
    t_tam = dict(D)
    t_tam[608] += 7
    c_tam = fit(t_tam[608]) * t_tam[608]
    fired = int(round(c_tam)) != int(led[608]["pred_gate_nodes_pass"])
    check(fired, "control B: tampered r608 third caught by the ledger anchor")
    pool_tam = sorted(D.values())
    med = q_lin(pool_tam, 0.5)
    check(med in pool_tam, "control C setup: the pool median is an exact element")
    pool_tam[pool_tam.index(med)] *= 3
    tot_tam = 53 * sum(fit(t) * t for t in pool_tam) / len(pool_tam)
    check(not (tot_lo <= tot_tam <= tot_hi),
          "control C: tampered pool median moves the battery total (%.0fM) outside"
          " the bootstrap CI [%.0fM, %.0fM]" % (tot_tam / 1e6, tot_lo / 1e6, tot_hi / 1e6))
    print("[6] negative controls A (k18 gate pass), B (ledger third), C (pool median):")
    print("    all fire on this host's own verifiers")

    # ---------- result ----------
    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for x in FAIL:
            print("  FAIL: %s" % x)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The robustness results above qualify")
    print("the published planning predictions only; they are not evidence about any")
    print("verdict.")


if __name__ == "__main__":
    main()
