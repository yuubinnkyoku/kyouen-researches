#!/usr/bin/env python3
"""Threat-zone config census for W=2 mod 4 gap classes, m <= 20000.

Enumerates ALL 5-subsets of B with span <= W+6 (the full threat zone: any config with
span_rot <= W+6 would violate the gap-8 conjecture), classifies the config type
(top-cluster / edge-cluster / arc / other), and records delta = span_rot - span.
Output: outputs/threatzone-20000.json and outputs/threatzone-configs-20000.csv
"""
import sys, json, os, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, coset_B, spans

def structure(S, m):
    pts = set((int(p[0]), int(p[1])) for p in S)
    byx = {}
    for (x, y) in pts: byx.setdefault(x, []).append(y)
    pairx = sorted([x for x, v in byx.items() if len(v) == 2 and v[0] == -v[1]])
    singx = [x for x, v in byx.items() if len(v) == 1]
    for axis in [(0, m), (0, -m)]:
        if axis in pts:
            rest = pts - {axis}
            if len(rest) == 4:
                xs = set(p[0] for p in rest); yy = set(p[1] for p in rest)
                if len(xs) == 2 and len(yy) == 2:
                    xs2 = sorted(xs); yy2 = sorted(yy)
                    if xs2[0] == -xs2[1] and yy2[0] == -yy2[1] and 0 not in xs:
                        return "top"
    if len(pairx) == 2 and len(singx) == 1: return "edge"
    if len(pairx) == 0 and len(singx) == 5: return "arc"
    return "other"

def main():
    LIMIT = 20000
    spf = spf_sieve(LIMIT + 1)
    rows = []
    import csv as _csv
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs", "census-w2-20000.csv")) as f:
        rd = _csv.DictReader(f)
        rows = [[int(d["m"]), int(d["size"]), int(d["W"]), int(d["D"]), int(d["gap"])] for d in rd]
    stats = Counter(); spanhist = Counter(); deltaby = {"top": Counter(), "edge": Counter(), "arc": Counter(), "other": Counter()}
    cfg_lines = ["m,W,D,type,span,span_rot,delta"]
    n_threat = 0
    for r in rows:
        m, W, D = r[0], r[2], r[3]
        B = coset_B(m, spf)
        if len(B) < 5: continue
        pts = sorted(B); Wl = W + 6
        subs = set()
        for (x0, y0) in pts:
            inbox = [p for p in pts if x0 <= p[0] <= x0 + Wl and y0 <= p[1] <= y0 + Wl]
            if len(inbox) < 5: continue
            for comb in itertools.combinations(inbox, 5):
                xs = [p[0] for p in comb]; ysv = [p[1] for p in comb]
                sp = max(max(xs) - min(xs), max(ysv) - min(ysv))
                if sp <= Wl: subs.add(tuple(sorted(comb)))
        for S in subs:
            sp = max(max(p[0] for p in S) - min(p[0] for p in S), max(p[1] for p in S) - min(p[1] for p in S))
            us = [p[0] - p[1] for p in S]; vs = [p[0] + p[1] for p in S]
            srot = max(max(us) - min(us), max(vs) - min(vs))
            typ = structure(S, m)
            stats[(typ, sp - W)] += 1
            spanhist[sp - W] += 1
            d = srot - sp
            deltaby[typ][d] += 1
            cfg_lines.append(f"{m},{W},{D},{typ},{sp},{srot},{d}")
            if sp + d <= W + 6: n_threat += 1
    out = {
        "limit": LIMIT, "gap_classes": len(rows),
        "threat_zone_subsets": sum(spanhist.values()),
        "span_minus_W_hist": {str(k): v for k, v in sorted(spanhist.items())},
        "threats_span_rot_le_Wp6": n_threat,
        "delta_by_type": {t: {str(k): v for k, v in sorted(c.items())} for t, c in deltaby.items()},
        "min_delta_by_type": {t: (min(c) if c else None) for t, c in deltaby.items()},
        "type_x_spanW": {f"{k[0]},{k[1]}": v for k, v in sorted(stats.items())},
    }
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(out, open(os.path.join(here, "..", "outputs", "threatzone-20000.json"), "w"), indent=1)
    open(os.path.join(here, "..", "outputs", "threatzone-configs-20000.csv"), "w").write("\n".join(cfg_lines) + "\n")
    print("subsets:", out["threat_zone_subsets"], "threats:", n_threat)
    print("min delta by type:", out["min_delta_by_type"])
    print("output: outputs/threatzone-20000.json, outputs/threatzone-configs-20000.csv")

if __name__ == "__main__":
    main()
