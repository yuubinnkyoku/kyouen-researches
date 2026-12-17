#!/usr/bin/env python3
"""K2560 first-achiever support theorem + K2559 loophole correction: machine verification.

Checks (all self-contained, no network):
  A. Domination formula: for p≡3 mod 4, gcd(p,q0)=1, p^2|M:
       ncut5min(p^2 M') = p*ncut5min(M') - (p-1)
  B. p≡3 mod 4, p|q0, p^2|M  =>  M has no primitive class mod q0.
  C. 4|M: odd q0 => ncut5min(4M') = 2*ncut5min(M') - 1;
          even q0 => no primitive class.
  D. Support family: every first-witness M (published tables q0=1..100)
     and every minM (K2544 complete table) has no prime ≡3 mod 4 and v2<=1.
  E. Loophole dichotomy: for every q0=3..64, min over minM primitive
     classes of ncut5 lies in {first(q0), nfull*(q0)}; the loophole set
     (minM does not achieve first) is computed directly.

Class framework (K2543/K2544): reps(M) = integer (x,y) with x^2+y^2=M;
classes group reps by residue mod q0; primitive iff gcd(rho_x,rho_y,q0)=1;
class points are (z+w0)/q0; ncut5 = min over 5-subsets of (max range + 1).
"""
import json, sys
from math import isqrt, gcd
from itertools import combinations

def reps(M):
    r = isqrt(M); out = []
    for x in range(-r, r+1):
        y2 = M - x*x
        if y2 < 0: continue
        y = isqrt(y2)
        if y*y == y2:
            out.append((x, y))
            if y != 0: out.append((x, -y))
    return sorted(set(out))

