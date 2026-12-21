#!/usr/bin/env python3
"""Adjacent-rung Pell census (machine check of the hand-proved Lemma L2).

For m odd <= LIMIT, look for adjacent rungs of B (|x| gap 4) with same-sign heights
(height difference = 0 mod 8, i.e. dy = 8k). Hand-proved lemma: then
  k odd, W' = y_b + y_c = 2 mod 4, x_b + x_c = -2k*W' (left edge), 4m^2 = (4k^2+1)(W'^2+16).
Also records whether the outer rung of the pair is the lowest rung, and the class W, D.
Output: outputs/adjacent-rungs-200000.json
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, coset_B, spans

def main():
    LIMIT = 200000
    spf = spf_sieve(LIMIT + 1)
    found = []
    for m in range(5, LIMIT + 1, 2):
        B = coset_B(m, spf)
        if len(B) < 4: continue
        rungs = {}
        for (x, y) in B:
            ax = abs(x)
            if ax not in rungs or abs(y) > rungs.get(ax, 0): rungs[ax] = abs(y)
        xs = sorted(rungs)
        for i in range(len(xs) - 1):
            if xs[i + 1] - xs[i] != 4: continue
            y_far, y_near = rungs[xs[i + 1]], rungs[xs[i]]  # y_near (smaller |x|) is larger
            dy = y_near - y_far
            if dy % 8 != 0: continue
            k = dy // 8
            Wp = y_near + y_far
            xb, xc = -xs[i + 1], -xs[i]
            found.append({
                "m": m, "k": k, "W_prime": Wp, "dy": dy,
                "x_b": xb, "x_c": xc, "y_b": y_far, "y_c": y_near,
                "chord_eq_4xb_xc_eq_neg_dy_Wp": 4 * (xb + xc) == -dy * Wp,
                "pell_eq_4m2_eq": 4 * m * m == (4 * k * k + 1) * (Wp * Wp + 16),
                "k_odd": k % 2 == 1,
                "Wp_2_mod4": Wp % 4 == 2,
                "outer_is_lowest_rung": (i + 1 == len(xs) - 1),
            })
    ms = sorted(set(f["m"] for f in found))
    classes = []
    for m in ms:
        B = coset_B(m, spf)
        if len(B) < 5: classes.append({"m": m, "W": None, "D": None}); continue
        W, D = spans(B)
        classes.append({"m": m, "W": W, "D": D, "W_mod4": W % 4, "gap": D - W})
    out = {"limit": LIMIT, "pairs": found, "classes": classes,
           "n_pairs": len(found), "n_chord_viol": sum(1 for f in found if not f["chord_eq_4xb_xc_eq_neg_dy_Wp"]),
           "n_pell_viol": sum(1 for f in found if not f["pell_eq_4m2_eq"]),
           "n_k_even": sum(1 for f in found if not f["k_odd"]),
           "n_not_lowest": sum(1 for f in found if not f["outer_is_lowest_rung"])}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs", "adjacent-rungs-200000.json")
    json.dump(out, open(path, "w"), indent=1)
    print(f"adjacent same-sign pairs: {len(found)}  chord viol: {out['n_chord_viol']}  pell viol: {out['n_pell_viol']}")
    print(f"k even: {out['n_k_even']}  outer not lowest: {out['n_not_lowest']}  distinct m: {len(ms)}")
    print("output:", path)

if __name__ == "__main__":
    main()
