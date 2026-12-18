#!/usr/bin/env python3
"""Session s11: Family A / Family V threat-shape census (w2 classes).

Background (this session's Lemmas XR / H / A1, hand-proved):
  XR: span = range_y  =>  delta = span_rot - span >= |x(P+) - x(P-)|.
  Trichotomy: in-zone w2 threat (delta <= 6) => y-extremes same or adjacent rung.
  H: same-sign extremes impossible on adjacent rungs (y-band has <= 4 points),
     so threats have OPPOSITE-sign extremes.
  A1: opposite-sign adjacent-rung extremes in w2 class => c = h(x-), d = h(x+)
      satisfy c == d (mod 8) [from y = +-m mod 8 and span = c+d = 2 mod 4],
      hence c - d = 8k, k odd, and x+- = sigma*(k*span +- 2).

This census measures, per class:
  Family A (adjacent-rung opposite-sign, span_A = h(r) + h(r+4)):
    - all adjacent rung pairs; which pass the w2 congruence (c-d) % 8 == 0;
    - margin = span_A - W; threat-eligible iff span_A <= W + 2;
    - for threat-eligible: the (span, k) parametrization and whether the
      u/v windows (delta = 4 / 6) can hold 3 further B-points.
  Family V (same-rung, span_V = 2 h(r)):
    - rungs with span_V in {W, W+4};
    - population of the open diamond |x-r| + |y| < h(r)  (delta = 0 shape)
      and the relaxed diamond <= h(r) + 3 (delta <= 6 shape), minus the pair.
Also runs the same for W == 0 mod 4 gap classes (contrast: expect hits).
"""
import sys, json, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, coset_B, spans

HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = 20001
OUT = os.path.join(HERE, "..", "outputs", "family-av-20000.jsonl")


def rung_heights(B):
    rh = {}
    for (x, y) in B:
        h = abs(y)
        if x not in rh or h < rh[x]:
            rh[x] = h
    return rh  # x -> height (unique per rung anyway)


def family_a(B, W, m, w2):
    rh = rung_heights(B)
    rungs = sorted(rh)
    out = []
    for i in range(len(rungs) - 1):
        r1, r2 = rungs[i], rungs[i + 1]
        if r2 - r1 != 4:
            continue
        h1, h2 = rh[r1], rh[r2]
        c, d = max(h1, h2), min(h1, h2)
        span = c + d
        rec = {"rungs": [r1, r2], "c": c, "d": d, "span": span,
               "margin": span - W, "cong8": (c - d) % 8 == 0}
        if w2 and rec["cong8"]:
            k = (c - d) // 8
            rec["k"] = k
            # x+- = sigma*(k*span +- 2): check consistency
            sigma = 1 if (r1 + r2) > 0 else -1
            mid = (r1 + r2) // 2
            rec["mid"] = mid
            rec["mid_eq_ksigma"] = (mid == sigma * k * span)
        out.append(rec)
    return out


def diamond_pop(B, r, h, slack):
    """B-points Q != (r,+-h) with |x-r| + |y| <= h + slack."""
    n = 0
    pts = []
    for (x, y) in B:
        if x == r:
            continue
        if abs(x - r) + abs(y) <= h + slack:
            n += 1
            pts.append((x, y))
    return n, pts


def main():
    spf = spf_sieve(LIMIT)
    res = {"w2": {"classes": 0, "adj_pairs": 0, "cong8": 0, "threat_elig": 0,
                 "min_margin": None, "min_margin_rec": None, "elig": [],
                 "V_rungs": 0, "V_elig": 0, "V_diamond03": [], "V_min_diamond": None},
           "w0": {"classes": 0, "adj_pairs": 0, "threat_elig": 0, "elig": []}}
    with open(OUT, "w") as f:
        for m in range(5, LIMIT, 2):
            B = coset_B(m, spf)
            if len(B) < 5:
                continue
            W, D = spans(B)
            if W == D:
                continue
            w2 = (W % 4 == 2)
            key = "w2" if w2 else ("w0" if W % 4 == 0 else None)
            if key is None:
                continue
            R = res[key]
            R["classes"] += 1
            fa = family_a(B, W, m, w2)
            nadj = len(fa)
            R["adj_pairs"] += nadj
            cls_rec = {"m": m, "W": W, "D": D, "n_adj": nadj}
            for rec in fa:
                if w2:
                    if rec["cong8"]:
                        R["cong8"] += 1
                        if R["min_margin"] is None or rec["margin"] < R["min_margin"]:
                            R["min_margin"] = rec["margin"]
                            R["min_margin_rec"] = {"m": m, **rec}
                    if rec["margin"] <= 2:
                        R["threat_elig"] += 1
                        R["elig"].append({"m": m, "W": W, "D": D, **rec})
                else:
                    # contrast: W==0 mod 4; threat shape needs span_A <= W+2 as well
                    if rec["margin"] <= 2:
                        R["threat_elig"] += 1
                        if len(R["elig"]) < 4000:
                            R["elig"].append({"m": m, "W": W, "D": D, **rec})
            # Family V
            if w2:
                rh = rung_heights(B)
                for r, h in rh.items():
                    spanV = 2 * h
                    if spanV in (W, W + 4):
                        R["V_rungs"] += 1
                        n0, _ = diamond_pop(B, r, h, 0)
                        n3, pts3 = diamond_pop(B, r, h, 3)
                        if R["V_min_diamond"] is None or n3 < R["V_min_diamond"]:
                            R["V_min_diamond"] = n3
                        if n0 >= 3 or n3 >= 3:
                            R["V_elig"] += 1
                            R["V_diamond03"].append({"m": m, "W": W, "r": r, "h": h,
                                                     "spanV": spanV, "n0": n0, "n3": n3})
            f.write(json.dumps(cls_rec) + "\n")
    print(json.dumps(res, indent=1)[:6000])


if __name__ == "__main__":
    main()
