"""Extended KAP probe (1308z fastlane, K3187 residual 10-4 follow-up).

Same row extraction as the kit's probe_kappa_scale.py, plus per-row
K-level class/scale data for the NON-anchor row elements (Nu, Nv, n)
and mod-4 class bits, for an extended chi-pool search on
u_a = chi(kap_1^a), chi(kap_2^a), chi(r_a).

Motivation: for any y in K*, the decomposition y = kap(y)*g2^{cls(y)}
gives chi(N(y)) = (-1)^{cls(y)} (N-ANCHOR identity, K3190 erratum) --
so every "norm character" factor in a pool is just a class parity.
The original 18-factor pool therefore contained only class PARITIES
of Nu/Nv; the SCALES kap(Nu), kap(Nv), kap(n) and the classes of
Nv/n themselves were absent. This probe records them.

Usage: python3 probe_kap_ext.py 5 7 11 13 [--json OUT]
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
                if nmat[lab2orb[i]][a] + nmat[lab2orb[(i + q + 1) % (2 * (q + 1))]][a] == 1]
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

    def cls_of(y):
        for c in range(ncls):
            if kdet(y, gcs[c]) == 0:
                return c
        return None

    LD = {}; YA = {}
    for a in rows:
        LD[a] = line_data(a)
        YA[a] = yanchors(LD[a])

    kapS = {}
    for a in rows:
        ya = YA[a]
        c1 = cls_of(ya['Y1']); c2 = cls_of(ya['Y2'])
        k1 = to_gfq(F.mul(ya['Y1'], F.inv(gcs[c1])))
        k2 = to_gfq(F.mul(ya['Y2'], F.inv(gcs[c2])))
        kapS[a] = (c1, c2, k1, k2)

    def norm_gfq(x):
        return to_gfq(F.mul(x, F.frob(x)))

    # extended per-row records
    rowinfo = {}
    for a in rows:
        ya = YA[a]; ld = LD[a]
        c1, c2, ks1, ks2 = kapS[a]
        clsNu = cls_of(ld['Nu']); clsNv = cls_of(ld['Nv']); clsN = cls_of(ld['n'])
        kapNu = to_gfq(F.mul(ld['Nu'], F.inv(gcs[clsNu])))
        kapNv = to_gfq(F.mul(ld['Nv'], F.inv(gcs[clsNv])))
        kapN = to_gfq(F.mul(ld['n'], F.inv(gcs[clsN])))
        det_a = kdet(ya['Y1'], ya['Y2'])
        rowinfo[str(a)] = dict(
            A=ya['A'], B=ya['B'], C=ya['C'], s=ya['s'], t=ld['t'],
            det=det_a, tau=tau_of[a], clsY=[c1, c2],
            kapS1=ks1, kapS2=ks2, r=(ks1 * pow(ks2, q - 2, q)) % q,
            fixed=(rho[a] == a),
            clsNu=clsNu, clsNv=clsNv, clsN=clsN,
            kapNu=kapNu, kapNv=kapNv, kapN=kapN,
            NNu=norm_gfq(ld['Nu']), NNv=norm_gfq(ld['Nv']),
            Nn=norm_gfq(ld['n']),
        )
    # frame-level data (constant across rows)
    W = LD[rows[0]]['W']
    clsW = cls_of(W)
    kapW = to_gfq(F.mul(W, F.inv(gcs[clsW])))
    eta_g = to_gfq(F.mul(tau_K, tau_K))
    frame = dict(clsW=clsW, kapW=kapW, NW=norm_gfq(W), eta=eta_g)
    if verbose:
        print(f"q={q}: rows={len(rows)} frame clsW={clsW}")
    return dict(q=q, frame=frame,
                rho={str(a): rho[a] for a in rows},
                rows_info=rowinfo)


def main():
    args = sys.argv[1:]
    outjson = None
    if '--json' in args:
        i = args.index('--json')
        outjson = args[i + 1]
        args = args[:i] + args[i + 2:]
    qs = [int(x) for x in args] if args else [5, 7, 11, 13]
    all_data = [extract(q) for q in qs]
    if outjson:
        json.dump(all_data, open(outjson, 'w'), indent=1)
        print('wrote', outjson)
    else:
        print(json.dumps(all_data)[:400])


if __name__ == '__main__':
    main()
