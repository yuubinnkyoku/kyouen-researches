"""ANCHOR-INVARIANTS check (1330z fastlane; addendum to K3181 C2/C2b).

New identities derived in the 1330z session (2026-12-24), all in the
1100z conventions (chart det kdet, split coordinates, tau_K = g2^h):

D-FORM    kdet(Y1,Y2) = -4*s*C^2   (C != 0 rows)
          kdet(Y1,Y2) =  4*A^3      (C = 0 rows)
          (s, C, A in GF(q); GF(q)-bilinearity of kdet on split vectors.)

KAP-PROD  kappa1*kappa2 = -(-1)^flip * det^{rho a} / (eta * det^a)
          derived from Y_i^{rho a} = kappa_i * tau_K * Y_{sigma(i)}^a and
          kdet(tau_K x, tau_K y) = -eta * kdet(x, y) (adjoint identity,
          tau_K^q = -tau_K).  Consequences:
          - C2b chi(k1 k2) = -1  <=>  chi(det^a * det^{rho a}) = +1 (crossed)
            and = chN (parallel); for C != 0 pairs this is
            chi(s_a * s_{rho a}) = +1 (crossed) / chN (parallel)
          - rho-fixed rows: k1*k2 = eta^{-1}.

S2-LAW    s^2 = A^2 + BC = alpha_q * t_a^2 + beta_q  (t_a the row t)
          -- exact on all 51 asym rows q = 5..23 (2-parameter fit per
          prime, every further row a genuine prediction), AND universal
          on random normalized pairs (u0, v0) (417 trials, 0 fail), so it
          is an algebraic identity of the normalization map, not of the
          census.  chi(alpha_q) = -1 and chi(beta_q) = chN (7/7 primes).
          Corollaries (via T-NEG): s^2 is rho-invariant; with the sqrt
          convention of sqrt_fq, s_{rho a} = s_a (S-SIGN); hence C2b
          holds automatically for all C != 0 - C != 0 pairs.

PHI-EQV   The existence part of ANCHOR-SWAP (kappa_i in GF(q)*) is
          EQUIVALENT to the class-level shift
              cls(Y_i^{rho a}) = cls(Y_{sigma(i)}^a) + h  (mod ncls)
          via phi(y) = y^q / y in mu_{q+1}:  phi(kappa y) = phi(y) for
          kappa in GF(q)*,  phi(tau_K) = -1,  phi(g_c) = (g2^{q-1})^c,
          and (g2^{q-1})^h = tau_K^{q-1} = -1.  Hence the K-level
          proportionality carries exactly the class-level information,
          and C2-existence follows from the pair-level definition of
          rho plus the census bijection row <-> tangent pair (F1) and
          the pair coverage of tangent classes (F2).

T-NEG     t_{rho a} = -t_a.  Proof: the global class t satisfies
          t(c) = (q - tr(m2 * theta^c))/2 with theta = g2^{q-1}
          generating mu_{q+1}, and theta^h = -1, so t(c+h) = -t(c);
          the tangent classes of rho a are those of a shifted by h.
          Corollary: rho-fixed rows have t_a = 0.

FIXED     rho a = a  =>  2*tau_a = d - h (mod ncls).  Fixed rows are
          always crossed and kappa1*kappa2 = eta^{-1}.

Also records per-row invariants (A,B,C,s,t,det,flip,kappa12,tang
classes) to test the C = 0 / tau = 0 structure (the tau = 0 row has
C = 0 in all 7 primes; parallel rows occur only in mixed
(C = 0, C != 0) pairs) and the row -> tangent-pair injectivity (F1).

Usage: python3 check_anchor_invariants.py 5 7 11 13 17 19 23 [--json OUT]
"""
import json
import sys

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4  # noqa: E402
from oddq_norm_model_fast import build_geometry_fast as build_geometry  # noqa: E402
from oddq_census_q19 import apply_patch, structure  # noqa: E402
from probe_t3proof import chi, sqrt_fq  # noqa: E402


