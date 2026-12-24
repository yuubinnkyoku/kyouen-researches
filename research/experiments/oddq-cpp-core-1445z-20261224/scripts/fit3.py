#!/usr/bin/env python3
"""Deep dive on the pair factor G(Q)."""
import sys, itertools, json
sys.path.insert(0, '.')
from analyze_rank1 import analyze, s_map_of
from probe_t3proof import chi

def sgn(x): return 1 if x % 2 == 0 else -1
QS = [5, 7, 11, 13, 17, 19, 23]
DATA = {}
for q in QS:
    A = analyze(q); r = A['r']
    ncls = r['ncls']; h = r['h']; d = r['d']
    rows = r['rows']; pairs = r['pair_reps']
    sm = {P: s_map_of(P, h, d, ncls) for P in pairs}
    H = A['H']
    a0 = rows[0]
    Q0 = next(Q for (aa, Q) in H if aa == a0)
    F = {a: H[(a, Q0)] for (a, QQ) in H if QQ == Q0}
    G = {Q: H[(a0, Q)] * H[(a0, Q0)] for (aa, Q) in H if aa == a0}
    tau_of = r['tau_of']
    rQ = {tau_of[a]: a for a in rows}
    DATA[q] = dict(A=A, r=r, ncls=ncls, h=h, d=d, rows=rows, pairs=pairs, sm=sm,
                   H=H, F=F, G=G, rQ=rQ, LDd=r['LDd'], clsY=r['clsY'], sig=r['sig'],
                   u=r['u_full'], xi=r['xi'], tgl=r['tgl'], tang=r['tang_cls'],
                   tau_of=tau_of, kap=r['kap_full'], sec=r['secdata'],
                   dv=r['delta_vals'], vh=r['vhat_vals'], E=r['E'], eps1=r['eps1'])

# check G(Q)*G(sQ) == chN?
print("=== G(Q)*G(sQ) vs chN ===")
for q in QS:
    D = DATA[q]; chN = D['r']['chN']
    vals = {P: D['G'][P] * D['G'][D['sm'][P]] for P in D['G'] if D['sm'][P] in D['G']}
    print(f"q={q} chN={chN} G*Gs={set(vals.values())} (n={len(vals)})")

# print G with candidates
for q in QS:
    D = DATA[q]
    print(f"\n--- q={q} h={D['h']} d={D['d']} ---")
    print(" Q : G | (-1)^Q u[Q] u[sQ] xi xiS RF(rQ) chisA chit chitg")
    for Q in sorted(D['G']):
        rQ = D['rQ'].get(Q)
        rf = None
        if rQ is not None:
            rf = (-1 if D['sig'][str(rQ)] == 'swap' else 1) * sgn(D['clsY'][str(rQ)][0])
        LD = D['LDd']
        chisA = chi(q, LD[str(rQ)]['A']) if rQ is not None else None
        chit = chi(q, LD[str(rQ)]['t']) if rQ is not None else None
        chitg = chi(q, D['tgl'][str(Q)])
        print(f" {Q:3d} : {D['G'][Q]:+d} | {sgn(Q):+d} {D['u'][str(Q)]:+d} "
              f"{D['u'][str(D['sm'][Q])]:+d} {D['xi'][str(Q)]} {D['xi'][str(D['sm'][Q])]} "
              f"{rf if rf is None else f'{rf:+d}'} {chisA if chisA is None else f'{chisA:+d}'} "
              f"{chit if chit is None else f'{chit:+d}'} {chitg:+d}")
