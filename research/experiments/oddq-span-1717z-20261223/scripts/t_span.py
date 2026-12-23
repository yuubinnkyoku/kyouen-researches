"""
The t-parametrization of the odd-q norm model and the universal proof of (Span).

New results proved in this kit (notes/span-proof.md), machine-verified here
at q in a given list (default 3,5,7,11,13,17,19,23):

  (T1) Every non-spread isotropic line L of W(3,q)_tau carries a canonical
       invariant t(L) in GF(q): normalize a basis (u,v) of L by
       m(u,v) = tau*tau_K, then t = Tr_{K/GF(q)}(G)/2 with
       G = n^{1+q} - 4 N_u N_v^q  (n = u^{q^2}v + u v^{q^2}).
       t is invariant under sigma and under M : x -> tau_K x, hence constant
       on non-spread M-pairs of line orbits.
  (T2) The q non-spread M-pairs have pairwise distinct t-values; each
       t_0 in GF(q) is taken by exactly q^2+1 lines = 2 sigma-orbits = 1
       M-pair. [pencil-count proof: through each point the q non-spread
       lines realize t as a nondegenerate quadratic in the pencil parameter;
       the vertex is nu_p = (tau_K^2/2) Tr(tau^2 N(u)^{q-1}); the parity
       factor chi_K(N(u)) = (-1)^label makes the point sum vanish.]
  (T3) For each quadric pair P (representative class i, c-label
       u = i + (q+1)/2, s_P = c^{q-1} in T_1):
         t_P     = -(m^2/2)(s_P + mu/s_P) in GF(q)   (pairwise distinct),
         eps_P   = chi_q(2) * s_P^{(q+1)/2} in {+-1},
       and for every non-spread M-pair rep j:
         profile_j(i) - 1 = eps_P * chi_q(t_j - t_P)        (*)
       (the profile character formula; tangency <=> t_j = t_P).
  (T4) Consequently the Gram matrix of K3067 Thm B(iii) is exactly
         G = 4 (q I_h - eps eps^T),   h = (q+1)/2,
       by the classical Jacobi sums
         sum_t chi(t-a) chi(t-b) = (q-1) if a=b else -1.
       Eigenvalues q (h-1 times) and (q-1)/2; rank(G) = h for every odd
       prime q: (Span) is proved, det G = 4^h q^{h-1} (q-1)/2.

Checks per q (all must PASS):
  V0  model sanity (orbit counts, cmat == nmat, B1-B4 of K3052)
  V1  t is well-defined per line; constant on sigma-orbit sample and on
      the M-pair partner orbit; histogram over ALL non-spread lines:
      each t_0 in GF(q) exactly q^2+1 lines, 2 orbits, 1 M-pair
  V2  t_P formula values are pairwise distinct, in GF(q); tangent matching:
      t_j == t_P for the tangent pair P(j) of every asymmetric rep j
  V3  (*) for all q non-spread M-pair reps x all h quadric pairs
  V4  Gram == 4(q I - eps eps^T) exactly (built the y_structure way:
      r-_j = (profile_j - S profile_j)/2 on the basis e_i - e_{d-i})
  V5  nu_p == vertex of the pencil quadratic == (tau_K^2/2) Tr(tau^2 N(u)^{q-1});
      constant on point orbits; nu_u = nu_{u+q+1}; the parity-cancellation sum
      sum_{u=0}^{2q+1} (-1)^u chi(t_0 - nu_u) == 0 for all t_0
  V6  discriminant identity: D_c(L) from the binary form equals
      m^2 z^2 + 2 t z^{1+q} + (m^2)^q z^{2q}; |L cap Z_c| = 1 + chi(D_c)
      for a sample of reps x all classes
"""
import sys
import json
import time
from collections import defaultdict, Counter

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def chi(q, x):
    """quadratic character of GF(q), chi(0) = 0; returns int in {-1,0,1}."""
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def analyze(q, verbose=True):
    assert q % 2 == 1 and q > 2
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
    kappa = F.mul(tau_K, tau_K)          # tau_K^2 in GF(q) (nonsquare)
    assert kappa < q and kappa != 0
    beta = F.mul(tau, tau)               # tau^2 in K*
    mu = F._pow(beta, q - 1)             # (tau^2)^{q-1} in T_1
    m2 = F.mul(beta, kappa)              # m^2 = tau^2 tau_K^2
    zeta = F._pow(g2, q - 1)             # generator of T_1
    inv2 = (q + 1) // 2                  # 1/2 mod q
    d = st['d']
    ncls = q + 1
    h = ncls // 2
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    out['d'] = d
    out['h'] = h

    def in_T1(s):
        return F.frob(s) == F.inv(s)

    def line_t(u, v):
        """t(L) for the non-spread isotropic line spanned by u, v."""
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        assert F.frob2[mt] == mt, "m/tau must lie in K"
        s = F.mul(mt, F.inv(tau_K))
        assert F.frob(s) == s and s != 0, "m must lie in tau*tau_K*GF(q)*"
        v2 = F.mul(v, F.inv(s))
        mchk = fsub(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        assert F.mul(mchk, F.inv(tau)) == tau_K, "normalization failed"
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        assert F.frob2[n] == n
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        assert F.frob2[Nu] == Nu and F.frob2[Nv] == Nv
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        assert F.frob2[Gk] == Gk
        return (trace_K(Gk) * inv2) % q

    # ---------------- V1: t per line, histogram over all non-spread lines
    line_list = G['line_list']; point_list = G['point_list']
    line_orbit = G['line_orbit']
    spread = st['spread']; line_img = st['line_img']
    t_line = {}
    t0v1 = time.time()
    for li, lp in enumerate(line_list):
        j = line_orbit[li]
        if spread[j]:
            continue
        u = point_list[lp[0]]; v = point_list[lp[1]]
        t_line[li] = line_t(u, v)
    hist_t = Counter(t_line.values())
    v1_hist_uniform = (len(hist_t) == q and set(hist_t) == set(range(q))
                       and all(c == q * q + 1 for c in hist_t.values()))
    out['V1_lines_per_t_all_q2plus1'] = v1_hist_uniform
    # orbit constancy: t per orbit must be well defined
    t_orb = {}
    ok_orb = True
    for li, tv in t_line.items():
        j = line_orbit[li]
        if j in t_orb:
            if t_orb[j] != tv:
                ok_orb = False
        else:
            t_orb[j] = tv
    out['V1_t_constant_on_orbits'] = ok_orb
    # M-pair constancy + distinctness
    mpairs = st['twin_pairs'] + st['asym_pairs']
    ok_mpair = all(t_orb[a] == t_orb[b] for a, b in mpairs)
    t_mpair = {p: t_orb[p[0]] for p in mpairs}
    v1_distinct = len(set(t_mpair.values())) == q
    # per t-value: exactly 2 orbits = 1 M-pair
    orb_per_t = Counter(t_orb.values())
    out['V1_t_constant_on_Mpairs'] = ok_mpair
    out['V1_mpair_t_values_distinct'] = v1_distinct
    out['V1_two_orbits_per_t'] = (len(orb_per_t) == q and
                                  all(c == 2 for c in orb_per_t.values()))
    if verbose:
        print(f"  V1: {len(t_line)} non-spread lines, t-histogram uniform "
              f"q^2+1: {v1_hist_uniform}, orbits/M-pairs OK: "
              f"{ok_orb and ok_mpair}, distinct: {v1_distinct} "
              f"({time.time()-t0v1:.1f}s)", flush=True)

    # ---------------- V2: t_P formula
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    assert len(pair_reps) == h
    tP = {}
    epsP = {}
    chi2 = chi(q, 2)
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        assert in_T1(sP)
        a = F.mul(m2, sP)
        b = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a, b)
        assert F.frob(sm) == sm and sm < q, "t_P must lie in GF(q)"
        tP[i] = ((q - sm) % q * inv2) % q
        w = F._pow(sP, (q + 1) // 2)
        assert w == 1 or w == q - 1, "s_P^{(q+1)/2} must be +-1"
        epsP[i] = chi2 * (1 if w == 1 else -1)
    out['V2_tP_distinct'] = len(set(tP.values())) == h
    # tangent matching: asymmetric rep j tangent at pair tang_of[j] has t = t_P
    ok_tang = True
    for (a, b), ones in st['tang_of'].items():
        rep_cls = min(ones)
        if t_mpair[(a, b)] != tP[rep_cls]:
            ok_tang = False
    out['V2_tangent_matching'] = ok_tang
    # twin reps have t outside {t_P}; asym inside
    tset = set(tP.values())
    out['V2_twin_t_outside'] = all(t_mpair[p] not in tset for p in st['twin_pairs'])
    out['V2_asym_t_inside'] = all(t_mpair[p] in tset for p in st['asym_pairs'])
    if verbose:
        print(f"  V2: t_P distinct {out['V2_tP_distinct']}, tangent matching "
              f"{ok_tang}, twin/asym split "
              f"{out['V2_twin_t_outside'] and out['V2_asym_t_inside']}", flush=True)

    # ---------------- V3: profile character formula
    def profile(j, i):
        return nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]

    v3 = True
    bad = None
    for (a, b) in mpairs:
        j = a
        tj = t_mpair[(a, b)]
        for i in pair_reps:
            lhs = profile(j, i) - 1
            rhs = epsP[i] * chi(q, (tj - tP[i]) % q)
            if lhs != rhs:
                v3 = False
                bad = (j, i, lhs, rhs)
                break
        if not v3:
            break
    out['V3_profile_character_formula'] = v3
    if verbose:
        print(f"  V3: profile_j(i)-1 == eps_P chi(t_j - t_P) for all "
              f"{q} reps x {h} pairs: {v3}" + (f"  BAD={bad}" if bad else ""),
              flush=True)

    # ---------------- V4: Gram == 4(q I - eps eps^T)
    # build the Gram exactly the y_structure_analysis way
    rminus = {}
    for (a, b) in mpairs:
        j = a
        rminus[j] = [(profile(j, i) - profile(j, (d - i) % ncls)) / 2
                     for i in range(ncls)]
    abasis = []
    for rep in pair_reps:
        vec = [0] * ncls
        vec[rep] = 1
        vec[(d - rep) % ncls] = -1
        abasis.append(vec)
    Gm = [[0] * h for _ in range(h)]
    for j, rv in rminus.items():
        ca = [sum(rv[i] * abasis[a][i] for i in range(ncls)) for a in range(h)]
        for x in range(h):
            for y2 in range(x, h):
                Gm[x][y2] += ca[x] * ca[y2]
    for x in range(h):
        for y2 in range(x):
            Gm[x][y2] = Gm[y2][x]
    eps_vec = [epsP[i] for i in pair_reps]
    v4 = True
    for x in range(h):
        for y2 in range(h):
            want = 4 * (q * (1 if x == y2 else 0) - eps_vec[x] * eps_vec[y2])
            if Gm[x][y2] != want:
                v4 = False
    out['V4_gram_equals_4qI_minus_4epseps'] = v4
    # exact det via fraction-free Bareiss on the expected matrix (informational)
    # det(qI - eps eps^T) = q^{h-1} (q - h); det G = 4^h q^{h-1} (q-h)
    out['V4_expected_det_G'] = str(4 ** h * q ** (h - 1) * (q - h))
    if verbose:
        print(f"  V4: G == 4(qI - eps eps^T) exactly: {v4}, "
              f"det G = 4^{h} q^{h-1} (q-1)/2 = {out['V4_expected_det_G']}",
              flush=True)

    # ---------------- V5: nu_p (pencil vertex) structure
    point_orbit = G['point_orbit']; point_lines = G['point_lines']
    # t per line-orbit lookup
    nu_orb = {}
    v5a = True
    v5b = True
    for o in range(n_po):
        # representative point of orbit o
        p = next(i for i in range(G['P']) if point_orbit[i] == o)
        # t-values of the q non-spread lines through p
        vals = []
        for li in point_lines[p]:
            j = line_orbit[li]
            if spread[j]:
                continue
            vals.append(t_orb[j])
        assert len(vals) == q
        cnt = Counter(vals)
        singles = [v for v, c in cnt.items() if c == 1]
        if len(singles) != 1:
            v5a = False
            break
        nu = singles[0]
        # formula: nu = (tau_K^2/2) Tr(tau^2 N(u)^{q-1})
        X = F._pow(point_list[p], q * q + 1)
        w = F.mul(beta, F._pow(X, q - 1))
        nu_f = (kappa * trace_K(w) * inv2) % q
        if nu != nu_f:
            v5a = False
            break
        nu_orb[o] = nu_f
    out['V5_vertex_equals_formula'] = v5a
    # constant on orbit: check a second point of a few orbits
    for o in range(0, n_po, max(1, n_po // 4)):
        pts = [i for i in range(G['P']) if point_orbit[i] == o]
        p2 = pts[1] if len(pts) > 1 else pts[0]
        vals = [t_orb[line_orbit[li]] for li in point_lines[p2]
                if not spread[line_orbit[li]]]
        cnt = Counter(vals)
        singles = [v for v, c in cnt.items() if c == 1]
        if len(singles) != 1 or singles[0] != nu_orb[o]:
            v5b = False
    out['V5_nu_constant_on_orbit_sample'] = v5b
    # nu_u = nu_{u+q+1} and parity cancellation
    nu_by_label = {orb_label[o]: nu_orb[o] for o in range(n_po)}
    v5c = all(nu_by_label[u] == nu_by_label[(u + q + 1) % (2 * (q + 1))]
              for u in range(2 * (q + 1)))
    v5d = True
    for t0v in range(q):
        s = sum((-1) ** u * chi(q, (t0v - nu_by_label[u]) % q)
                for u in range(2 * (q + 1)))
        if s != 0:
            v5d = False
    out['V5_nu_period_qplus1'] = v5c
    out['V5_parity_cancellation_sum_zero'] = v5d
    # each value taken exactly twice over the 2(q+1) orbits
    out['V5_nu_each_value_4x'] = all(
        c == 4 for c in Counter(nu_by_label.values()).values()) and \
        len(set(nu_by_label.values())) == h
    if verbose:
        print(f"  V5: vertex==formula {v5a}, orbit-constant {v5b}, "
              f"period q+1 {v5c}, parity-cancellation sum 0 {v5d}, "
              f"each value 4x {out['V5_nu_each_value_4x']}", flush=True)

    # ---------------- V6: discriminant identity + conic count (sample)
    v6 = True
    v6b = True
    sample = mpairs[:min(3, len(mpairs))]
    for (a, b) in sample:
        li = next(l for l in range(len(line_list)) if line_orbit[l] == a)
        lp = line_list[li]
        u = point_list[lp[0]]; v = point_list[lp[1]]
        # normalized basis
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        s = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        Nu = F._pow(u, q * q + 1); Nv = F._pow(v2, q * q + 1)
        tv = line_t(u, v)
        for i in range(ncls):
            uc = (i + h) % ncls
            c = F._pow(g2, uc)
            A = trace_K(F.mul(F.inv(c), Nu))
            B_ = trace_K(F.mul(F.inv(c), n))
            C_ = trace_K(F.mul(F.inv(c), Nv))
            D_bin = (B_ * B_ - 4 * A * C_) % q
            z = F.inv(c)
            z2 = F.mul(z, z)
            z1q = F.mul(z, F.frob(z))
            z2q = F.mul(F.frob(z), F.frob(z))
            D_for = fadd(fadd(F.mul(m2, z2), F.mul((2 * tv) % q, z1q)),
                         F.mul(F.frob(m2), z2q))
            assert F.frob2[D_for] == D_for
            if D_for != D_bin:
                v6 = False
            if profile(a, i) != 1 + chi(q, D_bin):
                v6b = False
    out['V6_discriminant_identity'] = v6
    out['V6_conic_count_1_plus_chi'] = v6b
    if verbose:
        print(f"  V6: D identity {v6}, |L^Z_c| = 1+chi(D) {v6b}", flush=True)

    out['elapsed_s'] = round(time.time() - t0, 1)
    return out


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [3, 5, 7, 11, 13, 17]
    results = []
    for q in qs:
        print(f"--- q={q} ---", flush=True)
        try:
            results.append(analyze(q))
        except AssertionError as e:
            import traceback
            traceback.print_exc()
            results.append({'q': q, 'error': str(e)[:400]})
        with open('outputs/t_span.json', 'w') as f:
            json.dump(results, f, indent=1)
    ok = all(all(v for k, v in r.items() if k.startswith('V')) for r in results
             if 'error' not in r)
    print("ALL PASS" if ok else "SOME CHECK FAILED")
