"""
E4: verify the closed-form power-residue formula for the half-bits.

Claim (derived this session): for a point x on an asymmetric rep line, in class c
(point orbit label l(x) = c or c + (q+1)):

    halfbit(x) := +1 if l(x) = c else -1
                = ( N_{E/K}(x) / g2^c )^{(q-1)/2}   in K*  (value in {+-1} subset GF(q))

This applies to BOTH secant points (delta_{P,j}, root-choice independent because
chi_q of the two lambda's agree on asymmetric lines) and tangent points (Delta).

Also verifies:
  V0: model label l(x) == Klog(N_{E/K}(x)) mod 2(q+1)
  V1: secant delta formula (both roots give the same value, equal to model delta)
  V2: tangent Delta formula
  V3: u_P = Delta*Delta' is computable ROOT-FREE via Vieta:
      fixed points r0, r0' of iota: r |-> (Ar+B)/(Cr-A), i.e. roots of
      Cr^2 - 2Ar - B = 0, so sigma = 2A/C, pi = -B/C (C != 0), and
        N(r0)N(r0') = Nu^2 pi^2 + Nu n pi sigma + Nu Nv (sigma^2-2pi)
                     + n^2 pi + n Nv sigma + Nv^2
      (C = 0: fixed points are inf and -B/(2A), prod = Nu * N(-B/(2A))).
      u_P = ( N(r0)N(r0') / g2^{i+i'} )^{(q-1)/2} with i+i' the INTEGER
      sum of the two class indices (never reduced mod q+1).
      The tangent points are x_k = lam_k (r_k u0 + v2), so the actual norm
      product differs from N(r0)N(r0') by (lam1 lam2)^2, a GF(q)* square;
      u_P is invariant under such scaling. Checks:
      V3a: u from the Vieta product == D1*D2 (the actual claim)
      V3b: prod_act / prod_pred is a square in GF(q)*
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


def verify(q, verbose=True):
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

    v0_ok = True; v1_ok = True; v2_ok = True; v3_ok = True; v3b_ok = True
    v1_n = 0; v2_n = 0; v3_n = 0
    hm2 = (q - 1) // 2

    def to_pm1(v):
        # model encodes GF(q) elements as integers; +-1 are 1 and q-1
        if v == 1:
            return 1
        if v == (q - 1) % q or v == q - 1:
            return -1
        return None

    def split(x):
        # x = a + b*g2 with a,b in GF(q)
        xq = F.frob(x)
        den = fsub(g2, F.frob(g2))
        bb = F.mul(fsub(x, xq), F.inv(den))
        aa = fsub(x, F.mul(bb, g2))
        return aa, bb

    def halfbit(x, c):
        Nx = F._pow(x, q * q + 1)
        z = F.mul(Nx, F.inv(F._pow(g2, c)))
        return to_pm1(F._pow(z, hm2))

    # V0: label == Klog(N(x)) mod 2(q+1) for all points
    for idx, x in enumerate(point_list):
        lab = orb_label[point_orbit[idx]]
        Nx = F._pow(x, q * q + 1)
        kl = Klog[Nx] % (2 * (q + 1))
        if kl != lab:
            v0_ok = False
            break

    # per asym rep line
    for (a, b) in asym_pairs:
        j = a
        li = rep_line[j]
        lp = line_list[li]
        # normalized basis
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        s = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(s))
        Nu = F._pow(u0, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        # per class: points of the line in class i
        for i in range(ncls):
            pts = [p for p in lp if orb_label[point_orbit[p]] % ncls == i]
            prof = len(pts)
            if prof == 2:
                # secant: delta = +1 iff common label == i
                labs = [orb_label[point_orbit[p]] for p in pts]
                sp = labs[0] == labs[1]
                if sp:
                    dl = 1 if labs[0] == i else -1
                    # formula on either point
                    for p in pts:
                        hb = halfbit(point_list[p], i)
                        if hb != dl:
                            v1_ok = False
                    v1_n += 1
            elif prof == 1:
                p = pts[0]
                lab = orb_label[point_orbit[p]]
                Dl = 1 if lab == i else -1
                hb = halfbit(point_list[p], i)
                if hb != Dl:
                    v2_ok = False
                v2_n += 1
        # V3: tangent pair product via Vieta (root-free)
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j] == 1]
        assert len(ones) == 2
        i1, i2 = ones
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
            # N(r0)N(r0') = Nu^2 pi^2 + Nu n pi sig + Nu Nv (sig^2-2pi)
            #              + n^2 pi + n Nv sig + Nv^2   (all in K)
            Nu2 = F.mul(Nu, Nu); n2K = F.mul(n, n); Nv2 = F.mul(Nv, Nv)
            t = F.mul(F.mul(Nu2, pi * pi % q), 1)
            t = fadd(t, F.mul(F.mul(Nu, n), pi * sig % q))
            t = fadd(t, F.mul(F.mul(Nu, Nv), (sig * sig - 2 * pi) % q))
            t = fadd(t, F.mul(n2K, pi))
            t = fadd(t, F.mul(F.mul(n, Nv), sig))
            t = fadd(t, Nv2)
            prod_pred = t
        else:
            # fixed points: infinity (N = Nu) and r0 = -B/(2A) (A != 0 here)
            assert A % q != 0
            r0 = ((-B) % q) * pow(2 * A % q, q - 2, q) % q
            Nr0 = fadd(fadd(F.mul(Nu, r0 * r0 % q), F.mul(n, r0)), Nv)
            prod_pred = F.mul(Nu, Nr0)
        # actual: norms of the two tangent points
        p1 = [p for p in lp if orb_label[point_orbit[p]] % ncls == i1][0]
        p2 = [p for p in lp if orb_label[point_orbit[p]] % ncls == i2][0]
        N1 = F._pow(point_list[p1], q * q + 1)
        N2 = F._pow(point_list[p2], q * q + 1)
        prod_act = F.mul(N1, N2)
        # V3b: prod_act / prod_pred is a square in GF(q)*
        ratio = F.mul(prod_act, F.inv(prod_pred))
        ra, rb = split(ratio)
        if F.frob(ratio) != ratio or rb != 0 or ra == 0 or pow(ra, hm2, q) != 1:
            v3b_ok = False
        # V3a: u_P from the Vieta product (root-free), integer exponent
        e = i1 + i2
        z = F.mul(prod_pred, F.inv(F._pow(g2, e)))
        u_pred = to_pm1(F._pow(z, hm2))
        D1 = nmat[lab2orb[i1]][j] - nmat[lab2orb[(i1 + q + 1) % n_po]][j]
        D2 = nmat[lab2orb[i2]][j] - nmat[lab2orb[(i2 + q + 1) % n_po]][j]
        if u_pred != (D1 * D2):
            v3_ok = False
        v3_n += 1

    ok = v0_ok and v1_ok and v2_ok and v3_ok and v3b_ok
    if verbose:
        print(f"q={q}: V0={v0_ok} V1={v1_ok}({v1_n}) V2={v2_ok}({v2_n}) "
              f"V3a={v3_ok}({v3_n}) V3b={v3b_ok} -> {'ALL PASS' if ok else 'FAIL'}", flush=True)
    return {'q': q, 'V0': v0_ok, 'V1': v1_ok, 'V2': v2_ok, 'V3a': v3_ok,
            'V3b': v3b_ok, 'n_sec': v1_n, 'n_tan': v2_n, 'n_v3': v3_n, 'all': ok}


def main():
    args = sys.argv[1:]
    outp = 'outputs/e4_verify.json'
    if args and args[0].endswith('.json'):
        outp = args[0]; args = args[1:]
    qs = [int(x) for x in args] or [3, 5, 7, 11, 13]
    res = []
    for q in qs:
        res.append(verify(q))
    with open(outp, 'w') as f:
        json.dump(res, f, indent=1)
    print("DONE", outp)


if __name__ == '__main__':
    main()
