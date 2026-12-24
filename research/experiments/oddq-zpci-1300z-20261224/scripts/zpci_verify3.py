"""ZPCI v3: secant/tangent z-product chart identity, CHART labels (1130z fastlane).

Fixes zpci_verify.py / zpci_verify2.py: those used STORED point labels
z(p) = N(p_rep)/g2^c, where p_rep is the global canonical representative.
But the chart derivation lives on the chart vectors: the stored rep of a
point of line l = <u, v2> is p = a*u + b*v2 (unique (a,b) in GF(q)^2),
the chart vector of the same projective point is u + (b/a)v2 = p/a
(a != 0), so

    z_stored(p) = a^2 * z_chart(p),   z_chart(p) := Q(a,b)/(w^2 g2^c),
    w = a if a != 0 else b   (w = 1 for the chart vector itself).

This explains why zpci_verify.py failed on ~40% of pairs always by a
SQUARE factor, while its chi-consequences held 100%.

THEOREM (ZPCI, uniform).  Line l, normalized deck basis (u, v2)
(v2 = v/s, s = m/(tau tau_K), m = u^{q^2} v - u v^{q^2}; s in GF(q)*,
verified).  Deck coefficients A = det(Nu,Nv), B = det(n,Nv), C = det(n,Nu)
(det = K/GF(q) determinant, Nu = N(u), Nv = N(v2), n = u^{q^2}v2+uv2^{q^2}).
For a class c in Z/(q+1) let
F_c(a,b) = det(Q(a,b), g2^c) = A_c a^2 + B_c ab + C_c b^2
(Q(a,b) = a^2 Nu + ab n + b^2 Nv) and kappa = the first nonzero of
(C_c, B_c, A_c) (F_c != 0 identically in practice).  Then the class-c
locus on l is the projective root set of F_c (<= 2 points, counted with
multiplicity), and with chart labels z~(P) = Q(a,b)/(w^2 g2^c) for the
canonical representative [a:b] = [1:t] or [0:1] (w = 1):

    (product of z~ over the class-c locus, with multiplicity) * kappa^2
        = A^2 + B C.

Proof (division-free).  H(a,b) := det(Q(a,b), g2^{c+h}), h = (q+1)/2
(zeta^{c+h} = -zeta^c, D' = det(g2^c, g2^{c+h}) != 0).
(i) At a class-c point, Q(a,b) = z~ g2^c with z~ in GF(q)* (F_c(a,b) = 0
means Q(a,b) in the GF(q)-line of g2^c), so H(a,b) = z~ D': the binary
resultant factors as Res(F_c, H) = kappa^2 * prod H(P_i) over the
projective roots with multiplicity = kappa^2 D'^2 * prod z~_i.
(ii) Write x_i = alpha_i g2^c + beta_i g2^{c+h} for x in {Nu, n, Nv}
(K-basis (g2^c, g2^{c+h})); then A_c = -beta_0 D', B_c = -beta_1 D',
C_c = -beta_2 D', A' = alpha_0 D', B' = alpha_1 D', C' = alpha_2 D',
A = (alpha_0 beta_2 - beta_0 alpha_2) D', B = (alpha_1 beta_2 - beta_1
alpha_2) D', C = (alpha_1 beta_0 - beta_0 alpha_1) D'.  Expanding the
classical binary-quadratic resultant
Res = (C_c A' - A_c C')^2 - (C_c B' - B_c C')(B_c A' - A_c B')
gives Res = D'^2 (A^2 + B C) identically.
(i) + (ii): prod z~ * kappa^2 = A^2 + B C.  QED.

Cases: C_c != 0: two affine roots [1:t_1],[1:t_2] (secant; equal =
tangent), kappa = C_c.  C_c = 0, B_c != 0: roots [1:t_1], [0:1] = v2,
kappa = B_c.  C_c = B_c = 0 (then A_c != 0): double root [0:1] = v2
(tangent at infinity), kappa = A_c.

COROLLARY (chi-consequence, stored labels).  z_stored = a^2 z~ with a^2 a
square, so chi(z_1 z_2) = chi(A^2 + BC) for every secant class.  With
Thm SZ (asym <=> chi(A^2+BC) = +1, twin <=> -1):
  asym lines: chi(z_1 z_2) = +1, twin lines: chi(z_1 z_2) = -1,
which re-derives the equal-labels / opposite-half-orbit structure.

This script verifies, for q in {5,7,11,13,17,19,23,29}, all asym and twin
rep lines, all classes: (i) the ZPCI identity in chart labels (secant
non-degenerate, secant degenerate, tangent), (ii) z_stored = a^2 z~_chart
per point, (iii) s in GF(q)*, (iv) chi-consequences on stored labels,
(v) equal/opposite full-label structure.
"""
import sys, json, time
sys.path.insert(0, 'scripts')
import oddq_norm_model as ONM
from gf4_lite2 import install_lite2
install_lite2()
import oddq_norm_model_fast
import build_geometry_fast2
oddq_norm_model_fast.build_geometry_fast = build_geometry_fast2.build_geometry_fast2
import oddq_census_q19
import oddq_census_lowmem
oddq_census_q19.structure = oddq_census_lowmem.structure
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_census_q19 import apply_patch, structure


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def run(q):
    F0 = GF4(q)
    apply_patch(F0)
    G = oddq_norm_model_fast.build_geometry_fast(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    g2 = M['g2']; tau = M['tau']
    fadd, fsub = M['fadd'], M['fsub']
    tau_K = F._pow(g2, (q + 1) // 2)
    ncls = q + 1
    point_list = G['point_list']; line_list = G['line_list']
    point_orbit = G['point_orbit']; line_orbit = G['line_orbit']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    D = fsub(g2, F.frob(g2))

    def split(x):
        xq = F.frob(x)
        bb = F.mul(fsub(x, xq), F.inv(D))
        aa = fsub(x, F.mul(bb, g2))
        return aa % q, bb % q

    def to_gfq(x):
        a, b = split(x)
        if b != 0 or a == 0:
            return None
        return a % q

    def det2(x, y):
        x1, x2 = split(x); y1, y2 = split(y)
        return (x2 * y1 - x1 * y2) % q

    def digits(x):
        return [(x // q**k) % q for k in range(4)]

    def chart_ab(p, du, dv2):
        """Solve p = a*u + b*v2 over GF(q) (4x2 system, consistent)."""
        dp = digits(p)
        # rows: k = 0..3; unknowns a,b
        # simple 2x2 elimination using the first two independent rows
        rows = [(du[k], dv2[k], dp[k]) for k in range(4)]
        # pick pivot rows
        piv = []
        r2 = None
        for k in range(4):
            if du[k] % q or dv2[k] % q:
                piv.append(k)
                if len(piv) == 2:
                    break
        if len(piv) < 2:
            return None
        k0, k1 = piv
        a0, b0, c0 = rows[k0]
        a1, b1, c1 = rows[k1]
        det = (a0 * b1 - a1 * b0) % q
        if det == 0:
            # try other row pairs
            for k2 in range(4):
                if k2 in (k0, k1):
                    continue
                a2, b2, c2 = rows[k2]
                det = (a0 * b2 - a2 * b0) % q
                if det != 0:
                    k1 = k2
                    a1, b1, c1 = a2, b2, c2
                    break
        if det == 0:
            return None
        a = (c0 * b1 - c1 * b0) % q
        b = (a0 * c1 - a1 * c0) % q
        a = a * pow(det, q - 2, q) % q
        b = b * pow(det, q - 2, q) % q
        # consistency of remaining rows
        for k in range(4):
            if (a * du[k] + b * dv2[k]) % q != dp[k]:
                return None
        return a, b

    res = dict(q=q, sec_nd_pass=0, sec_nd_fail=0, sec_deg_pass=0, sec_deg_fail=0,
               tan_pass=0, tan_fail=0, s_in_gfq=0, s_not_gfq=0,
               stored_eq_pass=0, stored_eq_fail=0,
               label_eq_asym=0, label_opp_asym=0, label_eq_twin=0,
               label_opp_twin=0, chi_bad_asym=0, chi_bad_twin=0,
               chi_asym=0, chi_twin=0, ab_fail=0)
    for kind, pairs in (('asym', st['asym_pairs']), ('twin', st['twin_pairs'])):
        for (a_, b_) in pairs:
            j = a_
            li = rep_line[j]
            lp = line_list[li]
            u0 = point_list[lp[0]]; v0 = point_list[lp[1]]
            m = fsub(F.mul(F.frob2[u0], v0), F.mul(u0, F.frob2[v0]))
            s = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
            s1, s2_ = split(s)
            s_gfq = (s2_ == 0 and s1 != 0)
            if s_gfq:
                res['s_in_gfq'] += 1
            else:
                res['s_not_gfq'] += 1
            v2 = F.mul(v0, F.inv(s))
            Nu = F._pow(u0, q * q + 1)
            Nv = F._pow(v2, q * q + 1)
            n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
            A = det2(Nu, Nv); B = det2(n, Nv); C = det2(n, Nu)
            ABC = (A * A + B * C) % q
            du = digits(u0); dv2 = digits(v2)
            # chart labels per stored point: (a,b) and z~ = Q(a,b)/(w^2 g2^c)
            # class of each point needed first
            for i in range(ncls):
                pts = [p for p in lp if orb_label[point_orbit[p]] % ncls == i]
                if not pts:
                    continue
                gc = F._pow(g2, i)
                Ac = det2(Nu, gc)
                Cc = det2(Nv, gc)
                Bc = det2(n, gc)
                labs, zs, zts, oks = [], [], [], []
                for p in pts:
                    labs.append(orb_label[point_orbit[p]])
                    ab = chart_ab(point_list[p], du, dv2)
                    if ab is None:
                        oks.append(False)
                        continue
                    aa, bb = ab
                    Qab = fadd(fadd(F.mul(aa * aa % q, Nu),
                                    F.mul(aa * bb % q, n)),
                               F.mul(bb * bb % q, Nv))
                    w = aa if aa != 0 else bb
                    zt = to_gfq(F.mul(Qab, F.inv(F.mul(w * w % q, gc))))
                    zst = to_gfq(F.mul(F._pow(point_list[p], q * q + 1),
                                       F.inv(gc)))
                    if zt is None or zst is None:
                        oks.append(False)
                        continue
                    oks.append(True)
                    zs.append(zst); zts.append(zt)
                    # stored = a^2 * chart  (a = aa if aa != 0; for aa = 0
                    # stored = b^2 * chart as well: p = b v2, chart vec v2)
                    fac = (aa * aa) % q if aa != 0 else (bb * bb) % q
                    if (fac * zt) % q == zst:
                        res['stored_eq_pass'] += 1
                    else:
                        res['stored_eq_fail'] += 1
                if len(pts) == 2 and oks and all(oks):
                    lhs = (zts[0] * zts[1] % q)
                    if Cc != 0:
                        lhs = lhs * (Cc * Cc % q) % q
                        if lhs == ABC:
                            res['sec_nd_pass'] += 1
                        else:
                            res['sec_nd_fail'] += 1
                    else:
                        lhs = lhs * (Bc * Bc % q) % q
                        if lhs == ABC:
                            res['sec_deg_pass'] += 1
                        else:
                            res['sec_deg_fail'] += 1
                    # chi-consequence with STORED labels
                    cz = chi(q, (zs[0] * zs[1]) % q)
                    if kind == 'asym':
                        res['chi_asym'] += 1
                        if cz != 1:
                            res['chi_bad_asym'] += 1
                    else:
                        res['chi_twin'] += 1
                        if cz != -1:
                            res['chi_bad_twin'] += 1
                    if labs[0] == labs[1]:
                        res['label_eq_' + kind] += 1
                    else:
                        res['label_opp_' + kind] += 1
                elif len(pts) == 1 and oks and all(oks):
                    # kappa = first nonzero of (Cc, Bc, Ac); a tangent with
                    # Cc = 0 forces Bc = 0 (case 3: double root [0:1] = v2)
                    kap = Cc if Cc != 0 else (Bc if Bc != 0 else Ac)
                    lhs = (zts[0] * zts[0] % q) * (kap * kap % q) % q
                    if lhs == ABC:
                        res['tan_pass'] += 1
                    else:
                        res['tan_fail'] += 1
    return res


def main():
    out = []
    for q in [5, 7, 11, 13, 17, 19, 23, 29]:
        t0 = time.time()
        r = run(q)
        r['time_s'] = round(time.time() - t0, 1)
        out.append(r)
        print(f"q={q}: sec nd {r['sec_nd_pass']}/{r['sec_nd_pass']+r['sec_nd_fail']} "
              f"deg {r['sec_deg_pass']}/{r['sec_deg_pass']+r['sec_deg_fail']} "
              f"tan {r['tan_pass']}/{r['tan_pass']+r['tan_fail']} "
              f"stored=a^2z~ {r['stored_eq_pass']}/{r['stored_eq_pass']+r['stored_eq_fail']} "
              f"s(GFq) {r['s_in_gfq']}/{r['s_in_gfq']+r['s_not_gfq']} "
              f"chi bad asym/twin {r['chi_bad_asym']}/{r['chi_bad_twin']} "
              f"labels eq/opp asym {r['label_eq_asym']}/{r['label_opp_asym']} "
              f"twin {r['label_eq_twin']}/{r['label_opp_twin']} ({r['time_s']}s)", flush=True)
    with open('outputs/zpci_verify3.json', 'w') as f:
        json.dump(out, f, indent=1)
    print("DONE")


if __name__ == '__main__':
    main()
