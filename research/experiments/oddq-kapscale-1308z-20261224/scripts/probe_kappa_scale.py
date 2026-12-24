"""KAPPA-SCALE probe (1308z fastlane, K3187 residual 10-4).

Decomposition (from PHI-EQV's section y = kappa*g2^cls(y), kappa in GF(q)*):
every anchor Y_i^a (i = 1, 2) of row a factors uniquely as

    Y_i^a = kap_i^a * g2^{cls(Y_i^a)},   kap_i^a in GF(q)*

(the g2-power carries exactly the class information; kap_i^a is the
irreducible GF(q)* scale of the anchor). Consequences (proved by
substitution, verified here):

K-DECOMP  pair kappa values are pure ratios of per-row scales:
          swap: kappa_1(a) = kap_1^{rho a} / kap_2^a,
                kappa_2(a) = kap_2^{rho a} / kap_1^a
          id:   kappa_1(a) = kap_1^{rho a} / kap_1^a,
                kappa_2(a) = kap_2^{rho a} / kap_2^a

KAP-PROD-R  the per-row scale PRODUCT is a row-invariant function:
          kap_1^a * kap_2^a = W * P / g2^{c1+c2}
          (P = C^2 if C != 0 else A^2; from Y-PROD Y1*Y2 = W*P).
          [checked here in the form Y1*Y2 == W*P and
           kap1*kap2 == (W*P/g2^{c1+c2}) projected to GF(q)]

Also records kap_i^a, chi(kap_i^a) and all row invariants for pattern
search on the individual scales.

Usage: python3 probe_kappa_scale.py 5 7 11 13 17 19 23 [--json OUT]
"""
import json
import sys

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4  # noqa: E402
from oddq_norm_model_fast import build_geometry_fast as build_geometry  # noqa: E402
from oddq_census_q19 import apply_patch, structure  # noqa: E402
from probe_t3proof import chi, sqrt_fq  # noqa: E402


