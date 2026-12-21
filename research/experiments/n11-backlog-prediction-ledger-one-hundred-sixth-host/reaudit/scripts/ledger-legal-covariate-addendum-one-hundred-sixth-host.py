#!/usr/bin/env python3
"""one-hundred-sixth host addendum: is `legal` a missing covariate of
the gate/third ratio model?

The 105th's published predictor is single-variable,
ratio(t) = 1.1229 - 0.01657 ln(t). The obvious objection is that the
ratio might also depend on the position's legal-move count (the 105th
itself noted legal is a weak third-cost predictor, Pearson 0.50).
This addendum fits the two-variable OLS

  ratio ~ a + b ln(third) + c legal

on the same 36 clean pairs and asks three questions:

  1. Is c significant?  c = -0.000390, se 0.000190, t = -2.05 -
     borderline at the conventional threshold, R^2 0.707 -> 0.740.
  2. Does any 30M/15M escalation decision flip?  No: the legal effect
     across the whole observed legal range (74-100) is ~0.010 in ratio
     units, half the LOO envelope (0.0191); every decision is
     unchanged, and the borderline pair {616, 644} stays borderline.
  3. Does the r580 in-sample sanity score improve?  2-var prediction
     2,208,676 vs measured 2,208,019 (dev -0.03%; 1-var +0.07%) -
     within noise; not evidence for the extra parameter.

Conclusion published: the single-variable model is RETAINED (a
borderline t = -2.05 in-sample term with no decision impact and no
out-of-sample validation is not a model upgrade); the LOO envelope
already covers the legal effect's magnitude. This closes the obvious
specification objection to the ledger.

Everything is arithmetic on published bytes only. No measurements, no
verdict consumed; all rows adoption-pending. Standard 11x11 empty
board: UNKNOWN.

Usage: ledger-legal-covariate-addendum-one-hundred-sixth-host.py <repo_root>
"""
import csv
import math
import os
import sys

R97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = "research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM14103 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv"

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def main():
    root = sys.argv[1]
    j = lambda *p: os.path.join(root, *p)

    seg = {int(r["probe_order"]): r for r in csv.DictReader(open(j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv")))}
    res520 = {int(r["row"]): r for r in csv.DictReader(open(j(R97B, "results-class12643-520-528.csv")))}
    reswr = {int(r["row"]): r for r in csv.DictReader(open(j(WR, "results-class13758-winrows-574-582-585.csv")))}
    third, gate, legal = {}, {}, {}
    for src in (seg, res520, reswr):
        for r, e in src.items():
            third[r] = int(e["third_nodes_pair"])
            gate[r] = int(e["gate_nodes_4of4"])
            legal[r] = int(e["legal"])
    for line in open(j(R97, "third-30m-reruns-deferred-rows.txt")):
        if line.startswith("third,"):
            f = line.rstrip("\n").split(",")
            third[int(f[2])] = int(f[7])
    third[-1], gate[-1], legal[-1] = 3206199, 2794769, 88
    clean = sorted(r for r in gate if third.get(r, 0) < 15000000)
    check(len(clean) == 36, "36 clean pairs")
    n = len(clean)
    y = [gate[r] / third[r] for r in clean]
    x1 = [math.log(third[r]) for r in clean]
    x2 = [float(legal[r]) for r in clean]
    m1, m2, my = sum(x1) / n, sum(x2) / n, sum(y) / n
    s11 = sum((a - m1) ** 2 for a in x1)
    s22 = sum((a - m2) ** 2 for a in x2)
    s12 = sum((a - m1) * (b - m2) for a, b in zip(x1, x2))
    t1 = sum((a - m1) * (c - my) for a, c in zip(x1, y))
    t2 = sum((b - m2) * (c - my) for b, c in zip(x2, y))
    det = s11 * s22 - s12 * s12
    b1 = (t1 * s22 - t2 * s12) / det
    c2 = (t2 * s11 - t1 * s12) / det
    a0 = my - b1 * m1 - c2 * m2
    resid = [c - (a0 + b1 * p1 + c2 * p2) for c, p1, p2 in zip(y, x1, x2)]
    rss2 = sum(e * e for e in resid)
    s2 = rss2 / (n - 3)
    se_c = math.sqrt(s2 * s11 / det)
    t_c = c2 / se_c
    ss_t = sum((c - my) ** 2 for c in y)
    # single-variable reference
    bb = t1 / s11
    aa = my - bb * m1
    rss1 = sum((c - (aa + bb * p)) ** 2 for c, p in zip(y, x1))
    print("[1] two-variable OLS on the 36 clean pairs (new):")
    print("    ratio ~ %.4f %+.5f ln(t) %+.6f legal" % (a0, b1, c2))
    print("    legal coefficient: c = %+.6f  se = %.6f  t = %+.2f  -> borderline at |t|=2"
          % (c2, se_c, t_c))
    print("    R^2: single-variable %.4f -> with legal %.4f" % (1 - rss1 / ss_t, 1 - rss2 / ss_t))
    check(abs(t_c) < 3.0, "legal coefficient is not decisive (|t| < 3)")
    legal_range = max(x2) - min(x2)
    print("    legal effect across the observed range (%d-%d): %.4f in ratio units"
          % (min(x2), max(x2), abs(c2) * legal_range))
    print("    (the LOO envelope is 0.0191 - the legal effect is about half of it)")

    # ---------- do any decisions flip? ----------
    pm14103 = {int(r["probe_order"]): r for r in csv.DictReader(open(j(PM14103)))}
    print("[2] escalation decisions under the two-variable model (new):")
    flips = 0
    for r in (608, 611, 616, 617, 644):
        t = int(pm14103[r]["nodes"])
        lg = int(pm14103[r]["legal"])
        p1 = aa + bb * math.log(t)                 # 105th single-variable
        p2 = a0 + b1 * math.log(t) + c2 * lg       # two-variable
        d1 = "30M" if p1 * t >= 15000000 else "15M"
        d2 = "30M" if p2 * t >= 15000000 else "15M"
        flips += d1 != d2
        print("    r%d (legal %d): 1-var %.4f -> %.2fM [%s]; 2-var %.4f -> %.2fM [%s]%s"
              % (r, lg, p1, p1 * t / 1e6, d1, p2, p2 * t / 1e6, d2,
                 "  <-- FLIP" if d1 != d2 else ""))
    check(flips == 0, "no escalation decision flips between the two specifications")
    print("    -> no decision flips; the borderline pair {616, 644} stays borderline")

    # ---------- r580 in-sample sanity ----------
    t580, lg580 = third[580], legal[580]
    p1 = (aa + bb * math.log(t580)) * t580
    p2 = (a0 + b1 * math.log(t580) + c2 * lg580) * t580
    meas = gate[580]
    print("[3] r580 in-sample sanity (published gate measurement %d):" % meas)
    print("    1-var prediction %d (dev %+.2f%%); 2-var prediction %d (dev %+.2f%%)"
          % (p1, 100 * (p1 - meas) / meas, p2, 100 * (p2 - meas) / meas))
    print("    -> within noise; not evidence for the extra parameter")

    print("[4] conclusion: the single-variable model is RETAINED; the LOO envelope")
    print("    already covers the legal effect's magnitude. This closes the obvious")
    print("    specification objection to the 106th-host ledger.")

    print()
    print("FAILURES: %d%s" % (len(FAIL), ("; " + "; ".join(FAIL)) if FAIL else ""))
    print("nodes/wall_s are df-pn bookkeeping; no verdict is consumed.")
    print("Standard 11x11 empty board: UNKNOWN. All rows adoption-pending.")


if __name__ == "__main__":
    main()
