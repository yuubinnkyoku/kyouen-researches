#!/usr/bin/env python3
"""Dump the raw pair-product PP(a,Q) = delta(a,c_Q)*vhat_a(ec_Q) with all bits."""
import sys
sys.path.insert(0, '.')
from analyze_rank1 import analyze, s_map_of
from probe_t3proof import chi

def sgn(x): return 1 if x % 2 == 0 else -1

for q in [5, 7, 11, 13]:
    A = analyze(q); r = A['r']
    ncls = r['ncls']; h = r['h']; d = r['d']
    rows = r['rows']; pairs = r['pair_reps']
    sm = {P: s_map_of(P, h, d, ncls) for P in pairs}
    sec = r['secdata']; dv = r['delta_vals']; vh = r['vhat_vals']
    eps1 = r['eps1']; u = r['u_full']; xi = r['xi']; sig = r['sig']
    tau_of = r['tau_of']; rho = r['rho']; clsY = r['clsY']
    print(f"\n===== q={q} h={h} d={d} ncls={ncls} =====")
    print("pairs:", pairs, " s_map:", sm)
    print("u:", u, " xi:", xi)
    for a in rows:
        flip = 1 if sig[str(a)] == 'swap' else 0
        print(f" row a={a} rho={rho[a]} tau={tau_of[a]} flip={flip} clsY={clsY[str(a)]} tang={r['tang_cls'][str(a)]}")
        for Q in pairs:
            if Q == tau_of[a]:
                print(f"   Q={Q:2d} TANGENTpair(sc,ec)={sec[f'{a}|{Q}']}")
                continue
            sc, ec = sec[f"{a}|{Q}"]
            e1 = eps1[f"{a}|{Q}"]
            dlt = dv[f"{a}|{sc}"]
            vhec = vh[f"{a}|{ec}"]
            PP = dlt * vhec
            m = 1 if ec < h else 0
            kap = ((1 if Q < h else 0) ^ (1 if (d-Q) % ncls < h else 0) ^ xi[str(Q)])
            print(f"   Q={Q:2d} sc={sc:2d} ec={ec:2d} e1={e1} delta={dlt:+d} vhat={vhec:+d} PP={PP:+d} m={m} kappa(Q)={kap} PP*(-1)^(e1*kap)={PP*((-1)**(e1*kap)):+d}")
