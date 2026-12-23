"""
Bridge identity probe + delta half-bit data collection (2215z fastlane).

Bridge conjecture (watch item of K3077 x K3099):
  For every non-spread M-pair rep line with normalized basis (u, v):
    N(r) = Nu r^2 + n r + Nv  (K-valued norm form, disc n^2-4 Nu Nv = m2 = tau^2 tau_K^2)
    t   = Tr_K(n n^q - 4 Nu Nv^q)/2  (the M-pair t value, = n n^q - 2(Nu Nv^q + Nu^q Nv))
    A, B, C = deck coefficients (2x2 minors of the GF(q)-components of Nu, n, Nv)
    D = g2 - g2^q  (anti-invariant, D^q = -D, chi_q(D^2) = -1)
  Claim:  t^2 - N(m2) == 4 D^2 (A^2 + BC)   in GF(q),
  hence   chi_q(t^2 - N(m2)) = -chi_q(A^2+BC),
  which fuses K3077 Theorem SZ (twin <=> chi_q(A^2+BC) = -1) with
  K3099 Lemma TWIN (twin <=> chi_q(t^2 - N(m2)) = +1) into one dichotomy.

Also collects, per asymmetric rep line j and secant pair P:
  the secant class c_P(j), the common point-orbit label ell (= c or c+q+1),
  the half-bit beta = (ell - c)/(q+1) mod 2, delta = +1 iff beta = 0,
  together with t_j, t_P, eps_P, chi_q(t_j - t_P), and the tangent
  classes with their orbit signs, for delta formula hunting.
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


def probe(q, want_delta=True):
    out = {'q': q}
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
    line_orbit = G['line_orbit']; point_orbit = G['point_orbit']

    # global constants
    Nm2 = F.mul(m2, F.frob(m2))
    assert Nm2 < q, "N(m^2) must lie in GF(q)"
    out['N_m2'] = Nm2
    out['Klog_tau2'] = Klog[F.mul(tau, tau)] % (2 * (q + 1))
    out['Klog_tauK2'] = Klog[kappa] % (2 * (q + 1))
    out['Klog_tau'] = Klog[tau] % (2 * (q + 1)) if tau in Klog else None
    out['d'] = d
    D = fsub(g2, F.frob(g2))
    D2 = F.mul(D, D)
    assert D2 < q
    out['D2'] = D2
    out['chi_D2'] = chi(q, D2)

    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    def comp(x):
        g2q = F.frob(g2)
        dg = fsub(g2, g2q)
        dg_inv = F.inv(dg)
        xm = fsub(x, F.frob(x))
        b = F.mul(xm, dg_inv)
        assert b < q
        a = fsub(x, F.mul(b, g2))
        assert a < q
        return a, b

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

    def norm_basis(li):
        lp = line_list[li]
        u = point_list[lp[0]]; v = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        return u, v2

    mpairs = st['twin_pairs'] + st['asym_pairs']
    asym_pairs = st['asym_pairs']; twin_pairs = st['twin_pairs']

    # t_P, eps_P per pair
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
    out['tP'] = {i: tP[i] for i in pair_reps}
    out['epsP'] = {i: epsP[i] for i in pair_reps}
    out['tP_distinct'] = len(set(tP.values())) == len(pair_reps)

    # ---- per M-pair: bridge identity + delta data ----
    bridge_all = True
    mp_data = []
    for (a, b) in mpairs:
        j = a
        li = rep_line[j]
        u, v2 = norm_basis(li)
        Nu = F._pow(u, q * q + 1); Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        a1, a2 = comp(Nu)
        n1, n2 = comp(n)
        v1, v2c = comp(Nv)
        A = (a2 * v1 - a1 * v2c) % q
        B = (n2 * v1 - n1 * v2c) % q
        C = (n2 * a1 - n1 * a2) % q
        Lam = (A * A + B * C) % q
        t_j = line_t(u, v2)
        # t of the partner line (b) as well
        li_b = None
        for lidx in range(len(line_list)):
            if line_orbit[lidx] == b:
                li_b = lidx
                break
        u_b, v2_b = norm_basis(li_b)
        t_b = line_t(u_b, v2_b)
        lhs = (t_j * t_j - Nm2) % q
        rhs = (4 * D2 * Lam) % q
        ok = (lhs == rhs)
        bridge_all = bridge_all and ok
        rec = {'pair': [a, b], 'twin': (a, b) in twin_pairs, 't': t_j,
               't_partner': t_b, 'A': A, 'B': B, 'C': C, 'Lam': Lam,
               'chi_Lam': chi(q, Lam), 'chi_t2Nm2': chi(q, (t_j * t_j - Nm2) % q),
               'bridge_ok': ok}
        if want_delta:
            # Delta per class
            Delta = {}
            profile = {}
            for i in range(ncls):
                dj = nmat[lab2orb[i]][j] - nmat[lab2orb[(i + q + 1) % n_po]][j]
                pj = nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]
                Delta[i] = dj
                profile[i] = pj
            sec = []
            tang = []
            is_twin = (a, b) in twin_pairs
            for i in range(ncls):
                if profile[i] == 2:
                    labs = [orb_label[point_orbit[p]] for p in line_list[li]
                            if orb_label[point_orbit[p]] % ncls == i]
                    assert len(labs) == 2
                    if not is_twin:
                        assert labs[0] == labs[1]
                    ell = labs[0]
                    bb = 1 if ell >= ncls else 0
                    sec.append({'cls': i, 'ell': ell, 'beta': bb,
                                'delta': Delta[i] // 2,
                                'split': labs[0] == labs[1]})
                elif profile[i] == 1:
                    labs = [orb_label[point_orbit[p]] for p in line_list[li]
                            if orb_label[point_orbit[p]] % ncls == i]
                    ell = labs[0]
                    tang.append({'cls': i, 'ell': ell,
                                 'beta': 1 if ell >= ncls else 0,
                                 'orbit_sign': Delta[i]})
            rec['sec'] = sec
            rec['tang'] = tang
        mp_data.append(rec)
    out['bridge_all'] = bridge_all
    out['mpairs'] = mp_data
    out['time'] = round(time.time() - t0, 1)
    print(f"q={q}: bridge_all={bridge_all} chi_D2={out['chi_D2']} "
          f"tP_distinct={out['tP_distinct']} ({out['time']}s)", flush=True)
    return out


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23]
    results = []
    for q in qs:
        results.append(probe(q))
    with open('outputs/delta_probe_main.json', 'w') as f:
        json.dump(results, f, indent=1)
    print("saved outputs/delta_probe_main.json")


if __name__ == '__main__':
    main()