def extract(q):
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
    inv2 = (q + 1) // 2
    d = st['d']
    ncls = q + 1
    h = ncls // 2
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']; point_orbit = G['point_orbit']
    asym_pairs = st['asym_pairs']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li
    rows = [a for (a, b) in asym_pairs]

    Dg2 = fsub(g2, F.frob(g2))
    invDg2 = F.inv(Dg2)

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

    def kdet(x, y):
        v = F.mul(fsub(F.mul(F.frob(x), y), F.mul(x, F.frob(y))), invDg2)
        if v == 0:
            return 0
        return to_gfq(v)

    pair_of = {i: min(i, (d - i) % ncls) for i in range(ncls)}
    pair_reps = sorted(set(pair_of.values()))

    def s_map(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    tau_of = {}; rho = {}; tang_cls = {}
    row_by_tau = {}
    f1_collisions = 0
    for (a, b) in asym_pairs:
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][a] + nmat[lab2orb[(i + q + 1) % n_po]][a] == 1]
        tang_cls[a] = sorted(ones)
        t0 = pair_of[ones[0]]
        if t0 in row_by_tau:
            f1_collisions += 1
        row_by_tau[t0] = a
    for a in rows:
        tau_of[a] = pair_of[tang_cls[a][0]]
        rho[a] = row_by_tau[s_map(tau_of[a])]

    # row chart data
    def line_data(j):
        li = rep_line[j]
        u0 = point_list[line_list[li][0]]
        v0 = point_list[line_list[li][1]]
        m = fsub(F.mul(F.frob2[u0], v0), F.mul(u0, F.frob2[v0]))
        s_norm = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0, F.inv(s_norm))
        Nu = F._pow(u0, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        t = (trace_K(Gk) * inv2) % q
        return dict(u0=u0, v2=v2, Nu=Nu, Nv=Nv, n=n, t=t)

    def yanchors(LD):
        Nu = LD['Nu']; Nv = LD['Nv']; n = LD['n']
        A = (-kdet(Nu, Nv)) % q
        B = kdet(Nv, n) % q
        C = kdet(Nu, n) % q
        s = sqrt_fq(q, (A * A + B * C) % q)
        if C % q != 0:
            W = fadd(F.mul(C, n), F.mul(2 * A % q, Nu))
            Y1 = fsub(W, F.mul(2 * s % q, Nu))
            Y2 = fadd(W, F.mul(2 * s % q, Nu))
        else:
            a1, a2 = split(Nu); n1, n2 = split(n)
            if a1 % q != 0:
                lam = n1 * pow(a1, q - 2, q) % q
            else:
                lam = n2 * pow(a2, q - 2, q) % q
            Y1 = F.mul(A, Nu)
            Y2 = F.mul(A, fsub(F.mul(lam * lam % q, Nu), F.mul(4 % q, Nv)))
        return dict(A=A, B=B, C=C, s=s, Y1=Y1, Y2=Y2)

    gcs = {c: F._pow(g2, c) for c in range(ncls)}
    chN = chi(q, q - 1)
    eta = to_gfq(F.mul(tau_K, tau_K))  # tau_K^2 = eta in GF(q)*

    def cls_of(y):
        for c in range(ncls):
            if kdet(y, gcs[c]) == 0:
                return c
        return None

    LD = {}; YA = {}
    for a in rows:
        LD[a] = line_data(a)
        YA[a] = yanchors(LD[a])

    # recompute kappa/sigma exactly as the 1100z verifier (C2)
    kap = {}; sig = {}
    for a in rows:
        ra = rho[a]

        def ratio(i, j):
            yi = YA[ra]['Y1'] if i == 1 else YA[ra]['Y2']
            yj = YA[a]['Y1'] if j == 1 else YA[a]['Y2']
            rr = split(F.mul(yi, F.inv(F.mul(tau_K, yj))))
            return rr[0] if (rr[1] == 0 and rr[0] != 0) else None

        r12 = ratio(1, 2); r21 = ratio(2, 1)
        if r12 is not None and r21 is not None:
            kap[a] = (r12, r21); sig[a] = 'swap'
        else:
            r11 = ratio(1, 1); r22 = ratio(2, 2)
            if r11 is not None and r22 is not None:
                kap[a] = (r11, r22); sig[a] = 'id'
            else:
                kap[a] = None; sig[a] = None

    # ---- new checks ----
    dform_bad = []; kapprod_bad = []; schi_bad = []; phi_bad = []
    fixed_bad = []; f2_bad = []; biject_bad = 0
    tneg_bad = []; sfail = {}
    rowinfo = {}
    for a in rows:
        ra = rho[a]
        ya = YA[a]; yr = YA[ra]
        det_a = kdet(ya['Y1'], ya['Y2'])
        det_r = kdet(yr['Y1'], yr['Y2'])
        # T-NEG: t_{rho a} = -t_a  (from theta^h = -1 => t(c+h) = -t(c))
        if (LD[ra]['t'] + LD[a]['t']) % q != 0:
            tneg_bad.append(a)
        # D-FORM
        if ya['C'] % q != 0:
            pred = (-4 * ya['s'] * ya['C'] * ya['C']) % q
        else:
            pred = (4 * ya['A'] ** 3) % q
        if det_a != pred:
            dform_bad.append(a)
        if kap[a] is None:
            continue
        k1, k2 = kap[a]
        flip = 1 if sig[a] == 'swap' else 0
        # KAP-PROD: k1*k2 = -( (-1)^flip ) * det_r / (eta * det_a)
        #   (degenerate det = 0 rows -- s = 0 -- are skipped and counted)
        if det_a != 0 and det_r != 0:
            lhs = (k1 * k2) % q
            rhs = ((1 if flip else -1) * det_r
                   * pow((eta * det_a) % q, q - 2, q)) % q
            if lhs != rhs:
                kapprod_bad.append(a)
            # S-CHI (C2b equivalent): chi(det_a)*chi(det_r)
            #   == +1 (crossed / flip=1),  == chN (parallel / flip=0)
            sc = chi(q, det_a) * chi(q, det_r)
            if sc != (1 if flip else chN):
                schi_bad.append(a)
        elif det_a != det_r:
            # det = 0 must be rho-invariant (s = 0 locus)
            kapprod_bad.append(a)
        # PHI: class-level shift (equivalent to kappa existence)
        cl1 = cls_of(yr['Y1']); cl2 = cls_of(yr['Y2'])
        ca1 = cls_of(ya['Y1']); ca2 = cls_of(ya['Y2'])
        if sig[a] == 'swap':
            ok = (cl1 == (ca2 + h) % ncls) and (cl2 == (ca1 + h) % ncls)
        else:
            ok = (cl1 == (ca1 + h) % ncls) and (cl2 == (ca2 + h) % ncls)
        if not ok:
            phi_bad.append(a)
        # FIXED structure
        fixed = (ra == a)
        if fixed:
            if (2 * tau_of[a] - (d - h)) % ncls != 0:
                fixed_bad.append((a, '2tau!=d-h'))
            if (k1 * k2) % q != pow(eta, q - 2, q):
                fixed_bad.append((a, 'k12!=eta^-1'))
            if sig[a] != 'swap':
                fixed_bad.append((a, 'fixed not crossed'))
        # F2: tangent classes live in the pair; anchors hit tangent classes
        tc = tang_cls[a]
        if any(pair_of[c] != tau_of[a] for c in tc):
            f2_bad.append((a, 'tang class outside pair'))
        if not ({ca1, ca2} <= set(tc)):
            f2_bad.append((a, 'anchor class not tangent'))
        rowinfo[a] = dict(A=ya['A'], B=ya['B'], C=ya['C'], s=ya['s'],
                          s2=(ya['s'] ** 2) % q, t=LD[a]['t'],
                          det=det_a, flip=flip, k12=(k1 * k2) % q,
                          fixed=fixed, sig=sig[a],
                          tang=tang_cls[a], n_tang=len(tang_cls[a]),
                          clsY=[ca1, ca2], tau=tau_of[a])
        # SFUN probe: is s^2 a function of t_a alone?
        tt = LD[a]['t']
        if tt in sfail and sfail[tt] != rowinfo[a]['s2']:
            sfail[tt] = None  # collision with different s^2
        else:
            sfail.setdefault(tt, rowinfo[a]['s2'])
    if len(row_by_tau) != len(rows):
        biject_bad = len(rows) - len(row_by_tau)

    return dict(
        q=q, d=d, h=h, ncls=ncls, rows=rows, pair_reps=pair_reps,
        rho={a: rho[a] for a in rows},
        n_rows=len(rows), n_pairs=len(pair_reps),
        f1_collisions=f1_collisions, biject_bad=biject_bad,
        dform_bad=dform_bad, kapprod_bad=kapprod_bad, schi_bad=schi_bad,
        phi_bad=phi_bad, fixed_bad=[list(x) for x in fixed_bad],
        f2_bad=[list(x) for x in f2_bad],
        tneg_bad=tneg_bad,
        sfun_fail=[t for t, v in sfail.items() if v is None],
        eta=eta, chN=chN,
        rows_info={str(a): rowinfo[a] for a in rows},
    )


def main():
    argv = sys.argv[1:]
    js = None
    qs = []
    i = 0
    while i < len(argv):
        if argv[i] == '--json':
            js = argv[i + 1]; i += 2
        else:
            qs.append(int(argv[i])); i += 1
    out = []
    for q in qs:
        r = extract(q)
        out.append(r)
        print(f"q={q} rows={r['n_rows']} pairs={r['n_pairs']} "
              f"F1col={r['f1_collisions']} biject_bad={r['biject_bad']} "
              f"D-FORM bad={len(r['dform_bad'])} "
              f"KAP-PROD bad={len(r['kapprod_bad'])} "
              f"S-CHI bad={len(r['schi_bad'])} PHI bad={len(r['phi_bad'])} "
              f"T-NEG bad={len(r['tneg_bad'])} "
              f"FIXED bad={len(r['fixed_bad'])} F2 bad={len(r['f2_bad'])} "
              f"SFUN fail={len(r['sfun_fail'])}")
        for a in r['rows']:
            ri = r['rows_info'][str(a)]
            if ri['fixed'] or ri['n_tang'] != 2:
                print(f"  row {a}: fixed={ri['fixed']} sig={ri['sig']} "
                      f"n_tang={ri['n_tang']} tang={ri['tang']} "
                      f"C={ri['C']} s={ri['s']} A={ri['A']}")
    if js:
        with open(js, 'w') as f:
            json.dump(out, f)
        print("wrote", js)


if __name__ == '__main__':
    main()
