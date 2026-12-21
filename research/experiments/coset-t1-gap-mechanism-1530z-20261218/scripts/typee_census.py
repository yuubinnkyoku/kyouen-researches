#!/usr/bin/env python3
"""Type E (spacing-4) complete absence census + targeted enumeration, m <= 200000.

Lemma E1 (proved in proof.md 7.5): any 5-subset of B containing a vertical mirror
pair at rung r and a single at an adjacent rung r' (|x|-gap 4) has
y-range >= y(r) + y(r'), so span <= W+2 forces y(r) + y(r') <= W+2.
This census finds ALL adjacent rung pairs (either sign) with height sum <= W+2
among the W = 2 mod 4 gap classes (necessary condition), then runs a FULL
5-subset enumeration (span <= W+6) on each hit class to decisively count
single-adjacent-to-pair configs and threats. Also records the corrected
height-difference-2 facts (such pairs DO exist; the m = t^2+1 family is infinite).
Output: outputs/typee-adjacent-200000.json
"""
import sys, json, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, coset_B, spans

def full_enum(m, W, spf):
    """Full 5-subset enumeration with span <= W+6; count single-adjacent-to-pair
    configs and threats (span_rot <= W+6)."""
    B = coset_B(m, spf)
    pts = sorted(B)
    Wl = W + 6
    subs = set()
    for (x0, y0) in pts:
        inbox = [p for p in pts if x0 <= p[0] <= x0 + Wl and y0 <= p[1] <= y0 + Wl]
        if len(inbox) < 5: continue
        for comb in itertools.combinations(inbox, 5):
            xs = [p[0] for p in comb]; ys = [p[1] for p in comb]
            sp = max(max(xs) - min(xs), max(ys) - min(ys))
            if sp <= Wl: subs.add(tuple(sorted(comb)))
    n_cfg = len(subs); n_adj = 0; n_adj_w2 = 0; n_threat = 0; min_delta = None
    for S in subs:
        byx = {}
        for (x, y) in S: byx.setdefault(x, []).append(y)
        pairx = sorted([x for x, v in byx.items() if len(v) == 2 and v[0] == -v[1]])
        singx = [x for x, v in byx.items() if len(v) == 1]
        sp = max(max(p[0] for p in S) - min(p[0] for p in S),
                 max(p[1] for p in S) - min(p[1] for p in S))
        us = [p[0] - p[1] for p in S]; vs = [p[0] + p[1] for p in S]
        srot = max(max(us) - min(us), max(vs) - min(vs))
        adj = (len(pairx) == 2 and len(singx) == 1
               and any(abs(singx[0] - px) == 4 for px in pairx))
        if adj:
            n_adj += 1
            if sp <= W + 2: n_adj_w2 += 1
            if srot <= W + 6:
                n_threat += 1
                d = srot - sp
                if min_delta is None or d < min_delta: min_delta = d
    return {"n_configs_span_le_Wp6": n_cfg, "n_single_adjacent_to_pair": n_adj,
            "n_single_adjacent_span_le_Wp2": n_adj_w2, "n_threats_srot_le_Wp6": n_threat,
            "min_delta_among_threats": min_delta}

def main():
    LIMIT = 200000
    spf = spf_sieve(LIMIT + 1)
    here = os.path.dirname(os.path.abspath(__file__))
    import csv as _csv
    w2 = {}
    with open(os.path.join(here, "..", "outputs", "census-w2-20000.csv")) as f:
        for d in _csv.DictReader(f):
            w2[int(d["m"])] = (int(d["W"]), int(d["D"]))
    pairs = []
    for m in range(5, LIMIT + 1, 2):
        B = coset_B(m, spf)
        if len(B) < 5: continue
        if m in w2:
            W, D = w2[m]
        else:
            W, D = spans(B)
            if not (W % 4 == 2 and W != D): continue
        rungs = {}
        for (x, y) in B:
            ax = abs(x)
            if ax not in rungs or abs(y) > rungs.get(ax, 0): rungs[ax] = abs(y)
        xs = sorted(rungs)
        for i in range(len(xs) - 1):
            if xs[i + 1] - xs[i] != 4: continue
            y_in, y_out = rungs[xs[i]], rungs[xs[i + 1]]
            if y_in + y_out <= W + 2:
                has_below = any(x > xs[i + 1] for x in xs)
                pairs.append({
                    "m": m, "W": W, "D": D, "gap": D - W,
                    "x_inner": xs[i], "y_inner": y_in, "x_outer": xs[i + 1], "y_outer": y_out,
                    "dy": y_in - y_out, "dy_mod8": (y_in - y_out) % 8,
                    "same_sign": (y_in - y_out) % 8 == 0,
                    "rung_below_outer_exists": has_below,
                })
    # decisive targeted full enumeration on every hit class
    for p in pairs:
        p["full_enum"] = full_enum(p["m"], p["W"], spf)
        p["typeE_config_exists"] = bool(p["full_enum"]["n_single_adjacent_span_le_Wp2"])
    # corrected height-diff-2 facts (infinite family m = t^2+1, t even, proved)
    examples = []
    for m in [85, 5, 65, 1105]:
        B = coset_B(m, spf)
        rungs = {}
        for (x, y) in B:
            ax = abs(x)
            if ax not in rungs or abs(y) > rungs.get(ax, 0): rungs[ax] = abs(y)
        hs = sorted(set(rungs.values()))
        d2 = [(hs[i], hs[i + 1]) for i in range(len(hs) - 1) if hs[i + 1] - hs[i] == 2]
        if d2: examples.append({"m": m, "diff2_height_pairs": d2})
    out = {"limit": LIMIT,
           "lemma_E1": "any 5-subset with a vertical pair at rung r and a single at adjacent rung r' has y-range >= y(r)+y(r'); span <= W+2 forces y(r)+y(r') <= W+2 (proved, case analysis in proof.md 7.5)",
           "near_optimal_adjacent_pairs": pairs,
           "n_pairs": len(pairs),
           "n_config_exists": sum(1 for p in pairs if p["typeE_config_exists"]),
           "n_threats_total": sum(p["full_enum"]["n_threats_srot_le_Wp6"] for p in pairs),
           "height_diff2_exists_examples": examples,
           "height_diff2_family": "for every even t >= 2, m = t^2+1 has rungs 0 (height m) and 2t (height m-2): height difference 2, infinite family (proved: (2t)^2+(t^2-1)^2=(t^2+1)^2, 2t = 0 mod 4, t^2-1 odd). Session-internal hypothesis 'no diff-2 pairs' was a search bug (pairs checked only in one |x|-order) and is REFUTED."}
    path = os.path.join(here, "..", "outputs", "typee-adjacent-200000.json")
    json.dump(out, open(path, "w"), indent=1)
    print("near-optimal adjacent pairs:", len(pairs), " config exists:", out["n_config_exists"],
          " threats:", out["n_threats_total"])
    for p in pairs:
        print("  m=%d dy%%8=%d below=%d full_enum: %s" % (
            p["m"], p["dy_mod8"], p["rung_below_outer_exists"], p["full_enum"]))
    print("output:", path)

if __name__ == "__main__":
    main()
