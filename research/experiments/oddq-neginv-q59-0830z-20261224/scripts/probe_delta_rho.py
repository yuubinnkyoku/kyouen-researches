"""Delta-level probe of the row involution rho (0830z fastlane, addendum).

For small q, builds the geometry and tests class-level laws for
Delta(j, i) = nmat[orb(i)][j] - nmat[orb(i+q+1)][j] under:
  - the class half-period shift i -> i+h,
  - the row involution rho(j) := row with tau_{rho(j)} = s(tau_j)
    (s = pair shift by h).

Candidates:
  L1  Delta(rho(j), i) = eps_j * Delta(j, i+h) with eps_j row-only?
  L2  Delta(rho(j), i) * Delta(j, i+h) constant in i (per j)?
  L3  Delta(rho(j), i) * Delta(j, i)   constant in i (per j)?
  L4  Delta(j, i+h) * Delta(j, i)      constant in i (per j)?
  L5  same as L1..L4 at the chi/Delta//2 (half-bit) level.

Run: python3 scripts/probe_delta_rho.py [q ...]
"""
import sys, json
sys.path.insert(0, 'scripts')

from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def probe(q):
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    d = st['d']; ncls = q + 1; h = ncls // 2; n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    asym_pairs = st['asym_pairs']
    tau_of = {a: None for (a, b) in asym_pairs}

    # tangent pair per asym rep row (same rule as cprime_data)
    pair_of = {i: min(i, (d - i) % ncls) for i in range(ncls)}
    tang_cls = {}
    for (a, b) in asym_pairs:
        j = a
        ones = [i for i in range(ncls)
                if (nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]) == 1]
        tang_cls[(a, b)] = pair_of[ones[0]]
    tau = {a: tang_cls[(a, b)] for (a, b) in asym_pairs}

    def s(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    row_by_tau = {tau[a]: a for (a, b) in asym_pairs}
    rho = {a: row_by_tau[s(tau[a])] for (a, b) in asym_pairs}

    def Delta(j, i):
        return nmat[lab2orb[i]][j] - nmat[lab2orb[(i + q + 1) % n_po]][j]

    out = {'q': q, 'h': h, 'd': d}
    # rho involution + fixed rows
    out['rho_involution'] = all(rho[rho[a]] == a for a in rho)
    out['rho_fixed'] = sorted(a for a in rho if rho[a] == a)
    L = {k: True for k in ('L1', 'L2', 'L3', 'L4')}
    L1_signs = {}
    for (a, b) in asym_pairs:
        j = a; rj = rho[a]
        prodL2 = set(); prodL3 = set(); prodL4 = set()
        sign = None
        for i in range(ncls):
            Dj = Delta(j, i)
            Drj = Delta(rj, i)
            Djs = Delta(j, (i + h) % ncls)
            # L1: Drj == eps * Djs
            if Drj != Djs and Drj != -Djs:
                L['L1'] = False
            else:
                sg = 1 if Drj == Djs else -1
                if sign is None:
                    sign = sg
                elif sg != sign:
                    L['L1'] = False
            prodL2.add(Drj * Djs)
            prodL3.add(Drj * Dj)
            prodL4.add(Djs * Dj)
        if len(prodL2) > 1: L['L2'] = False
        if len(prodL3) > 1: L['L3'] = False
        if len(prodL4) > 1: L['L4'] = False
        L1_signs[j] = sign
    out.update(L)
    out['L1_row_signs'] = {str(k): v for k, v in L1_signs.items()}
    # distribution of the row signs
    out['L1_sign_counts'] = {str(v): sum(1 for x in L1_signs.values() if x == v)
                             for v in set(L1_signs.values())}
    return out


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 19]
    res = []
    for q in qs:
        r = probe(q)
        res.append(r)
        print(json.dumps({k: v for k, v in r.items() if k != 'L1_row_signs'}))
    with open('outputs/probe_delta_rho.json', 'w') as f:
        json.dump(res, f, indent=1)
    print('saved outputs/probe_delta_rho.json')


main()
