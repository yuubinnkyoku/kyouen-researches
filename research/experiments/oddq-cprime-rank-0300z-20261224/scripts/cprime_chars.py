"""
E5: extract the EXPLICIT GF(q) elements behind the E-matrix entries.

By Lemma HB (proved, kit notes section 4): for a point x with
N = N_{E/K}(x) != 0 and class c, halfbit(x) = (N/g2^c)^{(q-1)/2} in {+-1}.
Moreover z = N/g2^c satisfies z^{(q-1)/2} in {+-1} iff z in GF(q)*
(z^{q-1} = 1), so each halfbit is the plain quadratic character chi_q of an
EXPLICIT element of GF(q)*:

  secant (row j, pair P, class c = c_P(j)):
      xsec(j,P) = N(secant point) / g2^c           in GF(q)*
  tangent (row j, pair tau_j, class i1 = tau_j):
      xtan(j)    = N(tangent point) / g2^{tau_j}   in GF(q)*
  u_P (tangent row j_P of pair P, tangent classes i1, i2):
      xu(P)      = N(r0) N(r0') / g2^{i1+i2}       in GF(q)*  (root-free Vieta)

E-matrix entries (cprime_reduce.py / cprime_gram.py convention):
  E[j][tau_j] = Delta(j, tau_j)          = chi_q(xtan(j))
  E[j][P]     = delta_{P,j} * w_{P,j}
              = chi_q( xsec(j,P) * xu(P)^{[c_P(j) == i2_P]} )

This script extracts X[j][P] in GF(q)* (as integers mod q) with
E[j][P] = chi_q(X[j][P]), verifies (V5) against the model half-bits,
and dumps everything needed for character-sum analysis of G = E^T E:

  G[Q][P] = sum_j chi_q( X[j][Q] * X[j][P] )   -- quadratic character sums

Usage: python3 cprime_chars.py OUT.json q1 q2 ...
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
    t0 = time.time()
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    g2 = M['g2']
    fadd, fsub = M['fadd'], M['fsub']
    tau = M['tau']
    tau_K = F._pow(g2, (q + 1) // 2)
    ncls = q + 1
    n_po = 2 * (q + 1)
    h = ncls // 2
    d = st['d']
    hm2 = (q - 1) // 2
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']; point_orbit = G['point_orbit']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li
    asym_pairs = st['asym_pairs']
    pair_of = {i: min(i, (d - i) % ncls) for i in range(ncls)}
    pair_reps = sorted({pair_of[i] for i in range(ncls)})

    def split(x):
        xq = F.frob(x)
        den = fsub(g2, F.frob(g2))
        bb = F.mul(fsub(x, xq), F.inv(den))
        aa = fsub(x, F.mul(bb, g2))
        return aa, bb

    def to_gfq(x):
        """Return x as an element of GF(q) (int mod q), or None if x not in GF(q)."""
        a, b = split(x)
        if b != 0 or a == 0:
            return None
        return a % q

    def halfbit(x, c):
        Nx = F._pow(x, q * q + 1)
        z = F.mul(Nx, F.inv(F._pow(g2, c)))
        v = F._pow(z, hm2)
        if v == 1:
            return 1
        if v == (q - 1) % q or v == q - 1:
            return -1
        return None

    # per pair: tangent row info -> xu(P); per row: xsec, xtan
    xu = {}          # P -> GF(q) element with u_P = chi_q(xu(P))
    xsec = {}        # (j, P) -> GF(q) element with delta_{P,j} = chi_q(xsec)
    xtan = {}        # j -> GF(q) element with Delta(j, tau_j) = chi_q(xtan)
    sec_cls = {}     # (j, P) -> c_P(j)
    tan_cls = {}     # j -> (i1, i2) tangent classes (i1 = tau_j)
    v5_ok = True
    v5_n = 0

    for (a, b) in asym_pairs:
        j = a
        li = rep_line[j]
        lp = line_list[li]
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        s = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(s))
        Nu = F._pow(u0, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))

        # tangent classes on this line
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j] == 1]
        assert len(ones) == 2
        i1, i2 = ones
        P_tau = pair_of[i1]
        assert pair_of[i2] == P_tau
        tan_cls[j] = (i1, i2)

        # xtan: tangent point in class tau_j (= i1 by cprime_data convention:
        # tang uses i1 = P).  Delta(j, i1) is the model halfbit.
        p1 = [p for p in lp if orb_label[point_orbit[p]] % ncls == i1][0]
        Nt = F._pow(point_list[p1], q * q + 1)
        zt = F.mul(Nt, F.inv(F._pow(g2, i1)))
        xt = to_gfq(zt)
        D1 = nmat[lab2orb[i1]][j] - nmat[lab2orb[(i1 + q + 1) % n_po]][j]
        if xt is None or chi(q, xt) != D1:
            v5_ok = False
        xtan[j] = xt

        # xu(P_tau) via root-free Vieta (kit notes section 4, Lemma VI)
        a1, a2 = split(Nu)
        n1, n2 = split(n)
        v1c, v2c = split(Nv)
        A = (a2 * v1c - a1 * v2c) % q
        B = (n2 * v1c - n1 * v2c) % q
        C = (n2 * a1 - n1 * a2) % q
        assert (A * A + B * C) % q != 0
        if C % q != 0:
            invC = pow(C, q - 2, q)
            sig = (2 * A % q) * invC % q
            pi = ((-B) % q) * invC % q
            Nu2 = F.mul(Nu, Nu); n2K = F.mul(n, n); Nv2 = F.mul(Nv, Nv)
            t = F.mul(F.mul(Nu2, pi * pi % q), 1)
            t = fadd(t, F.mul(F.mul(Nu, n), pi * sig % q))
            t = fadd(t, F.mul(F.mul(Nu, Nv), (sig * sig - 2 * pi) % q))
            t = fadd(t, F.mul(n2K, pi))
            t = fadd(t, F.mul(F.mul(n, Nv), sig))
            t = fadd(t, Nv2)
            prod_pred = t
        else:
            assert A % q != 0
            r0 = ((-B) % q) * pow(2 * A % q, q - 2, q) % q
            Nr0 = fadd(fadd(F.mul(Nu, r0 * r0 % q), F.mul(n, r0)), Nv)
            prod_pred = F.mul(Nu, Nr0)
        e = i1 + i2
        zu = F.mul(prod_pred, F.inv(F._pow(g2, e)))
        xu_val = to_gfq(zu)
        D2 = nmat[lab2orb[i2]][j] - nmat[lab2orb[(i2 + q + 1) % n_po]][j]
        u_model = D1 * D2
        if xu_val is None or chi(q, xu_val) != u_model:
            v5_ok = False
        xu[P_tau] = xu_val

        # secants: classes with profile 2
        for i in range(ncls):
            pts = [p for p in lp if orb_label[point_orbit[p]] % ncls == i]
            if len(pts) == 2:
                P = pair_of[i]
                assert P != P_tau
                labs = [orb_label[point_orbit[p]] for p in pts]
                assert labs[0] == labs[1]
                Ns = F._pow(point_list[pts[0]], q * q + 1)
                zs = F.mul(Ns, F.inv(F._pow(g2, i)))
                xs = to_gfq(zs)
                dl = 1 if labs[0] == i else -1
                if xs is None or chi(q, xs) != dl:
                    v5_ok = False
                xsec[(j, P)] = xs
                sec_cls[(j, P)] = i
                v5_n += 1

    # build X matrix: X[j][P] with E[j][P] = chi_q(X[j][P])
    rows_j = [a for (a, b) in asym_pairs]
    X = {}
    for j in rows_j:
        for P in pair_reps:
            if P == pair_of[tan_cls[j][0]]:
                X[(j, P)] = xtan[j] % q
            else:
                c = sec_cls[(j, P)]
                i2P = (d - P) % ncls
                if c == i2P:
                    X[(j, P)] = (xsec[(j, P)] * xu[P]) % q
                else:
                    X[(j, P)] = xsec[(j, P)] % q

    # cross-check: chi(X) reproduces the model E (from cprime_gram conventions)
    Eok = True
    Emat = {}
    for j in rows_j:
        for P in pair_reps:
            Emat[(j, P)] = chi(q, X[(j, P)])
    # model E: tang_D[0] on diagonal; dl*w off diagonal
    for (a, b) in asym_pairs:
        j = a
        for P in pair_reps:
            if P == pair_of[tan_cls[j][0]]:
                i1 = tan_cls[j][0]
                D1 = nmat[lab2orb[i1]][j] - nmat[lab2orb[(i1 + q + 1) % n_po]][j]
                if Emat[(j, P)] != D1:
                    Eok = False
            else:
                c = sec_cls[(j, P)]
                i = c
                dl = None
                labs = None
                # recompute model delta
                li = rep_line[j]
                lp = line_list[li]
                pts = [p for p in lp if orb_label[point_orbit[p]] % ncls == i]
                labs = [orb_label[point_orbit[p]] for p in pts]
                dl = 1 if labs[0] == i else -1
                i2P = (d - P) % ncls
                w = 1 if c == P else None
                if c == i2P:
                    # w = u_P: recompute from tangent row of P
                    jP = None
                    for (a2_, b2_) in asym_pairs:
                        if pair_of[tan_cls[a2_][0]] == P:
                            jP = a2_
                            break
                    ii1, ii2 = tan_cls[jP]
                    DD1 = nmat[lab2orb[ii1]][jP] - nmat[lab2orb[(ii1 + q + 1) % n_po]][jP]
                    DD2 = nmat[lab2orb[ii2]][jP] - nmat[lab2orb[(ii2 + q + 1) % n_po]][jP]
                    w = DD1 * DD2
                if Emat[(j, P)] != dl * w:
                    Eok = False

    if verbose:
        print(f"q={q}: V5(x in GF(q) & chi matches)={v5_ok} ({v5_n} secants), "
              f"E-reconstruction={Eok} ({time.time()-t0:.1f}s)", flush=True)

    # t_j (line invariant) and t_P (pair invariant) for structure study
    fadd2, fsub2, trace_K = M['fadd'], M['fsub'], M['trace_K']
    beta = F.mul(tau, tau)
    m2 = F.mul(beta, F.mul(tau_K, tau_K))
    inv2 = (q + 1) // 2

    def line_t(u, v):
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        v2_ = F.mul(v, F.inv(s))
        n_ = fadd(F.mul(F.frob2[u], v2_), F.mul(u, F.frob2[v2_]))
        Nu_ = F._pow(u, q * q + 1)
        Nv_ = F._pow(v2_, q * q + 1)
        Gk = fsub(F.mul(n_, F.frob(n_)), F.mul(F.mul(4 % q, Nu_), F.frob(Nv_)))
        return (trace_K(Gk) * inv2) % q

    t_row = {}
    for (a, b) in asym_pairs:
        li = rep_line[a]
        u, v = point_list[line_list[li][0]], point_list[line_list[li][1]]
        t_row[a] = line_t(u, v)

    chi2 = chi(q, 2)
    t_pair = {}; eps_pair = {}
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        a_ = F.mul(m2, sP)
        b_ = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a_, b_)
        t_pair[i] = ((q - sm) % q * inv2) % q
        w = F._pow(sP, (q + 1) // 2)
        eps_pair[i] = chi2 * (1 if w == 1 else -1)

    out = {
        'q': q, 'h': h, 'd': d,
        'pairs': pair_reps,
        'rows': rows_j,
        'X': {f"{j}_{P}": X[(j, P)] for (j, P) in X},
        'xu': {f"{P}": xu[P] for P in pair_reps},
        't_row': {f"{j}": t_row[j] for j in rows_j},
        't_pair': {f"{P}": t_pair[P] for P in pair_reps},
        'eps_pair': {f"{P}": eps_pair[P] for P in pair_reps},
        'V5': v5_ok, 'E_reconstruction': Eok,
        'time': round(time.time() - t0, 1),
    }
    return out


def main():
    args = sys.argv[1:]
    outp = 'outputs/chars.json'
    if args and args[0].endswith('.json'):
        outp = args[0]
        args = args[1:]
    qs = [int(x) for x in args] or [5, 7, 11, 13]
    res = []
    for q in qs:
        res.append(extract(q))
    with open(outp, 'w') as f:
        json.dump(res, f, indent=1)
    print("DONE", outp)


if __name__ == '__main__':
    main()