def extract(q, verbose=True):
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
    line_orbit = G['line_orbit']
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

    def s_map(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    tau_of = {}; rho = {}; tang_cls = {}
    row_by_tau = {}
    for (a, b) in asym_pairs:
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][a] + nmat[lab2orb[(i + q + 1) % n_po]][a] == 1]
        tang_cls[a] = sorted(ones)
        t0 = pair_of[ones[0]]
        row_by_tau[t0] = a
    for a in rows:
        tau_of[a] = pair_of[tang_cls[a][0]]
        rho[a] = row_by_tau[s_map(tau_of[a])]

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
        W = fsub(F.mul(n, n), F.mul(F.mul(4 % q, Nu), Nv))
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        t = (trace_K(Gk) * inv2) % q
        return dict(u0=u0, v2=v2, Nu=Nu, Nv=Nv, n=n, W=W, t=t)

    def yanchors(LD):
        Nu = LD['Nu']; Nv = LD['Nv']; n = LD['n']
        A = (-kdet(Nu, Nv)) % q
        B = kdet(Nv, n) % q
        C = kdet(Nu, n) % q
        s = sqrt_fq(q, (A * A + B * C) % q)
        if C % q != 0:
            Wk = fadd(F.mul(C, n), F.mul(2 * A % q, Nu))
            Y1 = fsub(Wk, F.mul(2 * s % q, Nu))
            Y2 = fadd(Wk, F.mul(2 * s % q, Nu))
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
    eta = to_gfq(F.mul(tau_K, tau_K))

    def cls_of(y):
        for c in range(ncls):
            if kdet(y, gcs[c]) == 0:
                return c
        return None

    LD = {}; YA = {}
    for a in rows:
        LD[a] = line_data(a)
        YA[a] = yanchors(LD[a])

    # per-row scales kap_i = Y_i / g2^{cls(Y_i)}
    kapS = {}
    for a in rows:
        ya = YA[a]
        c1 = cls_of(ya['Y1']); c2 = cls_of(ya['Y2'])
        k1 = to_gfq(F.mul(ya['Y1'], F.inv(gcs[c1])))
        k2 = to_gfq(F.mul(ya['Y2'], F.inv(gcs[c2])))
        kapS[a] = (c1, c2, k1, k2)

    # pair kappa by ratio method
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

    fails = {'K-DECOMP': [], 'KAP-PROD-R': [], 'Y-PROD': [], 'W-CONST': [],
             'ROW-ID': [], 'PARTNER-SYM': [], 'CHI-NG2': [], 'SCALE-C2B': []}
    W = LD[rows[0]]['W']
    # W-CONST: W is the same K-element for every row (frame constant mu^2)
    if len({LD[a]['W'] for a in rows}) != 1:
        fails['W-CONST'].append('distinct W')
    # CHI-NG2: chi(N(g2)) = -1  (g2 generates K*, generator is nonsquare)
    Ng2 = to_gfq(F._pow(g2, q + 1))
    if chi(q, Ng2) != -1:
        fails['CHI-NG2'].append(Ng2)
    for a in rows:
        ya = YA[a]
        c1, c2, ks1, ks2 = kapS[a]
        P = (ya['C'] ** 2) % q if ya['C'] % q != 0 else (ya['A'] ** 2) % q
        # Y-PROD
        if F.mul(ya['Y1'], ya['Y2']) != F.mul(W, P):
            fails['Y-PROD'].append(a)
        # ROW-ID (C != 0 rows): six row-internal kdet identities
        if ya['C'] % q != 0:
            Nu = LD[a]['Nu']; Nv = LD[a]['Nv']; n = LD[a]['n']
            A, C, s = ya['A'], ya['C'], ya['s']
            for got, wantv in [
                (kdet(ya['Y1'], Nu), (-C * C) % q),
                (kdet(ya['Y2'], Nu), (-C * C) % q),
                (kdet(ya['Y1'], Nv), (-(A - s) * (A - s)) % q),
                (kdet(ya['Y2'], Nv), (-(A + s) * (A + s)) % q),
                (kdet(ya['Y1'], n), (2 * C * (A - s)) % q),
                (kdet(ya['Y2'], n), (2 * C * (A + s)) % q),
            ]:
                if got != wantv:
                    fails['ROW-ID'].append((a, got, wantv))
        # KAP-PROD-R: kap1*kap2 == W*P/g2^{c1+c2} as GF(q) element
        gsum = F._pow(g2, (c1 + c2) % (q * q - 1) if c1 + c2 >= ncls else c1 + c2)
        rr = split(F.mul(F.mul(W, P), F.inv(gsum)))
        if rr[1] != 0 or rr[0] != (ks1 * ks2) % q:
            fails['KAP-PROD-R'].append((a, rr, (ks1 * ks2) % q))
        # K-DECOMP with wrap: g2 has order q^2-1, so a class shift
        # c' - c - h = k*(q+1) contributes Ng2^k with Ng2 = g2^{q+1}.
        if kap[a] is not None:
            ra = rho[a]
            c1r, c2r, ks1r, ks2r = kapS[ra]
            Ng2 = to_gfq(F._pow(g2, q + 1))
            def wrapped(cprime, c, ks_num, ks_den):
                e = cprime - c - h
                assert e % ncls == 0, (a, e)
                k = e // ncls
                return (ks_num * pow(ks_den, q - 2, q)
                        * pow(Ng2, k, q)) % q
            if sig[a] == 'swap':
                p1 = wrapped(c1r, c2, ks1r, ks2)
                p2 = wrapped(c2r, c1, ks2r, ks1)
            else:
                p1 = wrapped(c1r, c1, ks1r, ks1)
                p2 = wrapped(c2r, c2, ks2r, ks2)
            if p1 != kap[a][0] or p2 != kap[a][1]:
                fails['K-DECOMP'].append((a, (p1, p2), kap[a]))

    # PARTNER-SYM: kappa_1(rho a) = (eta*kappa_2(a))^{-1} (swap),
    #               kappa_1(rho a) = (eta*kappa_1(a))^{-1} (id); same for k2.
    eta_g = to_gfq(F.mul(tau_K, tau_K))
    for a in rows:
        ra = rho[a]
        if kap[a] is None or kap[ra] is None or ra == a:
            continue
        for (x, y) in ((0, 1), (1, 0)):  # (k1 vs k2) both directions
            ka = kap[a][x]; kb = kap[ra][x]
            partner = kap[a][1 - x] if sig[a] == 'swap' else kap[a][x]
            pred = pow((eta_g * partner) % q, q - 2, q)
            if pred != kb:
                fails['PARTNER-SYM'].append((a, x, pred, kb))
    # SCALE-C2B: chi(r_a)*chi(r_{rho a})*(-1)^{w1+w2} = -1 on every pair
    seen = set()
    for a in rows:
        ra = rho[a]
        key = tuple(sorted((a, ra)))
        if key in seen:
            continue
        seen.add(key)
        c1, c2, ks1, ks2 = kapS[a]
        c1r, c2r, ks1r, ks2r = kapS[ra]
        if sig[a] == 'swap':
            e1 = c1r - c2 - h; e2 = c2r - c1 - h
        else:
            e1 = c1r - c1 - h; e2 = c2r - c2 - h
        if e1 % ncls or e2 % ncls:
            fails['SCALE-C2B'].append((a, 'wrap non-integer', e1, e2))
            continue
        w1 = e1 // ncls; w2 = e2 // ncls
        r_a = (ks1 * pow(ks2, q - 2, q)) % q
        r_b = (ks1r * pow(ks2r, q - 2, q)) % q
        lhs = chi(q, r_a) * chi(q, r_b) * ((-1) ** (w1 + w2))
        if lhs != -1:
            fails['SCALE-C2B'].append((a, w1, w2, lhs))

    def norm_gfq(x):
        return to_gfq(F.mul(x, F.frob(x)))
    rowinfo = {}
    for a in rows:
        ya = YA[a]
        c1, c2, ks1, ks2 = kapS[a]
        det_a = kdet(ya['Y1'], ya['Y2'])
        rowinfo[str(a)] = dict(
            A=ya['A'], B=ya['B'], C=ya['C'], s=ya['s'], t=LD[a]['t'],
            det=det_a, tau=tau_of[a], clsY=[c1, c2],
            kapS1=ks1, kapS2=ks2, r=(ks1 * pow(ks2, q - 2, q)) % q,
            sig=sig[a], fixed=(rho[a] == a),
            k1=(kap[a][0] if kap[a] else None),
            k2=(kap[a][1] if kap[a] else None),
            clsNu=cls_of(LD[a]['Nu']), NNu=norm_gfq(LD[a]['Nu']),
            NNv=norm_gfq(LD[a]['Nv']),
        )
    if verbose:
        print(f"q={q}: fails={ {k: len(v) for k, v in fails.items()} }")
    return dict(q=q, d=d, h=h, eta=eta, chN=chi(q, q - 1), W=split(W),
                rho={str(a): rho[a] for a in rows},
                rows_info=rowinfo), fails


def main():
    args = sys.argv[1:]
    outjson = None
    if '--json' in args:
        i = args.index('--json')
        outjson = args[i + 1]
        args = args[:i] + args[i + 2:]
    qs = [int(x) for x in args] if args else [5, 7, 11, 13, 17, 19, 23]
    all_data = []
    tot = {}
    for q in qs:
        data, fails = extract(q)
        all_data.append(data)
        for k, v in fails.items():
            tot[k] = tot.get(k, 0) + len(v)
    print("TOTAL failures:", tot)
    if outjson:
        json.dump(all_data, open(outjson, 'w'), indent=1)
        print('wrote', outjson)


if __name__ == '__main__':
    main()
