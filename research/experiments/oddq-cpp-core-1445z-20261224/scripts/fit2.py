#!/usr/bin/env python3
"""Cross-q consistent closed-form search for H(a,Q) = F(a)*G(Q)."""
import sys, itertools, json
sys.path.insert(0, '.')
from analyze_rank1 import analyze, s_map_of
from probe_t3proof import chi

def sgn(x): return 1 if x % 2 == 0 else -1

QS = [5, 7, 11, 13, 17, 19, 23]
DATA = {}
for q in QS:
    A = analyze(q)
    r = A['r']
    ncls = r['ncls']; h = r['h']; d = r['d']
    rows = r['rows']; pairs = r['pair_reps']
    sm = {P: s_map_of(P, h, d, ncls) for P in pairs}
    H = A['H']
    a0 = rows[0]
    Q0 = next(Q for (aa, Q) in H if aa == a0)
    F = {a: H[(a, Q0)] for (a, QQ) in H if QQ == Q0}
    G = {Q: H[(a0, Q)] * H[(a0, Q0)] for (aa, Q) in H if aa == a0}
    # row_by_tau inverse: tau_of[row] -> row; rQ = row with tau_of == Q
    tau_of = r['tau_of']
    rQ = {tau_of[a]: a for a in rows}
    LDd = r['LDd']; clsY = r['clsY']; sig = r['sig']; u = r['u_full']; xi = r['xi']; tgl = r['tgl']
    DATA[q] = dict(A=A, r=r, ncls=ncls, h=h, d=d, rows=rows, pairs=pairs, sm=sm,
                   H=H, F=F, G=G, rQ=rQ, LDd=LDd, clsY=clsY, sig=sig, u=u, xi=xi, tgl=tgl,
                   tang=r['tang_cls'], tau_of=tau_of, kap=r['kap_full'])

# structural prints
for q in QS:
    D = DATA[q]
    print(f"q={q} h={D['h']} d={D['d']} ncls={D['ncls']}")
    print("  s_map:", {P: D['sm'][P] for P in D['pairs']})
    print("  u:", D['u'])
    print("  u[P]u[sP]:", {P: D['u'][str(P)] * D['u'][str(D['sm'][P])] for P in D['pairs']})
    print("  xi:", D['xi'])

# candidate factor functions
def row_pool(q):
    D = DATA[q]; r = D['r']; rows = D['rows']; LDd = D['LDd']; clsY = D['clsY']
    sig = D['sig']; tang = D['tang']; tau_of = D['tau_of']
    pool = {}
    pool['chi(s)'] = {a: chi(q, LDd[str(a)]['s']) for a in rows}
    pool['chi(-s)'] = {a: chi(q, (-LDd[str(a)]['s']) % q) for a in rows}
    pool['chi(A)'] = {a: chi(q, LDd[str(a)]['A']) for a in rows}
    pool['chi(-A)'] = {a: chi(q, (-LDd[str(a)]['A']) % q) for a in rows}
    pool['chi(B)'] = {a: chi(q, LDd[str(a)]['B']) for a in rows}
    pool['chi(C)'] = {a: chi(q, LDd[str(a)]['C']) for a in rows}
    pool['chi(t)'] = {a: chi(q, LDd[str(a)]['t']) for a in rows}
    pool['(-1)^flip'] = {a: -1 if sig[str(a)] == 'swap' else 1 for a in rows}
    pool['(-1)^clsY1'] = {a: sgn(clsY[str(a)][0]) for a in rows}
    pool['(-1)^clsY2'] = {a: sgn(clsY[str(a)][1]) for a in rows}
    pool['(-1)^(clsY1+clsY2)'] = {a: sgn(clsY[str(a)][0] + clsY[str(a)][1]) for a in rows}
    pool['(-1)^tau'] = {a: sgn(tau_of[a]) for a in rows}
    pool['(-1)^tang0'] = {a: sgn(tang[str(a)][0]) for a in rows}
    pool['(-1)^tang1'] = {a: sgn(tang[str(a)][1]) for a in rows}
    pool['chN'] = {a: r['chN'] for a in rows}
    return pool

def pair_pool(q):
    D = DATA[q]; r = D['r']; pairs = D['pairs']; u = D['u']; xi = D['xi']; tgl = D['tgl']
    sm = D['sm']; h = D['h']; d = D['d']; ncls = D['ncls']; rQ = D['rQ']; LDd = D['LDd']; clsY = D['clsY']
    pool = {}
    pool['(-1)^P'] = {P: sgn(P) for P in pairs}
    pool['u[P]'] = {P: u[str(P)] for P in pairs}
    pool['u[sP]'] = {P: u[str(sm[P])] for P in pairs}
    pool['(-1)^xi(P)'] = {P: sgn(xi[str(P)]) for P in pairs}
    pool['(-1)^xi(sP)'] = {P: sgn(xi[str(sm[P])]) for P in pairs}
    pool['(-1)^[P<h]'] = {P: -1 if P < h else 1 for P in pairs}
    pool['(-1)^[dP<h]'] = {P: -1 if (d - P) % ncls < h else 1 for P in pairs}
    pool['(-1)^(d-P)'] = {P: sgn((d - P) % ncls) for P in pairs}
    pool['chi(t[P])'] = {P: chi(q, tgl[str(P)]) for P in pairs}
    pool['chi(t[dP])'] = {P: chi(q, tgl[str((d - P) % ncls)]) for P in pairs}
    pool['chN'] = {P: r['chN'] for P in pairs}
    # tangent-row data as pair data
    pool['chi(t(rQ))'] = {P: chi(q, LDd[str(rQ[P])]['t']) if P in rQ else None for P in pairs}
    pool['chi(s(rQ))'] = {P: chi(q, LDd[str(rQ[P])]['s']) if P in rQ else None for P in pairs}
    pool['chi(A(rQ))'] = {P: chi(q, LDd[str(rQ[P])]['A']) if P in rQ else None for P in pairs}
    pool['(-1)^clsY1(rQ)'] = {P: sgn(clsY[str(rQ[P])][0]) if P in rQ else None for P in pairs}
    return pool

def fit_all(target_get, pool_get, maxk=3):
    """find pool subsets whose product matches target up to SAME global sign per q,
    but require the subset works for every q; report per-q signs."""
    names = None
    for q in QS:
        pn = list(pool_get(q))
        if names is None: names = pn
    results = []
    for k in range(0, maxk + 1):
        for comb in itertools.combinations(names, k):
            signs = []
            ok = True
            for q in QS:
                pool = pool_get(q); tgt = target_get(q)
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

print("\n=== ROW factor F: candidates fitting all q (per-q global sign listed) ===")
for comb, signs in fit_all(lambda q: DATA[q]['F'], lambda q: row_pool(q)):
    print(" ", comb, signs)
print("\n=== PAIR factor G: candidates fitting all q ===")
for comb, signs in fit_all(lambda q: DATA[q]['G'], lambda q: pair_pool(q)):
    print(" ", comb, signs)
