#!/usr/bin/env python3
"""DISC-EXACT verifier (1130z session): exact value-level disc law + row T0.

The identity checked is Theorem PN (K3174, proved 0540z kit) read in the
1100z kit model conventions:

    Delta_c(a) = -2 * eta^c * (t_a + t(c)) / Dg2^2      (exact in GF(q))

for EVERY line orbit a of the odd-q norm model (with the kit normalization
v2 = v0 / s_norm, s_norm = m(u0,v0)/(tau*tau_K)) and every class c in
{0..q}. Here Delta_c = beta^2 - 4 alpha gamma with alpha,beta,gamma the
chart kdet coefficients against g_c, t_a = Tr(n n^q - 4 Nu Nv^q)/2 the
row-t, t(c) = -Tr(m2 theta^c)/2 the global class-t, eta = g2^(q+1),
Dg2 = g2 - g2^q, m2 = tau^2 * tau_K^2, theta = g2^(q-1).

Constant correspondence with K3174 (both proved, no guessing):
gamma_q(pub) = -2/(eta*delta^2), delta = (g2 - g2^sigma)/tau_K = Dg2/tau_K,
tau_K = g2^h so tau_K^2 = g2^(q+1) = eta, hence
gamma_q = -2*tau_K^2/(eta*Dg2^2) = -2/Dg2^2 = kappa_q (model).
t-convention bridge t(c) = -t_P(c) is the 0830z-established one, verified
byte-exact against the published records (see the 1130z notes §2).

What is NEW in this verifier relative to K3174's own B0-B8 (q<=41) and to
the 1100z kit's C7 (chi level, asym rows only):

  (i)  value-level (exact equality, not chi) check of the identity in the
       kdet chart, over ALL line orbits per q (asym + twin rows; of the
       2(q+1) orbits only the 2 spread orbits are skipped: m(u0,v0)=0
       makes the row normalization undefined and PN is stated for
       non-spread lines),
  (ii) the row-invariant T0 identity n^2 - 4 Nu Nv = m(u0,v2)^2 = m2
       (Lemma Z + normalization, proved in the 1130z notes §1) checked
       per line,
  (iii) zero-set, chi-level and kappa_q = -2/Dg2^2 closed form,
       chi(Dg2^2) = -1, hence chi(Delta_c) = -chi(-2) * (-1)^c *
       chi(t_a + t(c)) — the 1100z C7 disc law at chi level.

Verification is an independent cross-check (different chart and code path
than verify_pn.py / verify_anchor_transfer.py), not part of any proof.
"""
import json
import sys

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4  # noqa: E402
from oddq_norm_model_fast import build_geometry_fast as build_geometry  # noqa: E402
from oddq_census_q19 import apply_patch, structure  # noqa: E402
from probe_t3proof import chi  # noqa: E402


