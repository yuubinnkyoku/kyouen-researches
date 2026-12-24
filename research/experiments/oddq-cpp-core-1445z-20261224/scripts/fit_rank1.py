#!/usr/bin/env python3
"""Fit closed forms for the rank-1 factors of H(a,Q) (sec-sector)."""
import sys, itertools
sys.path.insert(0, '.')
from analyze_rank1 import analyze, s_map_of
from probe_t3proof import chi

def sgn(x): return 1 if x % 2 == 0 else -1

def pool_pair(r, A):
    q = r['q']; ncls = r['ncls']; h = r['h']; d = r['d']
    pairs = r['pair_reps']; u = r['u_full']; xi = r['xi']; tgl = r['tgl']
    sm = {P: s_map_of(P, h, d, ncls) for P in pairs}
    pool = {}
    pool['(-1)^P'] = {P: sgn(P) for P in pairs}
    pool['u[P]'] = {P: u[str(P)] for P in pairs}
    pool['(-1)^xi(P)'] = {P: sgn(xi[str(P)]) for P in pairs}
    pool['(-1)^xi(sP)'] = {P: sgn(xi[str(sm[P])]) for P in pairs}
    pool['u[sP]'] = {P: u[str(sm[P])] for P in pairs}
    pool['(-1)^[P<h]'] = {P: -1 if P < h else 1 for P in pairs}
    pool['(-1)^[d-P mod ncls < h]'] = {P: -1 if (d-P) % ncls < h else 1 for P in pairs}
    pool['chi(t[P])'] = {P: chi(q, tgl[str(P)]) for P in pairs}
    pool['chi(t[d-P])'] = {P: chi(q, tgl[str((d-P) % ncls)]) for P in pairs}
    pool['chN'] = {P: r['chN'] for P in pairs}
    return pool, sm

def pool_row(r, A):
    q = r['q']
    rows = r['rows']; LDd = r['LDd']; clsY = r['clsY']; sig = r['sig']
    tau_of = r['tau_of']; tang = r['tang_cls']
    pool = {}
    pool['chi(s)'] = {a: chi(q, LDd[str(a)]['s']) for a in rows}
    pool['chi(A)'] = {a: chi(q, LDd[str(a)]['A']) for a in rows}
    pool['chi(B)'] = {a: chi(q, LDd[str(a)]['B']) for a in rows}
    pool['chi(C)'] = {a: chi(q, LDd[str(a)]['C']) for a in rows}
    pool['chi(-s)'] = {a: chi(q, q - LDd[str(a)]['s'] % q) for a in rows}
    pool['chi(-A)'] = {a: chi(q, q - LDd[str(a)]['A'] % q) for a in rows}
    pool['(-1)^flip'] = {a: -1 if sig[str(a)] == 'swap' else 1 for a in rows}
    pool['(-1)^clsY1'] = {a: sgn(clsY[str(a)][0]) for a in rows}
    pool['(-1)^clsY2'] = {a: sgn(clsY[str(a)][1]) for a in rows}
    pool['(-1)^tau'] = {a: sgn(tau_of[a]) for a in rows}
    pool['(-1)^tang0'] = {a: sgn(tang[str(a)][0]) for a in rows}
    pool['(-1)^tang1'] = {a: sgn(tang[str(a)][1]) for a in rows}
    pool['chi(t)'] = {a: chi(q, LDd[str(a)]['t']) for a in rows}
    pool['(-1)^[C=0]'] = {a: -1 if LDd[str(a)]['C'] % q == 0 else 1 for a in rows}
    pool['chN'] = {a: r['chN'] for a in rows}
    return pool

def fit(target, pool, name):
    """target: dict key->+-1. Find subsets of pool whose product matches target
    up to global sign. Returns list of (globalsign, [factors])."""
    keys = list(target)
    res = []
    names = list(pool)
    for k in range(0, 4):
        for comb in itertools.combinations(names, k):
            prod0 = None
            ok = True
            for kk in keys:
                v = 1
                for nm in comb:
                    v *= pool[nm][kk]
                if prod0 is None:
                    prod0 = target[kk] * v  # global sign
                elif target[kk] * v != prod0:
                    ok = False
                    break
            if ok:
                res.append((prod0, list(comb)))
    return res

if __name__ == '__main__':
    for q in [5, 7, 11, 13, 17, 19, 23]:
        A = analyze(q)
        r = A['r']
        rows = A['rows']; pairs = A['pairs']
        H = A['H']
        # factor H: pick base (a0,Q0) with sec entries
        sec_keys = [(a, Q) for (a, Q) in H]
        a0, Q0 = sec_keys[0]
        # ensure column Q0 has entries for all rows? not necessary; use ratio method:
        # f'(a) = H(a,Q0); g'(Q) = H(a0,Q)/H(a0,Q0)
        fp = {a: H[(a, Q0)] for (a, QQ) in H if QQ == Q0}
        gp = {Q: H[(a0, Q)] * H[(a0, Q0)] for (aa, Q) in H if aa == a0}
        # verify rank1 on covered grid
        bad = 0; tot = 0
        for (a1, Q1) in H:
            for (a2, Q2) in H:
                if (a1, Q2) in H and (a2, Q1) in H:
                    tot += 1
                    if H[(a1, Q1)] * H[(a2, Q2)] != H[(a1, Q2)] * H[(a2, Q1)]:
                        bad += 1
        pp, sm = pool_pair(r, A)
        pr = pool_row(r, A)
        # fit gp against pair pool (up to global sign)
        fits_g = fit(gp, pp, 'g')
        fits_f = fit(fp, pr, 'f')
        print(f"q={q} grid {bad}/{bad and tot or tot} ok; |fp|={len(fp)} |gp|={len(gp)}")
        print("  g fits:", fits_g[:6])
        print("  f fits:", fits_f[:6])
