#!/usr/bin/env python3
"""Anchor-transfer bundle verifier (odd-q norm model, asym rows).

Claims under test (all stated for every asym row a of the odd-q geometry,
ncls = q+1 classes, h = (q+1)//2, pair reps P, s(P) = s_map(P), rho = rho map,
tau_K = g2^((q+1)/2), eta = g2^(q+1) (chi(eta) = -1), chN = chi(-1)):

Y-anchors (row-canonical pair Y1_a, Y2_a in K = GF(q^2)):
  C != 0 rows: Y1 = C*n + 2(A-s)Nu, Y2 = C*n + 2(A+s)Nu
  C = 0 rows:  Y1 = A*Nu,           Y2 = A*(lam^2*Nu - 4*Nv)
  (A,B,C from kdet of (Nu,Nv),(Nv,n),(Nu,n); s^2 = A^2+BC.)

C1  UNIF-HALFBIT (unified half-bit formula):
    delta(a,c) = chN * chi(det(Y_i_a, g_c)) for the anchor i with det != 0,
    at every class c where the line a meets orbit pair c in 1 or 2 points
    (secant 2-point and tangent 1-point classes both included).
    [secant part for C!=0 = K3176 SEC-CHAR (proved); tangent part proved via
    VIETA+PLUECK+TANSEC chain in the session note; C=0 secant = chi(-A/alpha_c)
    equivalent up to squares; all re-verified here per entry.]

C2  ANCHOR-SWAP (Y-anchor version): for each row a there is a permutation
    sigma(a) in {id, swap} of {1,2} with
      Y_i_{rho a} = kappa_i(a) * tau_K * Y_{sigma(i)}_a  (i = 1,2)
    with kappa_i in GF(q)* (K-ratios GF(q)-rational). sigma = swap is the
    crossed variant (all rows q <= 13), sigma = id the parallel variant
    (first appears q = 17, rows 13-17), and
C2b chi(kappa1(a) * kappa2(a)) = -1 for every row, in both variants.

C3  T1c: for every sec-type (a,P) (P != tau_{rho a}):
    c_P(rho a) = (ext_{sP}(a) + h) mod ncls   (class indices mod ncls).

C4  RHO-TRANSFER (derived formula, per entry; crossed vs parallel):
    with m = [c_P(rho a) + h >= ncls] (raw integer wraparound),
    eps2 = 0 if the E-class of rho a on P is the representative class else 1,
    isB = [tangent case and c2 = cls(Y1_{rho a})],
    flip = 1 if sigma(a) = swap and P != tau_{rho a} else 0:
      E[rho a][P] = chN * (-1)^{m + isB + flip} * chi(kappa1(a))
                    * vhat_Y(a, ehat) * u[P]^eps2
    where ehat = ext_{sP}(a) in the sec case (T1c image of c_P(rho a)) and
    ehat = (c2 + h) mod ncls (a class of pair tau_a) in the tangent case.
C4b for tangent P: ehat is a class of pair tau_a (pair_of[ehat] == tau_a).

C5  T3-RANK1: T3(a,P) = E[a][sP] * E[rho a][P] is rank 1:
    T3(a,P) * T3(a0,P0) = T3(a,P0) * T3(a0,P) for all (a,P), fixed (a0,P0).

C6  EPS-XOR: eps1(a, sP) xor eps2(rho a, P) is a function xi(P) of P alone.

C8  T3-UW: T3(a,P) * T3(a,s(P)) is independent of a and equals chi(-1)
    (this is the step T3-RANK1 => UW of K3179, since
    T3(a,P)*T3(a,sP) = w_a(P)*w_{rho a}(P)).

C7  DISC-LAW: with t_a the row-t invariant and t(c) the global class-t:
    Delta_c(a) = 0  <=>  t_a + t(c) = 0, and for Delta != 0
    chi(Delta_c(a)) = gamma_q * (-1)^c * chi(t_a + t(c)) with gamma_q = +-1
    independent of the row (gamma_q recorded; q=11 was the known -1 case).

Verification is an independent cross-check computed from the census matrix
(nmat/labels) and K-level determinant data; it is not part of any proof.
Usage: python3 verify_anchor_transfer.py 5 7 11 13 17 19 [--json OUT]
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
    beta = F.mul(tau, tau)
    m2 = F.mul(beta, F.mul(tau_K, tau_K))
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

    # global t(c)
    theta = F._pow(g2, q - 1)
    t_glob = {}
    for c in range(ncls):
        tc = F.mul(m2, F._pow(theta, c))
        t_glob[c] = ((q - trace_K(tc) % q) % q * inv2) % q

    # pair / rho machinery
    pair_of = {i: min(i, (d - i) % ncls) for i in range(ncls)}
    pair_reps = sorted(set(pair_of.values()))
    row_by_tau = {}
    tang_cls = {}
    for (a, b) in asym_pairs:
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][a] + nmat[lab2orb[(i + q + 1) % n_po]][a] == 1]
        tang_cls[a] = sorted(ones)
        row_by_tau[pair_of[ones[0]]] = a

    def s_map(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    tau_of = {a: pair_of[tang_cls[a][0]] for a in rows}
    rho = {a: row_by_tau[s_map(tau_of[a])] for a in rows}

    # row chart data (Y-anchors)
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

    def pj(a, c):
        return nmat[lab2orb[c]][a] + nmat[lab2orb[(c + q + 1) % n_po]][a]

    def delta(a, c):
        li = rep_line[a]
        pts = [p for p in line_list[li]
               if orb_label[point_orbit[p]] % ncls == c]
        p = pj(a, c)
        if p in (1, 2):
            labs = orb_label[point_orbit[pts[0]]]
            return 1 if labs == c else -1
        return None

    def secclasses(a, P):
        """E-class (2-point or tangent rep) and ext-class of pair P for row a."""
        c1, c2 = P, (d - P) % ncls
        p1, p2 = pj(a, c1), pj(a, c2)
        if P == tau_of[a]:
            return c1, c2          # tangent pair: rep class first
        if p1 == 2:
            return c1, c2
        if p2 == 2:
            return c2, c1
        return None, None

    # build per-row chart objects
    LD = {}; YA = {}
    for a in rows:
        LD[a] = line_data(a)
        YA[a] = yanchors(LD[a])

    def vhat(a, c):
        Y1 = YA[a]['Y1']; Y2 = YA[a]['Y2']
        d1 = kdet(Y1, gcs[c]); d2 = kdet(Y2, gcs[c])
        if d1 != 0:
            return chN * chi(q, d1)
        if d2 != 0:
            return chN * chi(q, d2)
        return 0

    def cls_of(y):
        """class c with y in GF(q)* g_c (tangent-anchor class), or None."""
        for c in range(ncls):
            if kdet(y, gcs[c]) == 0:
                return c
        return None

    # E matrix, u[P], eps1
    u = {}
    for P in pair_reps:
        rP = row_by_tau[P]
        u[P] = delta(rP, P) * delta(rP, (d - P) % ncls)

    E = {}; eps1 = {}
    for a in rows:
        for P in pair_reps:
            if P == tau_of[a]:
                E[(a, P)] = delta(a, P)
                eps1[(a, P)] = 0
            else:
                sc, ec = secclasses(a, P)
                sel = 1 if sc == P else -1
                E[(a, P)] = delta(a, sc) * (1 if sel == 1 else u[P])
                eps1[(a, P)] = 0 if sel == 1 else 1

    # C1 unified half-bit
    c1_bad = 0; c1_tot = 0
    for a in rows:
        for c in range(ncls):
            dl = delta(a, c)
            if dl is None:
                continue
            c1_tot += 1
            if vhat(a, c) != dl:
                c1_bad += 1

    # C2 anchor swap (Y) + C2b: crossed (swap) or parallel (id) variant
    kap = {}; sig = {}
    c2_bad = 0; c2b_bad = 0
    c2_diag = {}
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
                c2_bad += 1
                kap[a] = None; sig[a] = None
                c2_diag[a] = {'11': ratio(1, 1), '12': r12,
                              '21': r21, '22': ratio(2, 2)}
                continue
        k1, k2 = kap[a]
        if chi(q, (k1 * k2) % q) != -1:
            c2b_bad += 1

    # C3 T1c + C4 transfer + C4b + C6 eps-xor
    c3_bad = 0; c3_tot = 0
    c4_bad = 0; c4_tot = 0; c4b_bad = 0; c4b_tot = 0
    epsxor = {}
    for a in rows:
        ra = rho[a]
        if kap[a] is None:
            continue
        crossed = (sig[a] == 'swap')
        k1, _ = kap[a]
        ck1 = chi(q, k1)
        for P in pair_reps:
            Q = s_map(P)
            if P == tau_of[ra]:
                # tangent case
                c2 = P
                m = 1 if c2 + h >= ncls else 0
                isB = 1 if cls_of(YA[ra]['Y1']) == c2 else 0
                ehat = (c2 + h) % ncls
                pred = chN * ((-1) ** (m + isB)) * ck1 * vhat(a, ehat)
                c4_tot += 1
                if pred != E[(ra, P)]:
                    c4_bad += 1
                # C4b: ehat is a class of pair tau_a
                c4b_tot += 1
                if pair_of[ehat] != tau_of[a]:
                    c4b_bad += 1
                continue
            # sec case for rho a on P
            c2, e2 = secclasses(ra, P)
            eps2 = 0 if c2 == P else 1
            m = 1 if c2 + h >= ncls else 0
            # C3: ext class of pair sP for row a
            if Q == tau_of[a]:
                c3_tot += 0  # T1c is a sec-type claim; skip tangent
                continue
            sc1, ec1 = secclasses(a, Q)
            c3_tot += 1
            if (c2 - ec1 - h) % ncls != 0:
                c3_bad += 1
            pred = (chN * ((-1) ** (m + 1)) if crossed
                    else chN * ((-1) ** m)) * ck1 * vhat(a, ec1) * ((u[P] if eps2 else 1))
            c4_tot += 1
            if pred != E[(ra, P)]:
                c4_bad += 1
            # C6 eps-xor
            x = eps1[(a, Q)] ^ eps2
            epsxor.setdefault(P, set()).add(x)

    # C5 T3 rank-1
    T3 = {}
    for a in rows:
        for P in pair_reps:
            T3[(a, P)] = E[(a, s_map(P))] * E[(rho[a], P)]
    a0 = rows[0]; P0 = pair_reps[0]
    c5_bad = 0; c5_tot = 0
    for a in rows:
        for P in pair_reps:
            c5_tot += 1
            if T3[(a, P)] * T3[(a0, P0)] != T3[(a, P0)] * T3[(a0, P)]:
                c5_bad += 1

    # C7 disc law
    c7_zero_bad = 0; c7_chi_bad = 0; c7_tot = 0
    gam_set = set()
    for a in rows:
        ta = LD[a]['t']
        Nu = LD[a]['Nu']; n = LD[a]['n']; Nv = LD[a]['Nv']
        for c in range(ncls):
            al = kdet(Nu, gcs[c]); be = kdet(n, gcs[c]); ga = kdet(Nv, gcs[c])
            Dl = (be * be - 4 * al * ga) % q
            tt = (ta + t_glob[c]) % q
            if tt == 0:
                if Dl != 0:
                    c7_zero_bad += 1
                continue
            if Dl == 0:
                c7_zero_bad += 1
                continue
            c7_tot += 1
            # chi(D) = gamma * (-1)^c * chi(tt): gamma determined up to global
            val = chi(q, Dl) * chi(q, tt) * ((-1) ** c)
            gam_set.add(val)
            if len(gam_set) > 1:
                c7_chi_bad += 1

    # C8 T3 -> UW: T3(a,P)*T3(a,sP) is P-only and = chi(-1) = w_a*w_{rho a}
    c8_bad = 0; c8_tot = 0; c8_val_bad = 0
    for P in pair_reps:
        vals = set()
        for a in rows:
            vals.add(T3[(a, P)] * T3[(a, s_map(P))])
            c8_tot += 1
        if len(vals) > 1:
            c8_bad += 1
        v = vals.pop() if len(vals) == 1 else None
        if v is not None and v != chN:
            c8_val_bad += 1

    xi = {P: (sorted(v)[0] if len(v) == 1 else None) for P, v in epsxor.items()}
    c6_bad = sum(1 for P in pair_reps if len(epsxor.get(P, {1, 0})) > 1)

    # --- rank1 analysis extras (1445z session) ---
    delta_vals = {}
    vhat_vals = {}
    for a in rows:
        for c in range(ncls):
            dl = delta(a, c)
            if dl is not None:
                delta_vals[(a, c)] = dl
            vh = vhat(a, c)
            if vh != 0:
                vhat_vals[(a, c)] = vh
    clsY = {a: (cls_of(YA[a]['Y1']), cls_of(YA[a]['Y2'])) for a in rows}
    LDd = {a: dict(A=YA[a]['A'], B=YA[a]['B'], C=YA[a]['C'], s=YA[a]['s'],
                   t=LD[a]['t']) for a in rows}
    secdata = {}
    for a in rows:
        for P in pair_reps:
            sc, ec = secclasses(a, P)
            secdata[(a, P)] = (sc, ec)
    tgl = {c: t_glob[c] for c in range(ncls)}
    # --- 1445z session extras: raw kdet(Y1,g_c), N(Y1), t_a for CORE analysis ---
    detY1 = {}; detY2 = {}; NY1 = {}; NY2 = {}
    for a in rows:
        y1 = YA[a]['Y1']; y2 = YA[a]['Y2']
        NY1[a] = to_gfq(F.mul(y1, F.frob(y1)))
        NY2[a] = to_gfq(F.mul(y2, F.frob(y2)))
        for c in range(ncls):
            detY1[(a, c)] = kdet(y1, gcs[c])
            detY2[(a, c)] = kdet(y2, gcs[c])
    # Ztilde(c,Q) for ALL classes c and pairs Q (class-level object)
    theta = F._pow(g2, q - 1)
    omega = F._pow(g2, (q - 1) // 2)
    # --- sign-function exports for the CORE proof chain ---
    # eps(u) := eta(1-theta^u) * omega^{u-h}  (should be +-1 in GF(q))
    eps = {}
    for uu in range(1, q + 1):
        val = F._pow(fsub(1 % q, F._pow(theta, uu)), (q - 1) // 2)
        eps[uu] = to_gfq(F.mul(val, F._pow(omega, (uu - h) % (2 * (q + 1)))))
    # eps_plus(u) := eta(1+theta^u) * omega^{u}
    epsp = {}
    for uu in range(1, q + 1):
        val = F._pow(fadd(1 % q, F._pow(theta, uu)), (q - 1) // 2)
        epsp[uu] = to_gfq(F.mul(val, F._pow(omega, uu % (2 * (q + 1)))))
    # c* := m2 * g2^{-d}  (structural fact: in GF(q))
    cstar_gfq = to_gfq(F.mul(m2, F.inv(F._pow(g2, d))))
    # b := m2 * omega^d  (conjecture: in GF(q))
    b_gfq = to_gfq(F.mul(m2, F._pow(omega, (-d) % (2 * (q + 1)))))
    # K1 := omega^{h(1-d)-d} * g_d^{(q-1)/2}
    K1 = to_gfq(F.mul(F._pow(omega, (h * (1 - d) - d) % (2 * (q + 1))), F._pow(F._pow(g2, d), (q - 1) // 2)))
    # Cstar := omega^{-d} * g_d^{(q-1)/2}
    Cstar = to_gfq(F.mul(F._pow(omega, (-d) % (2 * (q + 1))), F._pow(F._pow(g2, d), (q - 1) // 2)))
    Zt = {}
    for c in range(ncls):
        gc4 = F._pow(gcs[c], 4) if False else None
        # g_c^4 via repeated mul
        gc2 = F.mul(gcs[c], gcs[c]); gc4 = F.mul(gc2, gc2)
        th3c = F._pow(theta, (3 * c) % (2 * (q + 1)))
        base = F.mul(gc4, th3c)
        for Q in pair_reps:
            t1 = F._pow(theta, (Q - c) % (q + 1))
            t2 = F._pow(theta, (d - c - Q) % (q + 1))
            psi = F.mul(fsub(1 % q, t1), fsub(1 % q, t2))
            D2 = F.mul(Dg2, Dg2)
            val = F.mul(F.mul(base, psi), F.mul(gcs[d % ncls] if False else F._pow(g2, d), F.inv(D2)))
            Zt[(c, Q)] = to_gfq(val)
    return dict(
        Zt={f"{c}|{Q}": Zt[(c, Q)] for c in range(ncls) for Q in pair_reps},
        eps={str(k): v for k, v in eps.items()},
        epsp={str(k): v for k, v in epsp.items()},
        b_gfq=b_gfq, K1=K1, Cstar=Cstar, cstar_gfq=cstar_gfq,
        detY1={f"{a}|{c}": v for (a, c), v in detY1.items()},
        detY2={f"{a}|{c}": v for (a, c), v in detY2.items()},
        NY1={str(a): NY1[a] for a in rows},
        NY2={str(a): NY2[a] for a in rows},
        ta={str(a): LD[a]['t'] for a in rows},
        q=q, d=d, h=h, ncls=ncls, rows=rows, pair_reps=pair_reps,
        rho={a: rho[a] for a in rows}, tau_of={a: tau_of[a] for a in rows},
        E={f"{a}|{P}": E[(a, P)] for a in rows for P in pair_reps},
        eps1={f"{a}|{P}": eps1[(a, P)] for a in rows for P in pair_reps},
        T3={f"{a}|{P}": T3[(a, P)] for a in rows for P in pair_reps},
        delta_vals={f"{a}|{c}": v for (a, c), v in delta_vals.items()},
        vhat_vals={f"{a}|{c}": v for (a, c), v in vhat_vals.items()},
        clsY={str(a): clsY[a] for a in rows},
        LDd={str(a): LDd[a] for a in rows},
        secdata={f"{a}|{P}": list(secdata[(a, P)]) for a in rows for P in pair_reps},
        tgl={str(c): tgl[c] for c in range(ncls)},
        pair_of={str(i): pair_of[i] for i in range(ncls)},
        tang_cls={str(a): tang_cls[a] for a in rows},
        kap_full={str(a): (list(kap[a]) if kap[a] else None) for a in rows},
        chN=chN, u_full={str(P): u[P] for P in pair_reps},
        c1_bad=c1_bad, c1_tot=c1_tot,
        c2_bad=c2_bad, c2b_bad=c2b_bad,
        c3_bad=c3_bad, c3_tot=c3_tot,
        c4_bad=c4_bad, c4_tot=c4_tot, c4b_bad=c4b_bad, c4b_tot=c4b_tot,
        c5_bad=c5_bad, c5_tot=c5_tot,
        c6_bad=c6_bad, xi={str(P): xi[P] for P in pair_reps},
        c8_bad=c8_bad, c8_tot=c8_tot, c8_val_bad=c8_val_bad,
        c7_zero_bad=c7_zero_bad, c7_chi_bad=c7_chi_bad, c7_tot=c7_tot,
        gamma_q=(sorted(gam_set)[0] if len(gam_set) == 1 else None),
        kappa={str(a): kap[a] for a in rows},
        sig={str(a): sig[a] for a in rows},
        c2_diag={str(a): c2_diag[a] for a in c2_diag},
        u={str(P): u[P] for P in pair_reps},
    )


def main():
    argv = sys.argv[1:]
    js = None
    qs = []
    i = 0
    while i < len(argv):
        if argv[i] == '--json':
            js = argv[i + 1]
            i += 2
        else:
            qs.append(argv[i])
            i += 1
    allout = []
    for qs_ in qs:
        q = int(qs_)
        r = extract(q)
        allout.append(r)
        print(f"q={q:3d} rows={len(r['rows']):3d} pairs={len(r['pair_reps']):3d} "
              f"C1 {r['c1_bad']}/{r['c1_tot']} "
              f"C2 {r['c2_bad']} C2b {r['c2b_bad']} "
              f"C3 {r['c3_bad']}/{r['c3_tot']} "
              f"C4 {r['c4_bad']}/{r['c4_tot']} C4b {r['c4b_bad']}/{r['c4b_tot']} "
              f"C5 {r['c5_bad']}/{r['c5_tot']} C6 {r['c6_bad']} "
              f"C8 {r['c8_bad']}/{r['c8_tot']} val {r['c8_val_bad']} "
              f"C7 zero {r['c7_zero_bad']} chi {r['c7_chi_bad']}/{r['c7_tot']} "
              f"gamma_q={r['gamma_q']}")
    if js:
        with open(js, 'w') as f:
            json.dump(allout, f, indent=1)
        print("wrote", js)


if __name__ == '__main__':
    main()
