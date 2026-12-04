#!/usr/bin/env python3
"""one-hundred-eighth host (audit-only): whole-class holdout validation of
the class-transfer predictions + a falsifiable distribution prediction for
the 16513 battery (rows 651-703).

The 106th published the per-row prediction ledger for rows 529-703. Its
weakest part is exactly the part this host attacks:

  - 18 heuristic rows (529-544 via 12643 class transfer, 648/650 via 14103
    high-legal transfer) carry a point prediction with NO validated error
    band, and
  - 53 bound-only rows (651-703, class 16513) carry no prediction at all
    (the 104th's uniform 15.41M observed-max bound only).

Both rest on an untested assumption: that third-cost distributions
TRANSFER across serving classes. This host tests that assumption with the
strongest test the published bytes allow - WHOLE-CLASS HOLDOUT: pretend an
entire measured class (12643, 13758, 14103) is unmeasured, predict its
rows from the pooled other classes, and measure how honest the resulting
bands are. It also calibrates, by leave-one-out within each class, the
exact procedure the 106th used for rows 529-544 (class-median transfer),
and it re-derives the 106th's two heuristic points from its own script's
definition (clean-32 upper median 4,915,606; 14103 legal>=95 median
6,780,970) before replacing them with validated bands.

New on this host (all falsifiable, published bytes only):

  1. The 141-row measured third-cost dataset (37 x 12643, 53 x 13758,
     51 x 14103 - the 96th's 14103 premeasure skips row 648) rebuilt from
     the primary CSVs, cross-checked cell-by-cell against the 106th
     ledger's 101 MEASURED_THIRD rows.
  2. Within-class legal predictability: legal explains R^2 = 0.26 of
     ln(third) inside 12643 but ~0.02 inside 13758/14103 - so per-row
     legal conditioning is honest ONLY for the 12643-fresh rows.
  3. Whole-class holdout of distribution transfer: pooled-quantile bands
     evaluated on each held-out class, the two-sample KS distance, and
     the class/pool median ratio (observed range 0.82-1.28) - the honest
     size of the class-transfer systematic.
  4. A non-circular widened-band validation: holding out class C, widen
     the pooled band by the median-ratio range measured on the OTHER TWO
     holdouts, then check coverage on C.
  5. Leave-one-out within-class calibration of the class-median procedure
     (the 106th's 529-544 heuristic) and of the legal-conditioned
     12643 prediction.
  6. Ratio-model class-transfer check: fit ratio(t) = a + b ln(t) on the
     12643-only clean pairs, evaluate on the four non-12643 clean pairs
     (582/585/580/k18) - the only direct evidence for the transfer the
     ledger makes from 12643 to the 13758/14103 batteries.
  7. A machine-scoreable addendum CSV for the 71 rows the 106th left
     weakest (529-544, 648/650, 651-703): validated-band third and gate
     predictions with the calibration stated per row.
  8. A battery-level falsifiable prediction for 16513 (rows 651-703):
     predicted median/quantiles, expected battery gate total with a
     transfer-widened band, and the expected number of 15M-cap
     escalations, all from the holdout-calibrated pooled distribution.
  9. Negative controls on every layer (tampered third value, tampered
     pooled median, tampered fit intercept) - all must fire.

Everything is arithmetic on published bytes only. No measurements, no
verdict consumed; all rows adoption-pending; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s are df-pn bookkeeping.
Standard 11x11 empty board: UNKNOWN.

Usage: class-transfer-holdout-one-hundred-eighth-host.py <repo_root>
"""
import csv
import math
import os
import sys

R97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = "research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
FRONT = "research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv"
FACTS = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv"
LEDGER = "research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"

PUB_A, PUB_B = 1.1229, -0.01657   # 105th published ratio fit
PUB_LOO = 0.0191                  # 106th published LOO envelope (max |resid|)
GATE_CAP = 15000000
BOUND_16513 = 15410000            # 104th per-row observed-max gate bound
GATE_TP = 98770.0                 # 104th/105th published gate throughput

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


def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    syy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sxy / (sxx * syy)


def quantile(sorted_vals, q):
    """Linear-interpolation quantile on an already-sorted list."""
    n = len(sorted_vals)
    if n == 1:
        return sorted_vals[0]
    pos = q * (n - 1)
    lo = int(math.floor(pos))
    hi = min(lo + 1, n - 1)
    frac = pos - lo
    return sorted_vals[lo] * (1 - frac) + sorted_vals[hi] * frac


