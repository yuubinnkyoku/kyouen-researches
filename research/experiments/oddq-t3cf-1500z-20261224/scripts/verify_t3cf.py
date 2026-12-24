#!/usr/bin/env python3
"""T3-CF / PAIR-UW bundle verifier (odd-q norm model, asym rows).

Builds on the 1100z ANCHOR-TRANSFER extraction (same conventions, same
census/model sources) and checks the NEW claims discovered in the 1500z
session (K3193). All quantities recomputed from the census matrix and
K-level data, independently of the 1100z kit's stored outputs.

New claims (rows = asym rows, pairs = pair reps, s = s_map, rho, chN =
chi(-1), gamma_q = disc-law constant = -chi(-2), u[P] = tangent-row
delta product, xi(P) = eps-xor closed form, kappa/sigma = anchor swap):

C9  T3-CF (explicit rank-1 closed form of T3, 435 entries):
    T3(a,P) := E[a][sP]*E[rho a][P] equals
      chi(kappa_1(a)) * (-1)^(cls(Y_{sigma(2)}^a)+1)
      * gamma_q^xi(P) * (-1)^P * u[P]
    where sigma(2) = 1 for crossed (swap) rows, 2 for parallel (id)
    rows. This sharpens C5 (T3-RANK1) from "rank-1 exists" to an
    explicit row x pair factorization with named ingredients.

C10 PAIR-UW (51 pairs): u[P]*u[sP] = chN * (-1)^(P+sP).
    With C9 this is exactly the remaining pair-level content of
    C8/T3-UW (and hence of the UW (K3179) route).

C11 XI-INV: xi(sP) = xi(P) for every pair (s-invariance of the
    eps-xor function; needed so that the gamma_q^xi factor is
    compatible with C8).

C12 ANCHOR-SUM: cls(Y_1^a) + cls(Y_2^a) = d (mod ncls) for every
    row; equivalently {cls(Y_1), cls(Y_2)} = {tau_a, d - tau_a}.
    Corollary of the proved K3181 fact (tangent classes = anchor
    classes) + the pair structure; recorded here per row.

C13 BRIDGE (per-class swap chart bridge, 102 class checks at the
    tangent rows): for a = rP (tangent row of P), ra = rho a, and any
    class c of pair sP:
      vhat_{ra}(c) = chi(kappa_{i}^a) * (-1)^(m(c)+flip(c)) * chN
                     * vhat_a((c+h) mod ncls)
    with i = surviving anchor of ra at c (2 iff c = cls(Y_1^ra)),
    m(c) = [c+h >= ncls], flip(c) = [sigma_a(i) != j], j = surviving
    anchor of a at (c+h) mod ncls (2 iff it equals cls(Y_1^a)).
    Elementary from the adjoint identity det(mu x, y) = det(x, mu^q y)
    + the ext flip chi(det Y_1) = -chi(det Y_2); verified per class.

C14 SIG (the PAIR-UW sign identity, 51 pairs): with the C13 bridge,
    PAIR-UW reduces to the explicit sign identity
      chi(kappa_{i(sP)}^a) * chi(kappa_{i(d-sP)}^a)
        * (-1)^(m(sP)+m(d-sP)+flip(sP)+flip(d-sP))
      = chN * (-1)^(P+sP)
    (case B always holds: cls(Y_1^ra) is a class of pair sP because it
    is a tangent class of ra and sP = tau_{ra}; then the kappa factor
    is chi(kappa_1 kappa_2) = -1 by C2b, proved in K3189). C14 checks
    the full identity as stated, per pair.

Verification is an independent cross-check computed from the census
matrix and K-level data; it is not part of any proof.
Usage: python3 verify_t3cf.py 5 7 11 13 17 19 23 [--json OUT]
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
    entry = {}  # (a,P) -> dict of transfer ingredients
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
                entry[(a, P)] = dict(kind='tan', m=m, isB=isB, flip=0,
                                     eps2=None, ehat=ehat, ck1=ck1,
                                     vhat_ehat=vhat(a, ehat), pred=pred,
                                     actual=E[(ra, P)], Ea_sP=E[(a, Q)],
                                     ufac=1)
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
            entry[(a, P)] = dict(kind='sec', m=m, isB=0, flip=(1 if crossed else 0),
                                 eps2=eps2, ehat=ec1, ck1=ck1,
                                 vhat_ehat=vhat(a, ec1), pred=pred,
                                 actual=E[(ra, P)], Ea_sP=E[(a, Q)],
                                 ufac=(u[P] if eps2 else 1))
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

    return dict(
        q=q, d=d, h=h, ncls=ncls, rows=rows, pair_reps=pair_reps,
        rho={a: rho[a] for a in rows}, tau_of={a: tau_of[a] for a in rows},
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
        E={f"{a},{P}": E[(a, P)] for a in rows for P in pair_reps},
        eps1={f"{a},{P}": eps1[(a, P)] for a in rows for P in pair_reps},
        T3={f"{a},{P}": T3[(a, P)] for a in rows for P in pair_reps},
        vhat={f"{a},{c}": vhat(a, c) for a in rows for c in range(ncls)},
        entry={f"{a},{P}": entry[(a, P)] for (a, P) in entry},
        rowdata={str(a): dict(t=LD[a]['t'], A=YA[a]['A'], B=YA[a]['B'],
                              C=YA[a]['C'], s=YA[a]['s'],
                              clsY1=cls_of(YA[a]['Y1']), clsY2=cls_of(YA[a]['Y2']),
                              tau=tau_of[a], rho=rho[a])
                 for a in rows},
        s_map={str(P): s_map(P) for P in pair_reps},
    )


def run_checks(r):
    """New C9-C14 checks on one extract(q) result dict. Returns counters."""
    q = r['q']; rows = r['rows']; pairs = r['pair_reps']
    d = r['d']; ncls = q + 1; h = ncls // 2
    gam = r['gamma_q']
    chN = 1 if q % 4 == 1 else -1

    def chi_fq(x):
        x %= q
        if x == 0:
            return 0
        return 1 if pow(x, (q - 1) // 2, q) == 1 else -1

    u = {int(k): v for k, v in r['u'].items()}
    smap = {int(k): v for k, v in r['s_map'].items()}
    xi = {int(k): v for k, v in r['xi'].items()}
    kap = {int(k): v for k, v in r['kappa'].items()}
    rd = r['rowdata']; sig = r['sig']
    T3 = {tuple(map(int, k.split(','))): v for k, v in r['T3'].items()}
    vh = {tuple(map(int, k.split(','))): v for k, v in r['vhat'].items()}
    E = {tuple(map(int, k.split(','))): v for k, v in r['E'].items()}
    eps1 = {tuple(map(int, k.split(','))): v for k, v in r['eps1'].items()}

    c9_bad = c9_tot = 0
    for a in rows:
        ck1 = chi_fq(kap[a][0])
        s = sig[str(a)]
        cs2 = rd[str(a)]['clsY1'] if s == 'swap' else rd[str(a)]['clsY2']
        for P in pairs:
            c9_tot += 1
            pred = ck1 * ((-1) ** (cs2 + 1)) * (gam ** xi[P]) * ((-1) ** P) * u[P]
            if pred != T3[(a, P)]:
                c9_bad += 1

    c10_bad = 0
    for P in pairs:
        if u[P] * u[smap[P]] != chN * ((-1) ** (P + smap[P])):
            c10_bad += 1

    c11_bad = 0
    for P in pairs:
        if xi[smap[P]] != xi[P]:
            c11_bad += 1

    c12_bad = 0
    for a in rows:
        dd = rd[str(a)]
        if (dd['clsY1'] + dd['clsY2'] - d) % ncls != 0:
            c12_bad += 1
        if min(dd['clsY1'], (d - dd['clsY1']) % ncls) != dd['tau']:
            c12_bad += 1

    row_by_tau = {rd[str(a)]['tau']: a for a in rows}

    def mwrap(c):
        return 1 if c + h >= ncls else 0

    c13_bad = c13_tot = 0
    c14_bad = c14_tot = 0
    for P in pairs:
        a = row_by_tau[P]
        ra = rd[str(a)]['rho']
        sa = sig[str(a)]
        c1a = rd[str(a)]['clsY1']; c2a = rd[str(a)]['clsY2']
        c1ra = ((c2a if sa == 'swap' else c1a) + h) % ncls
        k1, k2 = kap[a]
        Q = smap[P]
        kapch = 1; acc = 1
        for c in (Q, (d - Q) % ncls):
            cp = (c + h) % ncls
            i = 2 if c == c1ra else 1
            j = 2 if cp == c1a else 1
            sgi = (2 if sa == 'swap' else 1) if i == 1 else (1 if sa == 'swap' else 2)
            flip = 1 if sgi != j else 0
            kap_i = (k1 if i == 1 else k2)
            # C13 bridge
            lhs = vh[(ra, c)] * vh[(a, cp)] * chN
            rhs = chi_fq(kap_i) * ((-1) ** (mwrap(c) + flip))
            c13_tot += 1
            if lhs != rhs:
                c13_bad += 1
            kapch *= chi_fq(kap_i)
            acc *= (-1) ** (mwrap(c) + flip)
        # C14 SIG
        c14_tot += 1
        if kapch * acc != chN * ((-1) ** (P + Q)):
            c14_bad += 1

    return dict(c9_bad=c9_bad, c9_tot=c9_tot, c10_bad=c10_bad,
                c11_bad=c11_bad, c12_bad=c12_bad,
                c13_bad=c13_bad, c13_tot=c13_tot,
                c14_bad=c14_bad, c14_tot=c14_tot)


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
        ck = run_checks(r)
        r['checks'] = ck
        allout.append(r)
        print(f"q={q:3d} rows={len(r['rows']):3d} pairs={len(r['pair_reps']):3d} "
              f"C9 T3-CF {ck['c9_bad']}/{ck['c9_tot']} "
              f"C10 PAIR-UW {ck['c10_bad']}/{len(r['pair_reps'])} "
              f"C11 XI-INV {ck['c11_bad']}/{len(r['pair_reps'])} "
              f"C12 ANCHOR-SUM {ck['c12_bad']}/{len(r['rows'])} "
              f"C13 BRIDGE {ck['c13_bad']}/{ck['c13_tot']} "
              f"C14 SIG {ck['c14_bad']}/{ck['c14_tot']}")
    if js:
        with open(js, 'w') as f:
            json.dump(allout, f, indent=1)
        print("wrote", js)


if __name__ == '__main__':
    main()