def verify_q(q):
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    g2 = M['g2']; tau = M['tau']
    fadd, fsub, trace_K = M['fadd'], M['fsub'], M['trace_K']
    tau_K = F._pow(g2, (q + 1) // 2)
    inv2 = (q + 1) // 2
    ncls = q + 1
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li
    all_rows = sorted(rep_line)  # ALL 2(q+1) line orbits

    Dg2 = fsub(g2, F.frob(g2))
    invDg2 = F.inv(Dg2)
    Dg2sq = F.mul(Dg2, Dg2)

    def split(x):
        xq = F.frob(x)
        bb = F.mul(fsub(x, xq), invDg2)
        aa = fsub(x, F.mul(bb, g2))
        return aa % q, bb % q

    def to_gfq(x):
        if x == 0:
            return 0
        a, b = split(x)
        if b != 0 or a == 0:
            return None
        return a % q

    assert to_gfq(Dg2sq) is not None, "Dg2^2 must lie in GF(q)"
    Dg2sq_g = to_gfq(Dg2sq)

    def kdet(x, y):
        v = F.mul(fsub(F.mul(F.frob(x), y), F.mul(x, F.frob(y))), invDg2)
        if v == 0:
            return 0
        return to_gfq(v)

    eta = F._pow(g2, q + 1)
    eta_g = to_gfq(eta)
    assert eta_g is not None and eta_g != 0
    theta = F._pow(g2, q - 1)
    m2 = F.mul(F.mul(tau, tau), F.mul(tau_K, tau_K))
    t_glob = {}
    for c in range(ncls):
        tc = F.mul(m2, F._pow(theta, c))
        t_glob[c] = ((q - trace_K(tc) % q) % q * inv2) % q

    gcs = {c: F._pow(g2, c) for c in range(ncls)}
    kappa_closed = (-2 * pow(Dg2sq_g, q - 2, q)) % q

    exact_bad = 0; exact_tot = 0
    zero_bad = 0
    chi_bad = 0; chi_tot = 0
    t0_bad = 0
    spread_skipped = 0
    gam_vals = set()
    for j in all_rows:
        li = rep_line[j]
        u0 = point_list[line_list[li][0]]
        v0 = point_list[line_list[li][1]]
        m = fsub(F.mul(F.frob2[u0], v0), F.mul(u0, F.frob2[v0]))
        if m == 0:
            # spread line (v0/u0 in K*, every pair on it has m = 0): the row
            # normalization is undefined; the theorem is stated for
            # non-spread lines only (asym + twin rows are all non-spread)
            spread_skipped += 1
            continue
        s_norm = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0, F.inv(s_norm))
        Nu = F._pow(u0, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        t_a = (trace_K(Gk) * inv2) % q
        # T0 row identity: n^2 - 4 Nu Nv == m2
        T0 = fsub(F.mul(n, n), F.mul(F.mul(4 % q, Nu), Nv))
        if T0 != m2:
            t0_bad += 1
        for c in range(ncls):
            al = kdet(Nu, gcs[c]); be = kdet(n, gcs[c]); ga = kdet(Nv, gcs[c])
            Dl = (be * be - 4 * al * ga) % q
            tt = (t_a + t_glob[c]) % q
            pred = (-2 * pow(eta_g, c, q) * tt * pow(Dg2sq_g, q - 2, q)) % q
            exact_tot += 1
            if Dl != pred:
                exact_bad += 1
            if (tt == 0) != (Dl == 0):
                zero_bad += 1
            if tt != 0 and Dl != 0:
                chi_tot += 1
                gam_vals.add(chi(q, Dl) * chi(q, tt) * ((-1) ** c))
    gam = sorted(gam_vals)
    return dict(q=q, orbits=len(all_rows), spread_skipped=spread_skipped, t0_bad=t0_bad,
                exact_bad=exact_bad, exact_tot=exact_tot,
                zero_bad=zero_bad, chi_bad=(len(gam) - 1), chi_tot=chi_tot,
                gamma_q=(gam[0] if len(gam) == 1 else None),
                kappa_closed=kappa_closed,
                chi_Dg2sq=chi(q, Dg2sq_g),
                minus_chi_m2=(-chi(q, (q - 2) % q)))


def main():
    out = []
    argv = sys.argv[1:]
    qs = []
    i = 0
    while i < len(argv):
        if argv[i] == '--json':
            i += 2
            continue
        qs.append(argv[i])
        i += 1
    for a in qs:
        r = verify_q(int(a))
        out.append(r)
        print(f"q={r['q']:3d} orbits={r['orbits']:3d} spread {r['spread_skipped']} T0 {r['t0_bad']} "
              f"exact {r['exact_bad']}/{r['exact_tot']} zero {r['zero_bad']} "
              f"chi {r['chi_bad']}/{r['chi_tot']} gamma_q={r['gamma_q']} "
              f"kappa_closed={r['kappa_closed']} chi(Dg2^2)={r['chi_Dg2sq']}")
    args = sys.argv
    for i, a in enumerate(args):
        if a == '--json':
            with open(args[i + 1], 'w') as f:
                json.dump(out, f, indent=1)
            print('wrote', args[i + 1])
            break


if __name__ == '__main__':
    main()
