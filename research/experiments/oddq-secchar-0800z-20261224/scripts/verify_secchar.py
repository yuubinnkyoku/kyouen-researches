"""SEC-CHAR / TANSEC verification against the odd-q norm model (0800z fastlane).

Conventions (chart det): for x,y in K = GF(q^2) with chart coords
x = x1 + x2*g2 (split), det(x,y) = x1*y2 - x2*y1. The model-script
determinant (x*y^q - x^q*y)/(g2-g2^q) equals MINUS this; the script below
uses the chart det throughout (kdet = chart det).

Claims under test (derived in the session note; universal over GF(q), q odd;
verification is an independent cross-check, NOT part of any proof):

  (PLUECK)  A*beta_c + C*gamma_c = B*alpha_c for every class c, where
            alpha_c = det(Nu,g_c), beta_c = det(n,g_c), gamma_c = det(Nv,g_c)
            (2D alternating-form Pluecker identity; A = -det(Nu,Nv),
            B = det(Nv,n), C = det(Nu,n)).

  (TANSEC)  det(W-2s*Nu, g_c) * det(W+2s*Nu, g_c) = C^2 * Delta_c for every
            class c (C != 0 rows); Delta_c = beta_c^2 - 4*alpha_c*gamma_c,
            W = C*n + 2A*Nu, s^2 = A^2+BC in GF(q). At the degenerate class
            c0 = class(Nu) both sides equal C^2*beta_c0^2.
            C = 0 rows: (TANSEC-DEG) det(Nu,g_c)*det(lam^2*Nu-4Nv, g_c) = Delta_c.

  (VIETA)   With the s=1 parametrization x = r*u0 + v2 of the two secant
            points (r = roots of alpha_c r^2 + beta_c r + gamma_c = 0):
            y1+y2 = -(C*beta_c+2A*alpha_c)/alpha_c^2,
            y1*y2 = (A^2+BC)/alpha_c^2   (0500z S2, chart conventions).

  (SEC-CHAR) For every SECANT class c of an asym rep line:
            delta_{j,c} = chi(-1)*chi(det(W-2s*Nu, g_c))
                        = chi(-1)*chi(det(W+2s*Nu, g_c)),
            where delta is the model secant half-bit (= chi of the secant
            point norm multiplier, equal for both secant points by HB).
            Degenerate secant class c0 (alpha=0, C!=0): candidate
            delta = chi(-1)*chi(C*beta_c0).
            C = 0 rows: y1 = y2 = -A/alpha_c and delta = chi(-A/alpha_c).

  (EXTRA)   At exterior classes: chi(D1) = -chi(D2).
            At tangent classes: D1 = 0 or D2 = 0 and Delta_c = 0.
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


def sqrt_fq(q, a):
    a %= q
    if a == 0:
        return 0
    if pow(a, (q - 1) // 2, q) != 1:
        return None
    if q % 4 == 3:
        return pow(a, (q + 1) // 4, q)
    for x in range(1, q):
        if x * x % q == a:
            return x
    return None


def run(q, verbose=True):
    t0 = time.time()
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

    Dg2 = fsub(g2, F.frob(g2))
    invDg2 = F.inv(Dg2)

    def split(x):
        xq = F.frob(x)
        bb = F.mul(fsub(x, xq), invDg2)
        aa = fsub(x, F.mul(bb, g2))
        return aa % q, bb % q

    def to_gfq(x):
        if x == 0:
            return None
        a, b = split(x)
        if b != 0 or a == 0:
            return None
        return a % q

    def kdet(x, y):
        """CHART determinant det(x,y) = x1*y2 - x2*y1 (NOT the model-script
        convention; that one is minus this). Returns GF(q) int or None."""
        v = F.mul(fsub(F.mul(F.frob(x), y), F.mul(x, F.frob(y))), invDg2)
        if v == 0:
            return 0
        return to_gfq(v)

    stats = {'q': q, 'rows': 0, 'rows_C0': 0,
             'plueck': 0, 'plueck_fail': 0,
             'tansec': 0, 'tansec_fail': 0,
             'tansecdeg': 0, 'tansecdeg_fail': 0,
             'sec_char': 0, 'sec_char_fail': 0,
             'sec_char_deg': 0, 'sec_char_deg_fail': 0,
             'sec_char_C0': 0, 'sec_char_C0_fail': 0,
             'vieta': 0, 'vieta_fail': 0,
             'extra': 0, 'extra_fail': 0,
             'hb': 0, 'hb_fail': 0,
             'tang': 0, 'tang_fail': 0,
             'deckchk': 0, 'deckchk_fail': 0}
    fails = []

    for (a_, b_) in asym_pairs:
        j = a_
        li = rep_line[j]
        lp = line_list[li]
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        snorm = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(snorm))
        Nu = F._pow(u0, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        # chart-determinant deck coefficients
        A = (-kdet(Nu, Nv)) % q
        B = kdet(Nv, n)
        C = kdet(Nu, n)
        # cross-check against the split formulas of cprime_chars
        a1, a2 = split(Nu); n1, n2 = split(n); v1, v2c = split(Nv)
        A2 = (a2 * v1 - a1 * v2c) % q
        B2 = (v1 * n2 - v2c * n1) % q
        C2 = (a1 * n2 - a2 * n1) % q
        if A != A2 or B != B2 or C != C2:
            stats['deckchk_fail'] += 1
            fails.append((q, j, 'deckchk', A, A2, B, B2, C, C2))
        else:
            stats['deckchk'] += 1
        stats['rows'] += 1
        Czero = (C % q == 0)
        if Czero:
            stats['rows_C0'] += 1
        s2 = (A * A + B * C) % q
        s = sqrt_fq(q, s2)
        if s is None:
            fails.append((q, j, 'no-sqrt-asym'))
            continue
        if not Czero:
            W = fadd(F.mul(C, n), F.mul((2 * A) % q, Nu))
            Z1 = fsub(W, F.mul((2 * s) % q, Nu))
            Z2 = fadd(W, F.mul((2 * s) % q, Nu))
        else:
            if a1 % q != 0:
                lam = n1 * pow(a1, q - 2, q) % q
            else:
                lam = n2 * pow(a2, q - 2, q) % q
            if F.mul(lam, Nu) != n:
                fails.append((q, j, 'lam-mismatch'))
                continue
            Z1 = Nu
            Z2 = fsub(F.mul((lam * lam) % q, Nu), F.mul(4 % q, Nv))
        for c in range(ncls):
            gc = F._pow(g2, c)
            al = kdet(Nu, gc)
            be = kdet(n, gc)
            ga = kdet(Nv, gc)
            if al is None or be is None or ga is None:
                fails.append((q, j, c, 'det-not-gfq'))
                continue
            Delta = (be * be - 4 * al * ga) % q
            if (A * be + C * ga - B * al) % q != 0:
                stats['plueck_fail'] += 1
                fails.append((q, j, c, 'plueck'))
            else:
                stats['plueck'] += 1
            pj = nmat[lab2orb[c]][j] + nmat[lab2orb[(c + q + 1) % n_po]][j]
            D1 = kdet(Z1, gc)
            D2 = kdet(Z2, gc)
            if not Czero:
                if (D1 * D2 - (C * C % q) * Delta) % q != 0:
                    stats['tansec_fail'] += 1
                    fails.append((q, j, c, 'tansec', D1, D2, Delta))
                else:
                    stats['tansec'] += 1
            else:
                if (D1 * D2 - Delta) % q != 0:
                    stats['tansecdeg_fail'] += 1
                    fails.append((q, j, c, 'tansecdeg', D1, D2, Delta))
                else:
                    stats['tansecdeg'] += 1
            if pj == 1:
                if not Czero and (D1 != 0 and D2 != 0):
                    stats['tang_fail'] += 1
                    fails.append((q, j, c, 'tangent-nonzero', D1, D2))
                elif Delta != 0:
                    stats['tang_fail'] += 1
                    fails.append((q, j, c, 'tangent-delta', Delta))
                else:
                    stats['tang'] += 1
                continue
            pts = [p for p in lp if orb_label[point_orbit[p]] % ncls == c]
            if len(pts) != 2:
                if Delta != 0:
                    # exterior class (no roots): chi(D1) = -chi(D2)
                    # (D1*D2 = C^2*Delta resp. Delta, nonsquare => opposite)
                    if chi(q, D1) != -chi(q, D2):
                        stats['extra_fail'] += 1
                        fails.append((q, j, c, 'extra', D1, D2))
                    else:
                        stats['extra'] += 1
                continue
            # ---- secant class ----
            labs = [orb_label[point_orbit[p]] for p in pts]
            dl_model = 1 if labs[0] == c else -1
            ymod = []
            for p in pts:
                Np = F._pow(point_list[p], q * q + 1)
                yv = to_gfq(F.mul(Np, F.inv(gc)))
                if yv is None:
                    fails.append((q, j, c, 'ymod-not-gfq'))
                    ymod = None
                    break
                ymod.append(yv)
            if ymod is None:
                continue
            if chi(q, ymod[0]) != chi(q, ymod[1]) or chi(q, ymod[0]) != dl_model:
                stats['hb_fail'] += 1
                fails.append((q, j, c, 'hb', ymod, dl_model))
            else:
                stats['hb'] += 1
            delta = dl_model
            chN = chi(q, q - 1)
            if al % q != 0 and not Czero:
                # s=1 parametrization y-values
                e = sqrt_fq(q, Delta)
                if e is None:
                    fails.append((q, j, c, 'secant-no-sqrt-delta'))
                    continue
                inv2a = pow((2 * al) % q, q - 2, q)
                rP = ((-be + e) * inv2a) % q
                rM = ((-be - e) * inv2a) % q
                yalg = []
                ok_alg = True
                for r in (rP, rM):
                    xalg = fadd(F.mul(r, u0), v2)
                    ya = to_gfq(F.mul(F._pow(xalg, q * q + 1), F.inv(gc)))
                    if ya is None:
                        fails.append((q, j, c, 'yalg-not-gfq'))
                        ok_alg = False
                        break
                    yalg.append(ya)
                if not ok_alg:
                    continue
                inva2 = pow(al * al % q, q - 2, q)
                ssum = (-(C * be + 2 * A * al) % q) * inva2 % q
                sprod = s2 * inva2 % q
                if (yalg[0] + yalg[1]) % q != ssum or yalg[0] * yalg[1] % q != sprod:
                    stats['vieta_fail'] += 1
                    fails.append((q, j, c, 'vieta', yalg, ssum, sprod))
                else:
                    stats['vieta'] += 1
                # SEC-CHAR
                p1 = chN * chi(q, D1)
                p2 = chN * chi(q, D2)
                if delta != p1 or delta != p2 or chi(q, D1) != chi(q, D2):
                    stats['sec_char_fail'] += 1
                    fails.append((q, j, c, 'sec-char', delta, p1, p2, D1, D2))
                else:
                    stats['sec_char'] += 1
            elif Czero and al % q != 0:
                # C = 0 row, non-degenerate secant class
                e = sqrt_fq(q, Delta)
                if e is None:
                    fails.append((q, j, c, 'secant-no-sqrt-delta-C0'))
                    continue
                inv2a = pow((2 * al) % q, q - 2, q)
                rP = ((-be + e) * inv2a) % q
                rM = ((-be - e) * inv2a) % q
                yalg = []
                ok_alg = True
                for r in (rP, rM):
                    xalg = fadd(F.mul(r, u0), v2)
                    ya = to_gfq(F.mul(F._pow(xalg, q * q + 1), F.inv(gc)))
                    if ya is None:
                        fails.append((q, j, c, 'yalg-not-gfq-C0'))
                        ok_alg = False
                        break
                    yalg.append(ya)
                if not ok_alg:
                    continue
                ypred = ((-A) % q) * pow(al, q - 2, q) % q
                if yalg[0] != ypred or yalg[1] != ypred:
                    stats['sec_char_C0_fail'] += 1
                    fails.append((q, j, c, 'sec-char-C0-y', yalg, ypred))
                elif delta != chi(q, ypred):
                    stats['sec_char_C0_fail'] += 1
                    fails.append((q, j, c, 'sec-char-C0-delta', delta, chi(q, ypred)))
                else:
                    stats['sec_char_C0'] += 1
            elif al % q == 0 and not Czero:
                # degenerate secant class c0 = class(Nu); roots are
                # s=0 (point u0) and r = -gamma/beta.
                y1p = to_gfq(F.mul(Nu, F.inv(gc)))
                x2 = fadd(fadd(F.mul(Nu, ga * ga % q),
                               F.mul(n, ((-ga) % q * be) % q)),
                          F.mul(Nv, be * be % q))
                y2p = to_gfq(F.mul(x2, F.inv(F.mul(be * be % q, gc))))
                if y1p is None or y2p is None:
                    fails.append((q, j, c, 'deg-y-not-gfq'))
                    continue
                # chi-level: algebraic y-chars must equal the model delta
                # (model points are mu^2-rescaled canon reps of the same
                # projective points, so only chi is invariant).
                if chi(q, y1p) != delta or chi(q, y2p) != delta:
                    stats['sec_char_deg_fail'] += 1
                    fails.append((q, j, c, 'sec-char-deg-yset',
                                  ymod, y1p, y2p, delta))
                elif delta != chN * chi(q, C * be % q):
                    stats['sec_char_deg_fail'] += 1
                    fails.append((q, j, c, 'sec-char-deg-delta',
                                  delta, chN * chi(q, C * be % q), C, be))
                else:
                    stats['sec_char_deg'] += 1
            else:
                fails.append((q, j, c, 'unhandled-case', 'C0-and-deg'))
    stats['fails_detail'] = fails[:40]
    stats['n_fails'] = len(fails)
    stats['time'] = round(time.time() - t0, 1)
    if verbose:
        print(f"q={q}: rows={stats['rows']} (C0={stats['rows_C0']}) "
              f"deckchk={stats['deckchk']}/{stats['deckchk_fail']} "
              f"plueck={stats['plueck']}/{stats['plueck_fail']} "
              f"tansec={stats['tansec']}/{stats['tansec_fail']} "
              f"tansecdeg={stats['tansecdeg']}/{stats['tansecdeg_fail']} "
              f"secchar={stats['sec_char']}/{stats['sec_char_fail']} "
              f"secchar_deg={stats['sec_char_deg']}/{stats['sec_char_deg_fail']} "
              f"secchar_C0={stats['sec_char_C0']}/{stats['sec_char_C0_fail']} "
              f"vieta={stats['vieta']}/{stats['vieta_fail']} "
              f"extra={stats['extra']}/{stats['extra_fail']} "
              f"hb={stats['hb']}/{stats['hb_fail']} "
              f"tang={stats['tang']}/{stats['tang_fail']} "
              f"({stats['time']}s)", flush=True)
    return stats


def main():
    args = sys.argv[1:]
    outp = 'outputs/secchar.json'
    if args and args[0].endswith('.json'):
        outp = args[0]
        args = args[1:]
    qs = [int(x) for x in args] or [5, 7, 11, 13]
    res = []
    for q in qs:
        res.append(run(q))
        with open(outp, 'w') as f:
            json.dump(res, f, indent=1)
    ok = all(r['n_fails'] == 0 for r in res)
    print("ALL PASS" if ok else "FAILS PRESENT", flush=True)


if __name__ == '__main__':
    main()
