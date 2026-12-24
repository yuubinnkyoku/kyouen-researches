#!/usr/bin/env python3
"""Comprehensive pair-factor search with enriched pool (incl. tangent-row data)."""
import sys, itertools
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
                   tau_of=tau_of, dv=r['delta_vals'], vh=r['vhat_vals'])

def pair_pool(q):
    D = DATA[q]; r = D['r']; pairs = D['pairs']; u = D['u']; xi = D['xi']; tgl = D['tgl']
    sm = D['sm']; h = D['h']; d = D['d']; ncls = D['ncls']; rQ = D['rQ']
    LDd = D['LDd']; clsY = D['clsY']; sig = D['sig']; dv = D['dv']; vh = D['vh']
    P = {}
    P['(-1)^Q'] = {Q: sgn(Q) for Q in pairs}
    P['(-1)^sQ'] = {Q: sgn(sm[Q]) for Q in pairs}
    P['u[Q]'] = {Q: u[str(Q)] for Q in pairs}
    P['u[sQ]'] = {Q: u[str(sm[Q])] for Q in pairs}
    P['(-1)^xi(Q)'] = {Q: sgn(xi[str(Q)]) for Q in pairs}
    P['(-1)^xi(sQ)'] = {Q: sgn(xi[str(sm[Q])]) for Q in pairs}
    P['(-1)^[Q<h]'] = {Q: -1 if Q < h else 1 for Q in pairs}
    P['(-1)^[dQ<h]'] = {Q: -1 if (d - Q) % ncls < h else 1 for Q in pairs}
    P['(-1)^(d-Q)'] = {Q: sgn((d - Q) % ncls) for Q in pairs}
    P['chi(t[Q])'] = {Q: chi(q, tgl[str(Q)]) for Q in pairs}
    P['chi(t[dQ])'] = {Q: chi(q, tgl[str((d - Q) % ncls)]) for Q in pairs}
    P['chN'] = {Q: r['chN'] for Q in pairs}
    def rdata(f):
        return {Q: (f(rQ[Q], Q) if Q in rQ else None) for Q in pairs}
    P['RF(rQ)'] = rdata(lambda a, Q: (-1 if sig[str(a)] == 'swap' else 1) * sgn(clsY[str(a)][0]))
    P['(-1)^clsY1(rQ)'] = rdata(lambda a, Q: sgn(clsY[str(a)][0]))
    P['(-1)^flip(rQ)'] = rdata(lambda a, Q: -1 if sig[str(a)] == 'swap' else 1)
    P['chi(A(rQ))'] = rdata(lambda a, Q: chi(q, LDd[str(a)]['A']))
    P['chi(t(rQ))'] = rdata(lambda a, Q: chi(q, LDd[str(a)]['t']))
    P['chi(s(rQ))'] = rdata(lambda a, Q: chi(q, LDd[str(a)]['s']))
    P['delta(rQ,Q)'] = rdata(lambda a, Q: dv[f"{a}|{Q}"])
    P['vhat(rQ,Q)'] = rdata(lambda a, Q: vh[f"{a}|{Q}"])
    P['vhat(rQ,dQ)'] = rdata(lambda a, Q: vh[f"{a}|{(d-Q)%ncls}"])
    return P

def fit_all(target_get, maxk=4):
    names = list(pair_pool(QS[0]))
    results = []
    for k in range(1, maxk + 1):
        for comb in itertools.combinations(names, k):
            signs = []; ok = True
            for q in QS:
                pool = pair_pool(q); tgt = target_get(q)
                prod0 = None; this_ok = True
                for kk, tv in tgt.items():
                    v = 1
                    for nm in comb:
                        fv = pool[nm][kk]
                        if fv is None: this_ok = False; break
                        v *= fv
                    if not this_ok: break
                    if prod0 is None: prod0 = tv * v
                    elif tv * v != prod0: this_ok = False; break
                if not this_ok: ok = False; break
                signs.append(prod0)
            if ok:
                results.append((comb, signs))
    return results

res = fit_all(lambda q: DATA[q]['G'])
print(f"total fits: {len(res)}")
for comb, signs in res[:40]:
    print(" ", comb, signs)
