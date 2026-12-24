"""Tangent C=0 half-bit promotion verifier (1330z fastlane).

Closes 1100z notes §8 task 3: the algebraic proof of the tangent C=0
half-bit formula

    delta_{a,c0} = chi(y0) = chi(-1)*chi(det(Y2, g_{c0})),
    Y2 = A*(lambda^2*Nu - 4*Nv),  c0 = cls(Nu),  y0 = Nu/g_{c0},

via the EXACT identity (1100z conventions A = -det(Nu,Nv)):

    y0 = A / gamma_{c0},   gamma_{c0} = det(Nv, g_{c0}) != 0.

Proof (one line): Nu = nu*g_{c0} (nu in GF(q)*), so
A = -det(Nu,Nv) = -nu*det(g_{c0},Nv) = nu*gamma_{c0}, i.e. y0 = nu = A/gamma_{c0};
then chi(-1)*chi(det(Y2,g_{c0})) = chi(-1)*chi(-4*A*gamma_{c0})
= chi(A*gamma_{c0}) = chi(A/gamma_{c0}) = chi(y0)   (chi(gamma^2)=1).

This verifier checks, per q, on EVERY C=0 asym rep row:
  T0  C=0 row detection: C11 = det(Nu,n) == 0, A11 = -det(Nu,Nv) != 0,
      n = lambda*Nu with lambda in GF(q)* (class(n) = class(Nu) = c0)
  T1  c0 = cls(Nu) is the unique class with det(Nu, g_{c0}) == 0, and the
      line meets class c0 in exactly ONE point (tangent), whose model
      label class is c0
  T2  EXACT: y0_alg = Nu/g_{c0} in GF(q)* and y0_alg == A11/gamma_{c0}
      (the new proved identity, value level)
  T3  UNIF: chi(y0_alg) == chi(-1)*chi(det(Y2, g_{c0}))   (proved consequence)
  T4  anchor structure: det(Y1,g_{c0}) == 0 (vanishing anchor is Y1 = A*Nu),
      det(Y2,g_{c0}) != 0
  T5  model bridge: chi(y0_model) == chi(y0_alg) for the tangent point
      (mu^2 invariance; here provable: p = a*u0, z_stored = a^2*y0)
  T6  K3182 cross-check: y0_alg^2 * gamma_{c0}^2 == A11^2 (deck C=0 =>
      A^2+BC = A^2; kappa = C_{c0} = gamma_{c0})

Usage: python3 scripts/verify_tan_c0.py [q ...]   (default 5..29)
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

    res = dict(q=q, c0_rows=0, t0_fail=0, t1_fail=0, t2_fail=0, t3_fail=0,
               t4_fail=0, t5_fail=0, t6_fail=0, exact_hits=0, model_squares=0)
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
        # 1100z conventions
        A11 = (-det2(Nu, Nv)) % q
        C11 = det2(Nu, n)
        if C11 != 0:
            continue                      # not a C=0 row
        res['c0_rows'] += 1
        lam = to_gfq(F.mul(n, F.inv(Nu)))
        if A11 == 0 or lam is None or lam == 0:
            res['t0_fail'] += 1
            continue
        # c0 = cls(Nu): unique class with det(Nu, g_c) == 0
        c0 = None
        for i in range(ncls):
            if det2(Nu, F._pow(g2, i)) == 0:
                c0 = i
                break
        gc0 = F._pow(g2, c0)
        gam = det2(Nv, gc0)
        if c0 is None or gam == 0:
            res['t1_fail'] += 1
            continue
        pts = [p for p in lp if orb_label[point_orbit[p]] % ncls == c0]
        if len(pts) != 1:
            res['t1_fail'] += 1
            continue
        # T2: exact identity y0 = A11/gamma_{c0}
        y0 = to_gfq(F.mul(Nu, F.inv(gc0)))
        if y0 is None or (y0 - A11 * pow(gam, q - 2, q)) % q != 0:
            res['t2_fail'] += 1
            continue
        res['exact_hits'] += 1
        # T3: UNIF anchor formula (non-vanishing anchor Y2)
        lam2 = (lam * lam) % q
        Y2 = F.mul(A11 % q, fsub(F.mul(lam2, Nu), F.mul(4 % q, Nv)))
        dY2 = det2(Y2, gc0)
        if chi(q, y0) != chi(q, (-1) % q) * chi(q, dY2):
            res['t3_fail'] += 1
        # T4: anchor structure
        Y1 = F.mul(A11 % q, Nu)
        if det2(Y1, gc0) != 0 or dY2 == 0:
            res['t4_fail'] += 1
        # T5: model bridge (tangent point label)
        p = pts[0]
        y0m = to_gfq(F.mul(F._pow(point_list[p], q * q + 1), F.inv(gc0)))
        if y0m is None or chi(q, y0m) != chi(q, y0):
            res['t5_fail'] += 1
        else:
            # record whether model point is a square rescale of u0
            r = F.mul(point_list[p], F.inv(u0))
            rr = to_gfq(F.mul(r, r))
            if rr is not None:
                res['model_squares'] += 1
        # T6: K3182 cross-check y0^2 * gamma^2 == A11^2
        if (y0 * y0 % q) * (gam * gam % q) % q != (A11 * A11) % q:
            res['t6_fail'] += 1
    return res


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23, 29]
    out = []
    allpass = True
    for q in qs:
        t0 = time.time()
        r = run(q)
        r['time'] = round(time.time() - t0, 1)
        ok = all(r[k] == 0 for k in ('t0_fail', 't1_fail', 't2_fail',
                                    't3_fail', 't4_fail', 't5_fail', 't6_fail'))
        allpass = allpass and ok and r['c0_rows'] > 0
        print(f"q={q}: C0rows={r['c0_rows']} exact={r['exact_hits']} "
              f"{'ALL PASS' if ok else 'FAIL ' + json.dumps(r)} ({r['time']}s)",
              flush=True)
        out.append(r)
    print("ALL PASS" if allpass else "SOME FAILED")
    with open('outputs/verify_tan_c0.json', 'w') as f:
        json.dump(out, f, indent=1)


if __name__ == '__main__':
    main()
