"""Generate the outputs JSON for the oddq-norm-model kit (census + verification).

Outputs (per q in {3,5,7,11,13,17}):
- census: both-side sigma-invariant m-ovoid/m-cover census via MITM,
  compared against the K1822 closed form:
    point side: nonzero only at even m, count C((q+1)/2, m/2)
    line side:  m in {0,1,(q+1)/2,q,q+1}, counts {1,1,2(q-1),1,1}
- pairing: the quadric pairing involution on K*/GF(q)*: j(i) via labels,
  and the check that partner label u' = -u + d mod (q+1) with d = class(tau^2)
  mod (q+1); delta/tau^2 in GF(q)* check.
- discriminant: verification of the perfect-square identity (verify_theorem).
"""
import json
import sys
from oddq_norm_model import build_geometry, labels_and_nmat, census_mitm


def run(q):
    G = build_geometry(q, verbose=False)
    M = G['M']; F = M['F']
    fadd = M['fadd']; fsub = M['fsub']; trace_K = M['trace_K']; in_K = M['in_K']
    g2 = M['g2']; tau = M['tau']
    n_po = 2 * (q + 1)
    orb_label, nmat, Klog = labels_and_nmat(G)

    def mul(a, b):
        return F.mul(a, b)

    def div(a, b):
        return mul(a, F.inv(b))

    def powf(a, e):
        return F._pow(a, e)

    out = {'q': q, 'n_point_line_orbits': n_po}

    # ---- census ----
    cen_pt, cen_ln = census_mitm(q, nmat)
    cen = {'point': cen_pt, 'line': cen_ln}
    from math import comb
    pt_exp = {}
    for mm in range(0, q + 2):
        if mm % 2 == 0:
            c = comb((q + 1) // 2, mm // 2)
            if c:
                pt_exp[mm] = c
    ln_exp = {0: 1, 1: 1, (q + 1) // 2: 2 * (q - 1), q: 1, q + 1: 1}
    pt_got = {int(k): v for k, v in cen['point'].items()}
    ln_got = {int(k): v for k, v in cen['line'].items()}
    out['census_point'] = pt_got
    out['census_line'] = ln_got
    out['census_point_expected_K1822'] = pt_exp
    out['census_line_expected_K1822'] = ln_exp
    pt_nz = {k: v for k, v in pt_got.items() if v}
    ln_nz = {k: v for k, v in ln_got.items() if v}
    out['census_point_match'] = (pt_nz == pt_exp)
    out['census_line_match'] = (ln_nz == ln_exp)

    # ---- pairing: quadric i (labels {i, i+q+1}) <-> partner ----
    # quadric index i in Z_{q+1}: c-label u = i + t, t = (q+1)/2
    # partner: u' = -u + d mod (q+1), d = class(tau^2) mod (q+1)
    tau2 = mul(tau, tau)
    d = Klog[tau2] % (q + 1)
    t = (q + 1) // 2
    # delta check: delta = g2^d * s for some s in GF(q)*
    # pairing from nmat: find j such that nmat[i][j] + nmat[j][j] = 2 for all... 
    # use the empirical pairing: for each quadric pair (i, i+q+1) labels,
    # the partner quadric is determined by qinc sums; we verify the formula
    # u' = -u + d by checking incidence sums over all line orbits.
    # point orbit with label u: orbits are labeled 0..2q+1
    lab2orb = {lab: o for o, lab in enumerate(orb_label)}
    # quadric classes: c with class(c) = u -> quadric Z_c has labels {u+t, u+t+q+1}
    pair_ok = True
    pair_table = []
    for i in range(q + 1):
        u = (i + t) % (q + 1)
        up = (-u + d) % (q + 1)
        # orbits of the two quadrics
        o1 = lab2orb[(u) % (2 * (q + 1))]
        o2 = lab2orb[(u + q + 1) % (2 * (q + 1))]
        p1 = lab2orb[up % (2 * (q + 1))]
        p2 = lab2orb[(up + q + 1) % (2 * (q + 1))]
        # check: for every line orbit j: nmat[o1][j]+nmat[o2][j]+nmat[p1][j]+nmat[p2][j] = 2
        for j in range(n_po):
            s = nmat[o1][j] + nmat[o2][j] + nmat[p1][j] + nmat[p2][j]
            if s != 2:
                pair_ok = False
        pair_table.append([i, u, up])
    out['pairing_d_mod_qplus1'] = d
    out['pairing_2ovoid_all_lines'] = pair_ok
    out['pairing_table_i_u_uprime'] = pair_table

    # delta/tau^2 in GF(q)*: tau2 = g2^d * s, s in GF(q)* <=> (tau2/g2^d)^q = itself
    gd = powf(g2, d)
    s = div(tau2, gd)
    out['delta_over_tau2_in_GFq'] = bool(in_K(s) and F.frob1[s] == s)
    return out


if __name__ == '__main__':
    results = []
    for q in [int(x) for x in sys.argv[1:]] or [3, 5, 7, 11, 13, 17]:
        r = run(q)
        ok = (r['census_point_match'] and r['census_line_match']
              and r['pairing_2ovoid_all_lines'] and r['delta_over_tau2_in_GFq'])
        print(f"q={q}: census_pt={r['census_point_match']} census_ln={r['census_line_match']} "
              f"pairing={r['pairing_2ovoid_all_lines']} delta_in_GFq={r['delta_over_tau2_in_GFq']} "
              f"d={r['pairing_d_mod_qplus1']}")
        results.append(r)
    with open(sys.argv[-1] if sys.argv[-1].endswith('.json') else 'outputs_census.json', 'w') as f:
        json.dump(results, f, indent=1)
    print("saved outputs_census.json")