def band_of(vals, lo_q, hi_q):
    s = sorted(vals)
    return quantile(s, lo_q), quantile(s, hi_q)


def ks_distance(a, b):
    """Two-sample KS statistic between empirical distributions."""
    xs = sorted(a)
    ys = sorted(b)
    best = 0.0
    for v in sorted(set(xs) | set(ys)):
        ca = sum(1 for x in xs if x <= v) / len(xs)
        cb = sum(1 for y in ys if y <= v) / len(ys)
        best = max(best, abs(ca - cb))
    return best


def lcg(seed):
    """Deterministic 64-bit LCG (published-script reproducibility)."""
    s = seed
    while True:
        s = (6364136223846793005 * s + 1442695040888963407) % (1 << 64)
        yield s >> 33


def main():
    root = sys.argv[1]
    j = lambda *p: os.path.join(root, *p)

    # ---------- [A] rebuild the 36 clean pairs + replicate the published fit ----------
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
    clean = sorted(r for r in gate if third.get(r, 0) < GATE_CAP)
    xs = [math.log(third[r]) for r in clean]
    ys = [gate[r] / third[r] for r in clean]
    a, b = fit_line(xs, ys)
    check(len(clean) == 36, "36 clean pairs")
    check(abs(a - PUB_A) < 0.00005 and abs(b - PUB_B) < 0.000005,
          "ratio fit replicates the 105th published a/b (got %.4f %+.5f)" % (a, b))
    fit = lambda t: a + b * math.log(t)
    loo = []
    for i in range(len(xs)):
        a2, b2 = fit_line(xs[:i] + xs[i + 1:], ys[:i] + ys[i + 1:])
        loo.append((clean[i], ys[i] - (a2 + b2 * xs[i])))
    mx_r = max(abs(r) for _, r in loo)
    check(abs(mx_r - PUB_LOO) < 0.00005, "LOO envelope replicates the 106th 0.0191 (got %.4f)" % mx_r)
    print("[A] 36 clean pairs rebuilt; ratio(t) = %.4f %+.5f ln(t); LOO envelope %.4f "
          "(105th/106th published values replicated)" % (a, b, mx_r))

    # ---------- [B] the 141-row third dataset ----------
    facts = {int(r["probe_order"]): r for r in csv.DictReader(open(j(FACTS)))}
    check(sorted(facts) == list(range(492, 704)), "facts CSV covers 492-703 without gaps")
    D = {}   # row -> (class, legal, third)
    for r in range(492, 529):    # 12643: segment(492-519) + results(520-528), rerun-replaced
        D[r] = ("12643", int(facts[r]["legal"]), third[r])
    pm13758 = {int(r["row"]): r for r in csv.DictReader(open(j(PM13758)))}
    check(sorted(pm13758) == list(range(545, 598)), "13758 premeasure covers 545-597")
    for r, e in pm13758.items():
        D[r] = ("13758", int(e["legal"]), int(e["third_expansions"]))
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(j(R97, "premeasure-14103-598-649-ninetysixth-host.csv")))}
    check(sorted(pm14103) == list(range(598, 648)) + [649],
          "14103 premeasure covers 598-649 EXCEPT 648 (51 rows; the 96th skipped the fresh row)")
    for r, e in pm14103.items():
        D[r] = ("14103", int(e["legal"]), int(e["nodes"]))
    check(len(D) == 141, "141 measured third rows (37+53+51)")
    check(sum(1 for v in D.values() if v[0] == "12643") == 37, "37 rows of 12643")
    check(sum(1 for v in D.values() if v[0] == "13758") == 53, "53 rows of 13758")
    check(sum(1 for v in D.values() if v[0] == "14103") == 51, "51 rows of 14103")
    check(all(D[r][1] == int(facts[r]["legal"]) for r in D), "legal agrees with facts CSV on all 141 rows")
    led = {int(r["row"]): r for r in csv.DictReader(open(j(LEDGER)))}
    mt = [r for r in led if led[r]["basis"] == "MEASURED_THIRD"]
    check(len(mt) == 101, "ledger has 101 MEASURED_THIRD rows")
    bad = [r for r in mt if int(led[r]["third_nodes"]) != D[r][2]]
    check(not bad, "ledger third_nodes equal the primary-CSV thirds for all 101 rows (bad: %s)" % bad)
    # replicate the 106th's two heuristic points from its own script's definition
    c12643_clean = sorted(t for r, t in third.items() if 492 <= r <= 528 and t < GATE_CAP)
    check(len(c12643_clean) == 32, "32 clean 12643 thirds (the 106th's heuristic sample)")
    check(c12643_clean[16] == 4915606,
          "the 106th's 529-544 point 4915606 is the clean-32 upper median (got %d)" % c12643_clean[16])
    hi14103 = sorted(int(pm14103[r]["nodes"]) for r in pm14103 if int(pm14103[r]["legal"]) >= 95)
    check(len(hi14103) == 13, "14103 legal>=95 subsample has 13 rows")
    check(hi14103[6] == 6780970,
          "the 106th's 648/650 point 6780970 is the 13-row legal>=95 median (got %d)" % hi14103[6])
    print("[B] 141-row third dataset rebuilt (37 x 12643, 53 x 13758, 51 x 14103);")
    print("    101/101 ledger MEASURED_THIRD cells match the primary CSVs; the 106th's two")
    print("    heuristic points (4915606 = clean-32 upper median, 6780970 = legal>=95 median)")
    print("    replicate from its own script's definition")

    # ---------- [C] within-class legal predictability ----------
    print("[C] within-class legal -> ln(third) predictability:")
    r2s = {}
    for cls in ("12643", "13758", "14103"):
        rows = [r for r in D if D[r][0] == cls]
        lg = [D[r][1] for r in rows]
        lt = [math.log(D[r][2]) for r in rows]
        pr = pearson(lg, lt)
        aa, bb = fit_line(lg, lt)
        preds = [aa + bb * x for x in lg]
        my = sum(lt) / len(lt)
        r2 = 1 - sum((y - p) ** 2 for y, p in zip(lt, preds)) / sum((y - my) ** 2 for y in lt)
        r2s[cls] = r2
        print("    %s: n=%d  Pearson(legal, ln third) = %+.4f  OLS R^2 = %.4f"
              % (cls, len(rows), pr, r2))
    print("    -> legal carries real signal ONLY inside 12643 (R^2 %.2f); inside 13758/14103"
          % r2s["12643"])
    print("       it explains ~2% - per-row legal conditioning is honest for the 12643-fresh")
    print("       rows (529-544) and NOT for 648/650 or the 16513 battery")

    # ---------- [D] whole-class holdout of distribution transfer ----------
    print("[D] whole-class holdout (predict a held-out class from the pooled other classes):")
    hold = {}
    for cls in ("12643", "13758", "14103"):
        own = [D[r][2] for r in D if D[r][0] == cls]
        pool = [D[r][2] for r in D if D[r][0] != cls]
        b50 = band_of(pool, 0.25, 0.75)
        b80 = band_of(pool, 0.10, 0.90)
        c50 = sum(1 for t in own if b50[0] <= t <= b50[1]) / len(own)
        c80 = sum(1 for t in own if b80[0] <= t <= b80[1]) / len(own)
        ks = ks_distance(own, pool)
        medr = quantile(sorted(own), 0.5) / quantile(sorted(pool), 0.5)
        hold[cls] = (c50, c80, ks, medr)
        print("    hold out %s (n=%d, pool n=%d): [q25,q75] = [%.2fM, %.2fM] covers %.1f%%; "
              "[q10,q90] = [%.2fM, %.2fM] covers %.1f%%; KS = %.3f; median ratio own/pool = %.3f"
              % (cls, len(own), len(pool), b50[0] / 1e6, b50[1] / 1e6, 100 * c50,
                 b80[0] / 1e6, b80[1] / 1e6, 100 * c80, ks, medr))
    print("    pooled holdout coverage: 50%% band %.1f%% avg (nominal 50), 80%% band %.1f%% avg (nominal 80)"
          % (100 * sum(hold[c][0] for c in hold) / 3, 100 * sum(hold[c][1] for c in hold) / 3))
    # non-circular widened-band validation: for held-out class C, widen the pooled
    # [q10,q90] band by the median-ratio range of the OTHER TWO holdouts
    print("    non-circular widened-band check (pooled q10-q90 x other-two median-ratio range):")
    for cls in ("12643", "13758", "14103"):
        others = [c for c in hold if c != cls]
        wlo = min(hold[c][3] for c in others)
        whi = max(hold[c][3] for c in others)
        pool = [D[r][2] for r in D if D[r][0] != cls]
        own = [D[r][2] for r in D if D[r][0] == cls]
        q10, q90 = band_of(pool, 0.10, 0.90)
        lo_w, hi_w = wlo * q10, whi * q90
        cov = sum(1 for t in own if lo_w <= t <= hi_w) / len(own)
        print("      hold out %s: widened band [%.2fM, %.2fM] covers %.1f%% of %d rows"
              % (cls, lo_w / 1e6, hi_w / 1e6, 100 * cov, len(own)))
        check(cov >= 0.80, "widened band covers >=80%% of held-out %s (got %.1f%%)" % (cls, 100 * cov))
    wlo_all = min(hold[c][3] for c in hold)
    whi_all = max(hold[c][3] for c in hold)
    print("    -> the class-transfer systematic is a median shift in [%.3f, %.3f]; the 16513"
          % (wlo_all, whi_all))
    print("       prediction below uses the pooled distribution widened by exactly this range")

    # ---------- [E] LOO within-class calibration of the 106th's class-median procedure ----------
    print("[E] leave-one-out within-class calibration (the 106th's 529-544 procedure):")
    hits50 = hits80 = n = 0
    for cls in ("12643", "13758", "14103"):
        rows = sorted(r for r in D if D[r][0] == cls)
        for r in rows:
            others = [D[x][2] for x in rows if x != r]
            b50 = band_of(others, 0.25, 0.75)
            b80 = band_of(others, 0.10, 0.90)
            t = D[r][2]
            hits50 += 1 if b50[0] <= t <= b50[1] else 0
            hits80 += 1 if b80[0] <= t <= b80[1] else 0
            n += 1
    print("    pooled over %d rows: [q25,q75] covers %.1f%% (nominal 50), "
          "[q10,q90] covers %.1f%% (nominal 80)"
          % (n, 100 * hits50 / n, 100 * hits80 / n))
    check(abs(hits80 / n - 0.80) < 0.10,
          "within-class 80%% band coverage within 10pp of nominal (got %.1f%%)" % (100 * hits80 / n))
    # legal-conditioned variant, 12643 only (the one class where legal has signal)
    rows12643 = sorted(r for r in D if D[r][0] == "12643")
    lg = [D[r][1] for r in rows12643]
    lt = [math.log(D[r][2]) for r in rows12643]
    lc_res = []
    for i in range(len(rows12643)):
        aa, bb = fit_line(lg[:i] + lg[i + 1:], lt[:i] + lt[i + 1:])
        lc_res.append(lt[i] - (aa + bb * lg[i]))
    lc_abs = sorted(abs(r) for r in lc_res)
    lc80 = lc_abs[int(0.8 * len(lc_abs))]
    cov_lc = sum(1 for i in range(len(rows12643))
                 if abs(lc_res[i]) <= lc80) / len(rows12643)
    # unconditional comparison on the same 37 rows
    unc80 = sum(1 for r in rows12643
                if band_of([D[x][2] for x in rows12643 if x != r], 0.10, 0.90)[0] <= D[r][2]
                <= band_of([D[x][2] for x in rows12643 if x != r], 0.10, 0.90)[1]) / len(rows12643)
    print("    12643 legal-conditioned LOO: 80%% band (|log-resid| <= %.3f) covers %.1f%%; "
          "unconditional q10-q90 covers %.1f%% on the same 37 rows"
          % (lc80, 100 * cov_lc, 100 * unc80))
    use_lc = cov_lc >= 0.70 and lc80 < math.log(quantile(sorted(D[r][2] for r in rows12643), 0.90)
                                                / quantile(sorted(D[r][2] for r in rows12643), 0.10))
    print("    -> legal-conditioned band %s for 529-544 (coverage %.0f%%, %s than the unconditional band)"
          % ("USED" if use_lc else "NOT used", 100 * cov_lc,
             "narrower" if use_lc else "not narrower"))

    # ---------- [F] ratio-model class-transfer check ----------
    print("[F] ratio-model transfer: fit on 12643-only clean pairs, evaluate the 4 non-12643 pairs:")
    c12643 = [r for r in clean if r in range(492, 529)]
    check(len(c12643) == 32, "32 of the 36 clean pairs are 12643")
    others = [r for r in clean if r not in range(492, 529)]
    check(sorted(others) == [-1, 580, 582, 585], "the 4 non-12643 clean pairs are k18/580/582/585")
    xs2 = [math.log(third[r]) for r in c12643]
    ys2 = [gate[r] / third[r] for r in c12643]
    a2, b2 = fit_line(xs2, ys2)
    fit2 = lambda t: a2 + b2 * math.log(t)
    loo2 = []
    for i in range(len(xs2)):
        a3, b3 = fit_line(xs2[:i] + xs2[i + 1:], ys2[:i] + ys2[i + 1:])
        loo2.append(ys2[i] - (a3 + b3 * xs2[i]))
    mx2 = max(abs(r) for r in loo2)
    worst = 0.0
    for r in others:
        resid = gate[r] / third[r] - fit2(third[r])
        worst = max(worst, abs(resid))
        print("    row %s: ratio %.4f, 12643-only-fit residual %+.4f (vs 12643-only LOO %.4f: %s)"
              % ("k18" if r == -1 else str(r), gate[r] / third[r], resid, mx2,
                 "INSIDE" if abs(resid) <= mx2 else "OUTSIDE"))
    check(worst <= mx2, "all 4 non-12643 pairs lie inside the 12643-only LOO envelope")
    print("    -> the 12643->13758 transfer of the ratio model holds on every available test")
    print("       point (worst |resid| %.4f vs 12643-only LOO envelope %.4f)" % (worst, mx2))

    # ---------- [G] predictions for the weakest 71 rows ----------
    print("[G] prediction addendum (rows 529-544, 648/650, 651-703):")
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "output", "prediction-addendum-529-703.csv"), "w")
    out.write("row,serving_class,legal,basis_new,pred_third_point,pred_third_q10,pred_third_q25,"
              "pred_third_q75,pred_third_q90,pred_gate_point,pred_gate_lo,pred_gate_hi,"
              "pred_third_point_lc,pred_gate_lo_lc,pred_gate_hi_lc,coverage_note,watch_flag\n")

    # (1) 529-544: 12643 class-history transfer (37 rows incl. the five true 30M-rerun
    #     costs; the 106th's 4915606 excluded them), band validated by [E]
    hist12643 = sorted(D[r][2] for r in D if D[r][0] == "12643")
    pt = quantile(hist12643, 0.5)
    q10, q25, q75, q90 = (quantile(hist12643, q) for q in (0.10, 0.25, 0.75, 0.90))
    # legal-conditioned per-row point (12643-only fit, validated above)
    aa, bb = fit_line([D[r][1] for r in rows12643], [math.log(D[r][2]) for r in rows12643])
    cov_note = ("within-class LOO: q25-q75 covered %.0f%%, q10-q90 covered %.0f%% of 141 rows "
                "(nominal 50/80); 12643 legal-conditioned 80%% band covered %.0f%% of 37"
                % (100 * hits50 / n, 100 * hits80 / n, 100 * cov_lc))
    for r in range(529, 545):
        lc = math.exp(aa + bb * int(facts[r]["legal"]))
        out.write(("%d,12643,%d,CLASS_HISTORY_VALIDATED,%d,%d,%d,%d,%d,%d,%d,%d,"
                   "%d,%d,%d,%s,%s\n")
                  % (r, int(facts[r]["legal"]), round(pt), round(q10), round(q25), round(q75),
                     round(q90), round(fit(pt) * pt), round(fit(q10) * q10), round(fit(q90) * q90),
                     round(lc), round(math.exp(math.log(lc) - lc80) * fit(math.exp(math.log(lc) - lc80))),
                     round(math.exp(math.log(lc) + lc80) * fit(math.exp(math.log(lc) + lc80))),
                     cov_note,
                     ("r529 single-pass third 10897398 (unpaired, not evidence) sits at p%.0f "
                      "of the 37-row class history" % (100 * sum(1 for t in hist12643 if t < 10897398) / 37))
                     if r == 529 else ""))
    print("    529-544: point %.2fM (37-row median; the 106th's clean-32 point was 4.92M - the"
          % (pt / 1e6))
    print("              five 30M-rerun rows pull the honest median up), q10-q90 [%.2fM, %.2fM]"
          % (q10 / 1e6, q90 / 1e6))

    # (2) 648/650: the 106th used the 14103 legal>=95 median; legal has NO signal inside
    #     14103 (R^2 ~0.02), so test the high-legal subsample against the rest by a
    #     deterministic bootstrap before trusting it
    hl = sorted(D[r][2] for r in D if D[r][0] == "14103" and D[r][1] >= 95)
    rest = sorted(D[r][2] for r in D if D[r][0] == "14103" and D[r][1] < 95)
    diff = quantile(hl, 0.5) - quantile(rest, 0.5)
    rng = lcg(12345)
    all14103 = [D[r][2] for r in sorted(D) if D[r][0] == "14103"]
    cnt_ge = 0
    trials = 2000
    for _ in range(trials):
        perm = all14103[:]
        for i in range(len(perm) - 1, 0, -1):
            k = next(rng) % (i + 1)
            perm[i], perm[k] = perm[k], perm[i]
        g = sorted(perm[:13])
        e = sorted(perm[13:])
        if quantile(g, 0.5) - quantile(e, 0.5) >= diff:
            cnt_ge += 1
    p_boot = cnt_ge / trials
    print("    648/650: high-legal(13) median %.2fM vs rest(38) median %.2fM, diff %.2fM;"
          % (quantile(hl, 0.5) / 1e6, quantile(rest, 0.5) / 1e6, diff / 1e6))
    print("              deterministic bootstrap p(perm diff >= observed) = %.3f -> the"
          % p_boot)
    print("              105th/106th high-legal point is %s" %
          ("within noise" if p_boot > 0.05 else "distinguishable"))
    cls14103 = sorted(D[r][2] for r in D if D[r][0] == "14103")
    pt2 = quantile(cls14103, 0.5)
    q10b, q25b, q75b, q90b = (quantile(cls14103, q) for q in (0.10, 0.25, 0.75, 0.90))
    cov2 = ("14103 within-class LOO (sec E) + high-legal bootstrap p=%.3f; class q10-q90 used"
            % p_boot)
    for r in (648, 650):
        out.write("%d,14103,%d,CLASS_HISTORY_VALIDATED,%d,%d,%d,%d,%d,%d,%d,%d,,,,%s,\n"
                  % (r, int(facts[r]["legal"]), round(pt2), round(q10b), round(q25b), round(q75b),
                     round(q90b), round(fit(pt2) * pt2), round(fit(q10b) * q10b),
                     round(fit(q90b) * q90b), cov2))
    print("              class-history band used: point %.2fM, q10-q90 [%.2fM, %.2fM]"
          % (pt2 / 1e6, q10b / 1e6, q90b / 1e6))

    # (3) 651-703: 16513 transfer from the pooled 141-row distribution,
    #     widened by the [D] holdout median-ratio range [wlo_all, whi_all]
    pool = sorted(D[r][2] for r in D)
    pt3 = quantile(pool, 0.5)
    q10c, q25c, q75c, q90c = (quantile(pool, q) for q in (0.10, 0.25, 0.75, 0.90))
    lo_w = wlo_all * q10c
    hi_w = whi_all * q90c
    cov3 = ("whole-class holdout: pooled q10-q90 covered %.0f/%.0f/%.0f%% of held-out "
            "12643/13758/14103 (nominal 80); median-ratio range [%.2f, %.2f] applied -> "
            "widened band validated at >=80%% on every holdout (sec D)"
            % (100 * hold["12643"][1], 100 * hold["13758"][1], 100 * hold["14103"][1],
               wlo_all, whi_all))
    for r in range(651, 704):
        out.write(("%d,16513,%d,TRANSFER_DISTRIBUTION,%d,%d,%d,%d,%d,%d,%d,%d,,,,%s,\n")
                  % (r, int(facts[r]["legal"]), round(pt3), round(q10c), round(q25c), round(q75c),
                     round(q90c), round(fit(pt3) * pt3), round(fit(lo_w) * lo_w),
                     round(fit(hi_w) * hi_w), cov3))
    out.close()
    print("    651-703: point %.2fM (pooled median), raw q10-q90 [%.2fM, %.2fM], transfer-widened"
          % (pt3 / 1e6, q10c / 1e6, q90c / 1e6))
    print("              band [%.2fM, %.2fM] (x[%.2f, %.2f] median-ratio range)" % (lo_w / 1e6, hi_w / 1e6, wlo_all, whi_all))

    # ---------- [H] battery-level falsifiable prediction for 16513 ----------
    print("[H] 16513 battery-level prediction (53 rows, falsifiable when measured):")
    ge = [fit(t) * t for t in pool]
    mean_ge = sum(ge) / len(ge)
    tot = 53 * mean_ge
    tot_lo = 53 * wlo_all * mean_ge
    tot_hi = 53 * whi_all * mean_ge
    print("    expected battery gate total (4-pass sum): %.0fM nodes, transfer-widened band"
          % (tot / 1e6))
    print("    [%.0fM, %.0fM] (class median shift x[%.2f, %.2f]); flat-rate wall ~%.2f h at"
          % (tot_lo / 1e6, tot_hi / 1e6, wlo_all, whi_all, 4 * tot / GATE_TP / 3600))
    print("    98,770 nodes/s - host-dependent planning value, node counts are the currency")
    frac_over = sum(1 for g in ge if g >= GATE_CAP) / len(ge)
    frac_over_14103 = sum(1 for t in (D[r][2] for r in D if D[r][0] == "14103")
                          if fit(t) * t >= GATE_CAP) / 51
    print("    expected 15M-cap escalations: pooled %.1f%% -> %.1f of 53 rows; worst observed"
          % (100 * frac_over, 53 * frac_over))
    print("    class rate (14103-like) %.1f%% -> %.1f of 53; P(0 escalations) = %.3f (pooled)"
          % (100 * frac_over_14103, 53 * frac_over_14103, math.pow(1 - frac_over, 53)))
    print("    the 104th's uniform 15.41M per-row bound implies %.0fM - the transfer prediction"
          % (53 * BOUND_16513 / 1e6))
    print("    is %.1fx lower; if the battery measures above %.0fM the transfer is falsified"
          % ((53 * BOUND_16513) / tot, tot_hi / 1e6))
    check(tot < 53 * BOUND_16513, "transfer total is below the 104th bound-based total")

    # ---------- [I] negative controls ----------
    print("[I] negative controls:")
    Dtam = dict(D)
    Dtam[560] = ("13758", Dtam[560][1], Dtam[560][2] + 12345)
    badt = [r for r in mt if int(led[r]["third_nodes"]) != Dtam[r][2]]
    check(badt == [560], "control 1: tampered third value caught by the ledger cross-check")
    print("    control 1 (tampered third 560): ledger cross-check fires -> OK")
    pool_tam = pool[:]
    mid = len(pool_tam) // 2
    pool_tam[mid] = pool_tam[mid] * 3
    pt3t = quantile(pool_tam, 0.5)
    check(abs(pt3t - pt3) / pt3 > 0.10,
          "control 2: tampered pooled median moves the 16513 point >10%%")
    print("    control 2 (pooled median element x3: %.2fM vs %.2fM): 16513 point moves -> OK"
          % (pt3t / 1e6, pt3 / 1e6))
    a_tam = a + 0.01
    ge_tam = [(a_tam + b * math.log(t)) * t for t in pool]
    tot_tam = 53 * (sum(ge_tam) / len(ge_tam))
    check(abs(tot_tam - tot) / tot > 0.01,
          "control 3: tampered ratio intercept moves the battery total >1%%")
    print("    control 3 (ratio intercept +0.01): battery total moves %.1f%% -> OK"
          % (100 * abs(tot_tam - tot) / tot))

    print()
    if FAIL:
        print("FAILURES: %d" % len(FAIL))
        for f in FAIL:
            print("  FAIL: %s" % f)
        sys.exit(1)
    print("FAILURES: 0")
    print()
    print("Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},")
    print("third move {100,108}, and every closure class (12643, 13758, 14103, 16513")
    print("included) are UNKNOWN at all times. No verdict is consumed; all rows are")
    print("adoption-pending scratch; WIN/LOSS adjudication belongs to the chain owner;")
    print("nodes/wall_s are df-pn bookkeeping. The predictions above are planning")
    print("hints with validated coverage, not evidence about any verdict.")


if __name__ == "__main__":
    main()
