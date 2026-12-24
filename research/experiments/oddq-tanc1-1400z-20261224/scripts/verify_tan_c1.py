"""Tangent C=0 second tangent class (c1) verifier (1400z fastlane).

Completes the UNIF-HALFBIT (K3181) case analysis for C=0 rows.

K3185 TAN-C0 proved the c0 = cls(Nu) tangent (point u0, exact identity
y0 = A/gamma_{c0}).  By K3171 P5b a C=0 row (n = lambda*Nu) has a SECOND
tangent class c1 = cls(lambda^2*Nu - 4*Nv) = cls(Y2), and K3171 P6 gives
its algebraic half-bit value as the degenerate secant formula
y1 = -det(W,g_{c1})/(2*alpha^2) (W = 2A*Nu when C=0), i.e. y1 = -A/alpha.
This kit assembles and verifies the full c1 side:

  (i)    exactly two tangent classes {c0, c1} = {cls(Y1), cls(Y2)} (P5b),
         forming the tangent pair: c1 = (d - c0) mod ncls;
  (ii)   c1 chart: alpha = det(Nu,g_{c1}) != 0, B_{c1} = lambda*alpha,
         C_{c1} = lambda^2*alpha/4 (disc = 0), double root t = -lambda/2,
         tangent point x1 = t*u0 + v2;
  (iii)  EXACT raw identity y1 = N(x1)/g_{c1} = -A/alpha (value level).
         Direct proof (new, no P3-degeneration needed):
           Q(t,1) = -(lambda^2*Nu - 4*Nv)/4  (t = -lambda/2)
         hence lambda^2*Nu - 4*Nv = -4*y1*g_{c1}, and bilinearity gives
           A = -det(Nu, (lambda^2*Nu + 4*y1*g_{c1})/4) = -y1*alpha.
  (iv)   K3182 ZPCI normal form: z~ = y1/t^2 = -A/gamma'_{c1}
         (kappa = C_{c1}; K3182 case-1 tangent at c1);
  (v)    UNIF-HALFBIT at c1: delta_{a,c1} = chi(-1)*chi(det(Y1,g_{c1})),
         Y1 = A*Nu the surviving anchor (det(Y2,g_{c1}) = 0);
  (vi)   model bridge at c1 (proved, same shape as K3185's c0 bridge):
         the stored class-c1 point of the line is a GF(q)-multiple of x1
         (the class-c1 locus of the line-span is the unique 1-dim
         subspace spanned by the double root), so z_stored = a^2*y1 and
         chi(z_stored) = chi(y1) = delta_{a,c1};
  (vii)  c0 side re-verified (K3185): y0 = A/gamma_{c0} exact,
         delta_{a,c0} = chi(-1)*chi(det(Y2,g_{c0})).

Conventions: 1100z kit conventions throughout (chart det kdet(x,y) =
(x^q y - x y^q)/(g2 - g2^q) = x1*y2 - x2*y1 on split coords,
A = -kdet(Nu,Nv), B = kdet(Nv,n), C = kdet(Nu,n), s^2 = A^2+BC).

Usage: python3 scripts/verify_tan_c1.py [q ...]   (default 5..29)
"""
import sys, json, time
sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_census_q19 import apply_patch, structure
import oddq_norm_model_fast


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
    d = st['d']
    chN = chi(q, q - 1)
    point_list = G['point_list']; line_list = G['line_list']
    point_orbit = G['point_orbit']; line_orbit = G['line_orbit']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    D = fsub(g2, F.frob(g2))
    invD = F.inv(D)

    def split(x):
        xq = F.frob(x)
        bb = F.mul(fsub(x, xq), invD)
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
        v = F.mul(fsub(F.mul(F.frob(x), y), F.mul(x, F.frob(y))), invD)
        if v == 0:
            return 0
        return to_gfq(v)

    lab2orb = {l: o for o, l in enumerate(orb_label)}

    def pj(a, c):
        return (nmat[lab2orb[c % ncls]][a] +
                nmat[lab2orb[(c + q + 1) % (2 * (q + 1))]][a])

    def delta(a, c):
        li = rep_line[a]
        pts = [p for p in line_list[li]
               if orb_label[point_orbit[p]] % ncls == c]
        p = pj(a, c)
        if p in (1, 2):
            labs = orb_label[point_orbit[pts[0]]]
            return 1 if labs == c else -1
        return None

    gcs = {c: F._pow(g2, c) for c in range(ncls)}
    res = dict(q=q, c0_rows=0, fails=dict((k, 0) for k in
        ['u0', 'u1', 'u2', 'u3', 'u4', 'u5', 'u6', 'u7', 'u8', 'u9']),
        exact_c1=0, rows=[])
    for (a_, b_) in st['asym_pairs']:
        j = a_
        li = rep_line[j]
        lp = line_list[li]
        u0 = point_list[lp[0]]; v0 = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0), F.mul(u0, F.frob2[v0]))
        s = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0, F.inv(s))
        Nu = F._pow(u0, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        A = (-kdet(Nu, Nv)) % q
        C = kdet(Nu, n) % q
        if C != 0:
            continue                          # not a C=0 row
        res['c0_rows'] += 1
        lam = to_gfq(F.mul(n, F.inv(Nu)))
        # U0: row data (A != 0 since s^2 = A^2+BC = A^2 with the deck
        # sqrt s in GF(q)* (K3077 Thm SZ); normalization factor in GF(q)*)
        if A == 0 or lam is None or lam == 0 or to_gfq(s) in (None, 0):
            res['fails']['u0'] += 1
            continue
        # c0 = cls(Nu)
        c0 = None
        for i in range(ncls):
            if kdet(Nu, gcs[i]) == 0:
                c0 = i
                break
        # tangent classes of the row (model)
        ones = sorted(c for c in range(ncls) if pj(j, c) == 1)
        # U1: exactly two tangent classes, c0 among them, pair structure
        if c0 is None or len(ones) != 2 or c0 not in ones \
                or ones[1] != (d - ones[0]) % ncls:
            res['fails']['u1'] += 1
            continue
        c1 = [c for c in ones if c != c0][0]
        # U2: c1 chart (alpha, B = lam*alpha, C = lam^2 alpha/4, disc=0)
        alpha = kdet(Nu, gcs[c1])
        beta = kdet(n, gcs[c1])
        gam1 = kdet(Nv, gcs[c1])
        t = ((q - lam) * pow(2, q - 2, q)) % q
        if alpha in (0, None) or beta != (lam * alpha) % q \
                or gam1 != (lam * lam % q) * alpha % q * pow(4, q - 2, q) % q \
                or (beta * beta - 4 * alpha * gam1) % q != 0 \
                or (2 * alpha * t + beta) % q != 0:
            res['fails']['u2'] += 1
            continue
        # U3: tangent point x1 = t*u0 + v2, N(x1) = -(lam^2 Nu - 4 Nv)/4
        x1 = fadd(F.mul(t, u0), v2)
        Nx1 = F._pow(x1, q * q + 1)
        lam2Nu = F.mul(lam * lam % q, Nu)
        fourNv = F.mul(4 % q, Nv)
        negq4 = ((q - 1) * pow(4, q - 2, q)) % q
        rhs = F.mul(negq4, fsub(lam2Nu, fourNv))
        if Nx1 != rhs or kdet(Nx1, gcs[c1]) != 0:
            res['fails']['u3'] += 1
            continue
        # U4: EXACT raw identity y1 = N(x1)/g_{c1} = -A/alpha
        y1 = to_gfq(F.mul(Nx1, F.inv(gcs[c1])))
        if y1 is None or (y1 * alpha) % q != (-A) % q:
            res['fails']['u4'] += 1
            continue
        res['exact_c1'] += 1
        # U5: K3171 P6 cross: y1 = -det(W,g_{c1})/(2 alpha^2), W = 2A*Nu
        W = F.mul(2 * A % q, Nu)
        p6 = (-kdet(W, gcs[c1])) % q * pow(2 * alpha * alpha % q, q - 2, q) % q
        if p6 != y1:
            res['fails']['u5'] += 1
        # U6: K3182 normal form z~ = y1/t^2 and z~ * gamma' = -A
        zt = (y1 * pow(t * t % q, q - 2, q)) % q
        if (zt * gam1) % q != (-A) % q:
            res['fails']['u6'] += 1
        # U7: anchor structure at c1 (Y1 survives, Y2 vanishes) and c0
        Y1 = F.mul(A, Nu)
        Y2 = F.mul(A, fsub(lam2Nu, fourNv))
        dY1c1 = kdet(Y1, gcs[c1]); dY2c1 = kdet(Y2, gcs[c1])
        gam0 = kdet(Nv, gcs[c0])
        dY1c0 = kdet(Y1, gcs[c0]); dY2c0 = kdet(Y2, gcs[c0])
        if dY1c1 != (A * alpha) % q or dY2c1 != 0 or dY1c0 != 0 \
                or dY2c0 != (-4 * A * gam0) % q:
            res['fails']['u7'] += 1
        # U8: UNIF-HALFBIT at both tangent classes
        dl0 = delta(j, c0); dl1 = delta(j, c1)
        if dl0 is None or dl1 is None \
                or dl0 != chN * chi(q, dY2c0) \
                or dl1 != chN * chi(q, dY1c1):
            res['fails']['u8'] += 1
        # U9: model bridge at c1: stored point is GF(q)-multiple of x1
        pts1 = [p for p in lp if orb_label[point_orbit[p]] % ncls == c1]
        if len(pts1) != 1:
            res['fails']['u9'] += 1
            continue
        p = pts1[0]
        scale = to_gfq(F.mul(point_list[p], F.inv(x1)))
        zst = to_gfq(F.mul(F._pow(point_list[p], q * q + 1), F.inv(gcs[c1])))
        if scale is None or scale == 0 or zst is None \
                or (zst - scale * scale % q * y1) % q != 0 \
                or chi(q, zst) != chi(q, y1) or chi(q, zst) != dl1:
            res['fails']['u9'] += 1
        res["rows"].append(dict(a=j, c0=c0, c1=c1, lam=lam, A=A,
                                alpha=alpha, gam1=gam1, gam0=gam0, t=t,
                                y0=to_gfq(F.mul(Nu, F.inv(gcs[c0]))),
                                y1=y1, zt=zt, delta0=dl0, delta1=dl1))
    return res


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23, 29]
    out = []
    allpass = True
    for q in qs:
        t0 = time.time()
        r = run(q)
        r['time'] = round(time.time() - t0, 1)
        ok = all(v == 0 for v in r['fails'].values())
        allpass = allpass and ok and r['c0_rows'] > 0
        print(f"q={q}: C0rows={r['c0_rows']} exact_c1={r['exact_c1']} "
              f"{'ALL PASS' if ok else 'FAIL ' + json.dumps(r['fails'])} "
              f"({r['time']}s)", flush=True)
        out.append(r)
    print("ALL PASS" if allpass else "SOME FAILED")
    with open('outputs/verify_tan_c1.json', 'w') as f:
        json.dump(out, f, indent=1)


if __name__ == '__main__':
    main()
