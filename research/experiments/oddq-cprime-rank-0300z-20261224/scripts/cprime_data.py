"""
C' (z-kill) rigid system: full data extraction for structural analysis.

Extracts, per odd prime q, the complete combinatorial data of the rigid z-system:
  - pairs P (class pairs {i, d-i}) with (tP, epsP)
  - asymmetric rep rows j with (t_j, tangent pair tau_j, tangent classes, tangent Deltas)
  - per (row j, pair P != tau_j): selection bit sel (c_P(j) == i_P ?) and half-bit delta

Output: JSON with everything needed to study the kill mechanism without
re-running the geometry.
"""
import sys
import json
import time

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def extract(q, verbose=True):
    assert q % 2 == 1 and q > 2
    t0 = time.time()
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
    beta = F.mul(tau, tau)
    m2 = F.mul(beta, F.mul(tau_K, tau_K))
    inv2 = (q + 1) // 2
    d = st['d']
    ncls = q + 1
    h = ncls // 2
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']; point_orbit = G['point_orbit']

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

    asym_pairs = st['asym_pairs']; twin_pairs = st['twin_pairs']

    t_mpair = {}
    for (a, b) in asym_pairs + twin_pairs:
        li = rep_line[a]
        u, v = point_list[line_list[li][0]], point_list[line_list[li][1]]
        t_mpair[(a, b)] = line_t(u, v)

    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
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
    pair_of = {}
    for i in range(ncls):
        pair_of[i] = min(i, (d - i) % ncls)

    # tangent classes per asym rep + per-class Delta
    tang_cls = {}
    Delta = {}
    for (a, b) in asym_pairs + twin_pairs:
        j = a
        for i in range(ncls):
            dj = nmat[lab2orb[i]][j] - nmat[lab2orb[(i + q + 1) % n_po]][j]
            Delta[(j, i)] = dj
    for (a, b) in asym_pairs:
        j = a
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j] == 1]
        assert len(ones) == 2 and pair_of[ones[0]] == pair_of[ones[1]]
        tang_cls[(a, b)] = pair_of[ones[0]]

    # secant selection + delta per (row, pair)
    sec = {}   # (j, P) -> (sel, delta)  sel=+1 iff c_P(j)==i_P
    for (a, b) in asym_pairs:
        j = a
        for i in pair_reps:
            i2 = (d - i) % ncls
            pj1 = nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]
            pj2 = nmat[lab2orb[i2]][j] + nmat[lab2orb[(i2 + q + 1) % n_po]][j]
            if pj1 == 2:
                sec[(j, i)] = (1, Delta[(j, i)] // 2)
            elif pj2 == 2:
                sec[(j, i)] = (-1, Delta[(j, i2)] // 2)
            else:
                assert (a, b) in twin_pairs or pair_of[i] == tang_cls[(a, b)] or True
    # tangent delta info per (row, tangent pair)
    tang = {}
    for (a, b) in asym_pairs:
        j = a
        P = tang_cls[(a, b)]
        i1 = P; i2 = (d - P) % ncls
        tang[(j, P)] = (int(Delta[(j, i1)]), int(Delta[(j, i2)]))

    # sanity: asym rows have secant data for all pairs except tangent pair
    for (a, b) in asym_pairs:
        j = a
        for i in pair_reps:
            if i != tang_cls[(a, b)]:
                assert (j, i) in sec, (q, j, i)
                sel, dl = sec[(j, i)]
                assert abs(dl) == 1
            else:
                assert (j, i) not in sec

    out = {
        'q': q, 'd': d, 'h': h, 'ncls': ncls,
        'pairs': [{'P': i, 'i2': (d - i) % ncls, 'tP': tP[i], 'epsP': epsP[i]}
                  for i in pair_reps],
        'rows': [{'j': a, 't_j': t_mpair[(a, b)], 'tau': tang_cls[(a, b)],
                  'tang_D': tang[(a, tang_cls[(a, b)])]}
                 for (a, b) in asym_pairs],
        'sec': {f"{j}_{P}": [sel, dl] for (j, P), (sel, dl) in sec.items()},
        'twin_count': len(twin_pairs),
        'time': round(time.time() - t0, 1),
    }
    if verbose:
        print(f"q={q}: h={h} pairs, {len(asym_pairs)} asym rows, "
              f"{len(sec)} sec entries ({out['time']}s)", flush=True)
    return out


def main():
    args = sys.argv[1:]
    outpath = 'outputs/cprime_data.json'
    if args and args[0].endswith('.json'):
        outpath = args[0]
        args = args[1:]
    qs = [int(x) for x in args] or [3, 5, 7, 11, 13]
    results = []
    for q in qs:
        results.append(extract(q))
    with open(outpath, 'w') as f:
        json.dump(results, f)
    print("DONE", outpath)


if __name__ == '__main__':
    main()
