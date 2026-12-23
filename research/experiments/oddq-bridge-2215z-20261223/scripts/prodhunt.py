"""
Delta-product structure hunt: is delta_{P,j} * delta_{Q,j} a function of
the secant-class selection bits (alpha, beta) = (c_P(j)==i_P, c_Q(j)==i_Q)?

Row structure (asym rep j, tau_j not in S):
  sum_{P in S} 2*delta_{P,j} * z_{c_P(j)} = 0
For |S|=2 this is a constraint  z_{c_P(j)} = -delta_P delta_Q z_{c_Q(j)}.
If s_j := -delta_{P,j}*delta_{Q,j} is a function g(alpha_j, beta_j), the
|S|=2 kill reduces to combinatorics of the S8 character formula.
"""
import sys
import json
from itertools import combinations

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def build(q):
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    tau = M['tau']; g2 = M['g2']
    fadd, fsub, trace_K = M['fadd'], M['fsub'], M['trace_K']
    tau_K = F._pow(g2, (q + 1) // 2)
    m2 = F.mul(F.mul(tau, tau), F.mul(tau_K, tau_K))
    inv2 = (q + 1) // 2
    ncls = q + 1
    d = st['d']
    n_po = 2 * (q + 1)
    h = ncls // 2
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    def line_t(u, v):
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        return (trace_K(Gk) * inv2) % q

    asym_pairs = st['asym_pairs']
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    # t_P, eps_P
    tP = {}; epsP = {}
    chi2 = chi(q, 2)
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        a_ = F.mul(m2, sP)
        b_ = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a_, b_)
        tP[i] = ((q - sm) % q * inv2) % q
        w = F._pow(sP, (q + 1) // 2)
        epsP[i] = chi2 * (1 if w == 1 else -1)
    # per asym rep: t_j, tangent pair, Delta table, secant info
    reps = {}
    for (a, b) in asym_pairs:
        j = a
        li = rep_line[j]
        u = point_list[line_list[li][0]]; v = point_list[line_list[li][1]]
        t_j = line_t(u, v)
        Delta = {}
        prof = {}
        for i in range(ncls):
            Delta[i] = nmat[lab2orb[i]][j] - nmat[lab2orb[(i + q + 1) % n_po]][j]
            prof[i] = nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]
        ones = [i for i in range(ncls) if prof[i] == 1]
        tau_j = min(ones[0], (d - ones[0]) % ncls)
        # secant pair -> (class c, delta)
        sec = {}
        for i in pair_reps:
            i2 = (d - i) % ncls
            if prof[i] == 2:
                sec[i] = (i, Delta[i] // 2)
            elif prof[i2] == 2:
                sec[i] = (i2, Delta[i2] // 2)
        # tangent orbit signs
        tang_sign = {ones[0]: Delta[ones[0]], ones[1]: Delta[ones[1]]}
        reps[j] = {'t': t_j, 'tau': tau_j, 'sec': sec, 'tang_sign': tang_sign,
                   'tang_cls': ones}
    return {'q': q, 'd': d, 'h': h, 'tP': tP, 'epsP': epsP, 'reps': reps,
            'pair_reps': pair_reps}


def hunt(qs):
    results = []
    for q in qs:
        B = build(q)
        reps = B['reps']; tP = B['tP']; epsP = B['epsP']
        pair_reps = B['pair_reps']
        # s = -delta_P delta_Q as a function of (alpha, beta)?
        # alpha_j = 1 iff c_P(j) == i_P (the pair-rep class)
        table = {}   # (alpha, beta) -> set of s values
        rows = []
        for (P, Q) in combinations(pair_reps, 2):
            for j, r in reps.items():
                if r['tau'] in (P, Q):
                    continue
                if P not in r['sec'] or Q not in r['sec']:
                    continue
                cP, dP = r['sec'][P]
                cQ, dQ = r['sec'][Q]
                alpha = 1 if cP == P else 0
                beta = 1 if cQ == Q else 0
                s = -dP * dQ
                table.setdefault((alpha, beta), set()).add(s)
                rows.append({'P': P, 'Q': Q, 'j': j, 'tj': r['t'],
                             'tP': tP[P], 'tQ': tP[Q], 'epsP': epsP[P],
                             'epsQ': epsP[Q], 'alpha': alpha, 'beta': beta,
                             's': s})
        func_ok = all(len(v) == 1 for v in table.values())
        g = {k: sorted(v)[0] for k, v in table.items()} if func_ok else None
        # also test: s as function of (chi(tj-tP), chi(tj-tQ))
        table2 = {}
        for row in rows:
            chP = chi(q, (row['tj'] - row['tP']) % q)
            chQ = chi(q, (row['tj'] - row['tQ']) % q)
            table2.setdefault((chP, chQ), set()).add(row['s'])
        func2_ok = all(len(v) == 1 for v in table2.values())
        res = {'q': q, 'n_rows': len(rows), 's_of_alpha_beta_ok': func_ok,
               'g': g,
               's_of_chi_ok': func2_ok,
               'table': {str(k): sorted(v) for k, v in table.items()},
               'table2': {str(k): sorted(v) for k, v in table2.items()}}
        # violations detail
        if not func_ok:
            viol = [row for row in rows
                    if len(table[(row['alpha'], row['beta'])]) > 1]
            res['viol_examples'] = viol[:5]
        print(f"q={q}: rows={len(rows)} s=f(alpha,beta)? {func_ok} g={g} "
              f"s=f(chi,chi)? {func2_ok}")
        if not func_ok:
            for v in res.get('viol_examples', []):
                print("   viol:", v)
        results.append(res)
        json.dump(rows, open(f'outputs/prows_q{q}.json', 'w'))
    return results


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13]
    res = hunt(qs)
    json.dump(res, open('outputs/prodhunt.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