def classes_of(M, q0):
    zs = reps(M)
    groups = {}
    for z in zs:
        groups.setdefault((z[0] % q0, z[1] % q0), []).append(z)
    out = []
    for r, gz in sorted(groups.items()):
        if len(gz) < 5: continue
        if gcd(gcd(r[0], r[1]), q0) != 1: continue
        w0 = ((-r[0]) % q0, (-r[1]) % q0)
        pts = [((z[0]+w0[0])//q0, (z[1]+w0[1])//q0) for z in gz]
        out.append((r, pts))
    return out

def ncut5_of(pts):
    best = 10**9
    n = len(pts)
    for T in combinations(range(n), 5):
        tx = [pts[i][0] for i in T]; ty = [pts[i][1] for i in T]
        s = max(max(tx)-min(tx), max(ty)-min(ty)) + 1
        if s < best: best = s
    return best

def ncut5min(M, q0):
    cs = classes_of(M, q0)
    if not cs: return None
    return min(ncut5_of(pts) for _, pts in cs)

def factorint(n):
    f = {}
    d = 2
    while d*d <= n:
        while n % d == 0: f[d] = f.get(d,0)+1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n,0)+1
    return f

def main():
    # usage: verify_support.py <nfull-audit.json> <first-table-1-80.json> <first-table-81-100.json> <outdir>
    args = sys.argv[1:]
    nf = json.load(open(args[0]))
    t80 = json.load(open(args[1]))['rows']
    t100 = json.load(open(args[2]))['rows']
    outdir = args[3] if len(args) > 3 else '.'
    minM_of = {r['q0']: r['minM'] for r in nf['results']}
    first_of = {r['q0']: r['first'] for r in t80 + t100}
    res = {'title': 'K2560/K2559 support-theorem and loophole verification'}

    # A. domination formula
    a_ok = a_tot = 0; a_fails = []
    for q0 in sorted(minM_of):
        if q0 % 2 == 0: continue
        Mp = minM_of[q0]
        for p in [3, 7, 11, 19, 23]:
            if q0 % p == 0: continue
            n1 = ncut5min(Mp, q0)
            if n1 is None: continue
            n2 = ncut5min(p*p*Mp, q0)
            a_tot += 1
            if n2 == p*n1 - (p-1): a_ok += 1
            else: a_fails.append({'q0': q0, 'p': p, 'M': Mp, 'n1': n1, 'n2': n2})
    res['A_domination'] = {'ok': a_ok, 'total': a_tot, 'fails': a_fails}

    # B. p|q0 => no primitive classes for p^2|M (p≡3 mod 4 only)
    b_ok = b_tot = 0; b_fails = []
    for q0, p in [(9,3),(21,3),(21,7),(7,7),(63,3),(63,7),(33,3),(33,11),(39,3),(51,3),(57,3),(27,3)]:
        if q0 not in minM_of: continue
        cs = classes_of(p*p*minM_of[q0], q0)
        b_tot += 1
        if len(cs) == 0: b_ok += 1
        else: b_fails.append({'q0': q0, 'p': p, 'nClasses': len(cs)})
    res['B_pDividesQ0'] = {'ok': b_ok, 'total': b_tot, 'fails': b_fails}

    # C. 4|M
    c_ok = c_tot = 0; c_fails = []
    for q0 in [5, 9, 13, 21, 25, 41, 45, 53]:
        Mp = minM_of[q0]
        n1 = ncut5min(Mp, q0); n2 = ncut5min(4*Mp, q0)
        c_tot += 1
        if n2 == 2*n1 - 1: c_ok += 1
        else: c_fails.append({'q0': q0, 'n1': n1, 'n2': n2})
    res['C_odd_q0_4domination'] = {'ok': c_ok, 'total': c_tot, 'fails': c_fails}
    d_ok = d_tot = 0; d_fails = []
    for q0 in [q for q in sorted(minM_of) if q % 2 == 0]:
        cs = classes_of(4*minM_of[q0], q0)
        d_tot += 1
        if len(cs) == 0: d_ok += 1
        else: d_fails.append({'q0': q0, 'nClasses': len(cs)})
    res['C_even_q0_4nonprimitive'] = {'ok': d_ok, 'total': d_tot, 'fails': d_fails}

    # D. support family on published witnesses and minM
    e_bad = []
    n_wit = 0
    v2dist = {}
    for r in t80 + t100:
        M = r.get('witnessM')
        if not M: continue
        if isinstance(M, list): M = M[0]
        n_wit += 1
        f = factorint(M)
        v2 = f.get(2, 0)
        v2dist[v2] = v2dist.get(v2, 0) + 1
        p3 = [p for p in f if p % 4 == 3]
        if p3 or v2 >= 2: e_bad.append({'q0': r['q0'], 'M': M, 'f': f})
    m_bad = []
    for q0, M in sorted(minM_of.items()):
        f = factorint(M)
        p3 = [p for p in f if p % 4 == 3]
        if p3 or f.get(2, 0) >= 2: m_bad.append({'q0': q0, 'M': M, 'f': f})
    res['D_supportFamily'] = {'witnessesChecked': n_wit, 'witnessViolations': e_bad,
                              'witnessV2dist': v2dist, 'minMChecked': len(minM_of), 'minMViolations': m_bad}

    # E. loophole dichotomy (direct computation on minM classes)
    dich = []; loopholes = []
    for r in nf['results']:
        q0 = r['q0']
        cs = classes_of(r['minM'], q0)
        vals = [(ncut5_of(pts), len(pts)) for _, pts in cs]
        ncut5m = min(v[0] for v in vals)
        first = first_of[q0]
        ach = ncut5m == first
        eqnf = ncut5m == r['nfull_star']
        dich.append({'q0': q0, 'minM': r['minM'], 'ncut5minM': ncut5m,
                     'first': first, 'nfull_star': r['nfull_star'],
                     'achievesFirst': ach, 'equalsNfull': eqnf})
        if not ach: loopholes.append(q0)
    viol = [d for d in dich if not (d['achievesFirst'] or d['equalsNfull'])]
    res['E_dichotomy'] = {'n': len(dich), 'violations': viol, 'loopholeSet': sorted(loopholes)}
    res['rows'] = dich
    json.dump(res, open(outdir + '/support-check.json', 'w'), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1))

if __name__ == '__main__':
    main()
