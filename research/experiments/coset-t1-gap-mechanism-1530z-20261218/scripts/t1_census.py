#!/usr/bin/env python3
"""T1-coset census verification over the m<=200000 class census.

For every class (any W mod 4) with |B|>=5, m odd <= 200000:
  - T1: D % 8 != 0  =>  D < 2W            (hand-proved universal; expect 0 violations)
  - equality locus: D == 2W               (T(B) failure; expect 0 classes)
  - two-sided (W%4==2 non-failure): D >= W+8 and D <= 2W-8, min(2W-D)
Input: census-200000.json (see census.py). Output: outputs/t1-census-200000-summary.json
"""
import sys, json, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    LIMIT = 200000
    cpath = os.path.join(here, "..", "census-%d.json" % LIMIT)
    if os.path.exists(cpath):
        rows = json.load(open(cpath))["rows"]
    else:
        from kyouen_lib import spf_sieve, coset_B, spans
        spf = spf_sieve(LIMIT + 1)
        rows = []
        for m in range(1, LIMIT + 1, 2):
            B = coset_B(m, spf)
            if len(B) < 5: continue
            W, D = spans(B)
            rows.append([m, len(B), W, D, W == D])
    t1_viol = [r for r in rows if r[3] % 8 != 0 and r[3] >= 2 * r[2]]
    eq = [r for r in rows if r[3] == 2 * r[2]]
    w2 = [r for r in rows if r[2] % 4 == 2 and r[2] != r[3]]
    upper_viol = [r for r in w2 if r[3] > 2 * r[2] - 8]
    lower_viol = [r for r in w2 if r[3] < r[2] + 8]
    hist = Counter((r[2] % 8, r[3] % 8) for r in w2)
    out = {
        "limit": LIMIT,
        "classes": len(rows),
        "t1_violations": len(t1_viol),
        "t1_examples": t1_viol[:5],
        "D_eq_2W_classes": len(eq),
        "w2_gap_classes": len(w2),
        "w2_upper_violations_D_gt_2Wm8": len(upper_viol),
        "w2_lower_violations_D_lt_Wp8": len(lower_viol),
        "min_2W_minus_D": min(2 * r[2] - r[3] for r in w2),
        "gap_min": min(r[3] - r[2] for r in w2),
        "gap_min_classes": [r[0] for r in w2 if r[3] - r[2] == 8],
        "hist_2WmD_mod8": dict(Counter((2 * r[2] - r[3]) % 8 for r in w2)),
        "hist_W8_D8": {f"{k[0]},{k[1]}": v for k, v in hist.most_common()},
    }
    path = os.path.join(here, "..", "outputs", "t1-census-200000-summary.json")
    json.dump(out, open(path, "w"), indent=1)
    print("T1 violations:", len(t1_viol), "| D==2W:", len(eq), "| w2 classes:", len(w2))
    print("min(2W-D):", out["min_2W_minus_D"], "| gap=8 classes:", out["gap_min_classes"])
    print("output:", path)

if __name__ == "__main__":
    main()
