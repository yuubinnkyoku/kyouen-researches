#!/usr/bin/env python3
"""Verify the MAIN identity: PP(a,Q)*(-1)^(eps1*kappa(Q))*(-1)^cls(Y1) is Q-independent
per row, for kappa = 1 and for the general kappa formula."""
import sys
sys.path.insert(0, '.')
from analyze_rank1 import analyze, s_map_of

def kap_general(Q, h, d, ncls, xi):
    return ((1 if Q < h else 0) ^ (1 if (d-Q) % ncls < h else 0) ^ xi)

for q in [5, 7, 11, 13, 17, 19, 23]:
    A = analyze(q); r = A['r']
    ncls = r['ncls']; h = r['h']; d = r['d']
    rows = r['rows']; pairs = r['pair_reps']
    sec = r['secdata']; dv = r['delta_vals']; vh = r['vhat_vals']
    eps1 = r['eps1']; xi = r['xi']; clsY = r['clsY']; tau_of = r['tau_of']
    # kappa values
    kaps = {Q: kap_general(Q, h, d, ncls, xi[str(Q)]) for Q in pairs}
    kap_all1 = all(v == 1 for v in kaps.values())
    for label, kapf in [("kappa=1", lambda Q: 1),
                        ("kappa=general", lambda Q: kaps[Q])]:
        bad = 0; tot = 0; nonconst = 0
        for a in rows:
            vals = {}
            for Q in pairs:
                if Q == tau_of[a]:
                    continue
                sc, ec = sec[f"{a}|{Q}"]
                e1 = eps1[f"{a}|{Q}"]
                PP = dv[f"{a}|{sc}"] * vh[f"{a}|{ec}"]
                v = PP * ((-1) ** (e1 * kapf(Q))) * ((-1) ** clsY[str(a)][0])
                vals.setdefault(v, 0)
                vals[v] += 1
                tot += 1
            if len(vals) > 1:
                nonconst += 1
        print(f"q={q} {label}: rows_with_nonconst={nonconst}/{len(rows)} kaps={sorted(set(kaps.values()))}")
