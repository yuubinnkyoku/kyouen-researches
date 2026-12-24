"""
Tangent t-value closure verification (2350z fastlane, K3109 -> proved).

Context: K3109 (tangent t-value conjecture, published 2215z as
conjectured) is a direct corollary of K3052 Thm B + K3071 Lem 2.2 /
Thm 2.3 / Cor 2.4 / Thm 4.1 (all proved): profile_L(i) - 1 =
eps_P chi_q(t(L) - t_P) gives profile = 1 iff t(L) = t_P, i.e. the
tangent classes of L are exactly {i : t_P(i) = t(L)}, which is K3109's
t_P(tau_j) = t_j with all its corollaries. This script is the
independent numeric check of that closure chain, re-derived here via
the GF(q) trace-form discriminant (a route independent of the
K-valued D_c route of K3051/K3071):

For every non-spread totally isotropic line l with normalized basis
(u, v2)  (m(u,v2) = tau*tau_K), writing
    n  = u^{q^2} v2 + u v2^{q^2},  Nu = u^{q^2+1}, Nv = v2^{q^2+1},
    t(l) = Tr_{K/GF(q)}(n n^q - 4 Nu Nv^q)/2                (line t-value),
    c_i = g2^{i+h},  h = (q+1)/2                             (class rep),
    t_P(i) = Tr_{K/GF(q)}(m^2 zeta^i)/2,  zeta = g2^{q-1}   (pair t-value),
    disc_i(l) = Tr(n/c_i)^2 - 4 Tr(Nu/c_i) Tr(Nv/c_i)
              = discriminant of the binary quadratic
                Tr((Nu r^2 + n r s + Nv s^2)/c_i) on P^1(GF(q)),
whose projective zero set is exactly  l cap (class i):

    (D)   disc_i(l) * N(c_i) == 2*( t(l) - t_P(i) )   in GF(q)
          (equivalent to K3051 (2.3) / K3071 Lem 2.2 phi_t(s_P) =
           2(t - t_P) s_P, in the trace-form normalization).

Checks (all non-spread line orbits, all classes):
  (D)  exact identity above.
  (T1) tangent classes of l  ==  { i : t_P(i) = t(l) }  (profile[i] == 1)
       == K3071 Thm 2.3 "profile - 1 = 0" / K3109 main claim.
  (T2) profile formula: profile[i] == 2*[chi(disc_i)=+1] + [disc_i==0]
       == K3071 Thm 2.3 character formula (exact version).
  (T3) twin rep lines have no tangent class; asym tangent set = {i, d-i}
       pair with t_P(i) = t(l)  (K3109 corollaries, K3052 Thm B).
  (T4) t(l) is independent of the normalized basis choice (K3071 Lem 1.1).
  Plus: t_P pair invariance, t_P convention cross-check vs delta_probe,
        {t_P} == {t : asym lines} (K3071 Thm 4.1), twin/asym disjointness.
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


def probe(q):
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
    kappa = F.mul(tau_K, tau_K)
    beta_g = F.mul(tau, tau)
    m2 = F.mul(beta_g, kappa)          # m^2 = tau^2 tau_K^2  (in K)
    zeta = F._pow(g2, q - 1)
    inv2 = (q + 1) // 2
    d = st['d']
    ncls = q + 1
    h = ncls // 2
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']
    spread = st['spread']

    Nm2 = F.mul(m2, F.frob(m2))
    assert Nm2 < q

    # t_P(i) = Tr(m^2 zeta^i)/2, pair-invariant; cross-check vs delta_probe form
    tP = {}
    for i in range(ncls):
        zi = F._pow(zeta, i)
        tP[i] = (trace_K(F.mul(m2, zi)) * inv2) % q
    # pair invariance Tr(m^2 zeta^i) = Tr(m^2 zeta^{d-i})
    for i in range(ncls):
        assert tP[i] == tP[(d - i) % ncls], ("pair invariance", q, i)
    # cross-check with delta_probe's tP convention (uc = i+h, minus sign)
    for i in range(0, ncls, 1):
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        a_ = F.mul(m2, sP)
        b_ = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a_, b_)
        tp_alt = ((q - sm) % q * inv2) % q
        assert tp_alt == tP[i], ("tP convention", q, i, tp_alt, tP[i])

    def norm_basis_from(u0, v0):
        m = fsub(F.mul(F.frob2[u0], v0), F.mul(u0, F.frob2[v0]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        return u0, F.mul(v0, F.inv(s))

    def line_data(u, v2):
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        t = (trace_K(Gk) * inv2) % q
        return n, Nu, Nv, t

    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    # class reps and norms
    c_cls = [F._pow(g2, (i + h) % ncls) for i in range(ncls)]
    Nc = [F._pow(c, q + 1) for c in c_cls]
    for x in Nc:
        assert x < q

    D_identity_all = True
    T1_all = True
    T2_all = True
    T3_all = True
    T4_all = True
    n_lines = 0
    twin_t = set()
    asym_t = set()
    tang_sets = {}
    for j in range(n_po):
        if spread[j]:
            continue
        li = rep_line[j]
        lp = line_list[li]
        u = point_list[lp[0]]; v = point_list[lp[1]]
        u, v2 = norm_basis_from(u, v)
        n, Nu, Nv, t = line_data(u, v2)
        # (T4) second base point
        u3 = point_list[lp[2]]
        u3b, v3b = norm_basis_from(u3, point_list[lp[0]])
        _, _, _, t_alt = line_data(u3b, v3b)
        if t_alt != t:
            T4_all = False
        # ground-truth profile
        prof = [nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]
                for i in range(ncls)]
        # per-class disc identity + tangent characterization + profile formula
        tang_true = set()
        tang_tP = set()
        for i in range(ncls):
            c = c_cls[i]
            A = trace_K(F.mul(Nu, F.inv(c)))
            B = trace_K(F.mul(n, F.inv(c)))
            C = trace_K(F.mul(Nv, F.inv(c)))
            disc = (B * B - 4 * A * C) % q
            lhs = (disc * Nc[i]) % q
            rhs = (2 * (t - tP[i])) % q
            if lhs != rhs:
                D_identity_all = False
            ch = chi(q, disc)
            pred = (2 if ch == 1 else 0) + (1 if disc == 0 else 0)
            if pred != prof[i]:
                T2_all = False
            if prof[i] == 1:
                tang_true.add(i)
            if tP[i] == t:
                tang_tP.add(i)
        if tang_true != tang_tP:
            T1_all = False
        # (T3) twin/asym structure
        is_twin = st['twin'][j]
        if is_twin:
            if tang_true:
                T3_all = False
            twin_t.add(t)
        else:
            if not tang_true or len(tang_true) != 2:
                T3_all = False
            else:
                a, b = sorted(tang_true)
                if b != (d - a) % ncls:
                    T3_all = False
            asym_t.add(t)
        tang_sets[j] = sorted(tang_true)
        n_lines += 1

    # set-level consequences: {t_P} = asym t-values, twin t disjoint
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    tP_set = {tP[i] for i in pair_reps}
    set_eq = (tP_set == asym_t)
    disjoint = twin_t.isdisjoint(tP_set)
    # distinctness of t over asym lines (unique matching)
    out = {
        'q': q, 'n_lines_checked': n_lines,
        'D_identity_all': D_identity_all,
        'T1_tangent_eq_tP': T1_all,
        'T2_profile_formula': T2_all,
        'T3_twin_asym_structure': T3_all,
        'T4_basis_indep_t': T4_all,
        'tP_set_eq_asym_t': set_eq,
        'twin_t_disjoint_tP': disjoint,
        'n_twin_lines': len(twin_t), 'n_asym_lines': len(asym_t),
        'tP_distinct_pairs': len(tP_set) == len(pair_reps),
        'time': round(time.time() - t0, 1),
    }
    ok = all(v for k, v in out.items() if isinstance(v, bool))
    print(f"q={q}: lines={n_lines} D={D_identity_all} T1={T1_all} "
          f"T2={T2_all} T3={T3_all} T4={T4_all} setEq={set_eq} "
          f"disj={disjoint} ({out['time']}s) {'ALL PASS' if ok else 'FAIL'}",
          flush=True)
    return out, tang_sets, tP


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19]
    results = []
    detail = {}
    for q in qs:
        out, tang_sets, tP = probe(q)
        results.append(out)
        detail[q] = {'tang_sets': {str(k): v for k, v in tang_sets.items()},
                     'tP': {str(k): v for k, v in tP.items()}}
    outname = 'outputs/disc_identity_main.json' if max(qs) <= 19 else 'outputs/disc_identity.json'
    with open(outname, 'w') as f:
        json.dump({'summary': results, 'detail': detail}, f, indent=1)
    print('saved ' + outname)


if __name__ == '__main__':
    main()
