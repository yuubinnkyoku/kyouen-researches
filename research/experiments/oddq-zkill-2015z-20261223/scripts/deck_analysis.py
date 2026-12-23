"""
Deck involution (iota) analysis for the odd-q norm model.

For each non-spread M-pair rep line L with normalized basis (u,v):
  N(r) = Nu r^2 + n r + Nv   (K-valued norm form, disc = m^2)
Class map phi(r) = [N'(r) : N''(r)] (GF(q)-components of N(r) in basis {1,g2}),
degree-2 map PG1(q) -> PG1(q); deck involution
  iota(r) = (A r + B) / (A - C r),
  A = a2 v1 - a1 v2,  B = n2 v1 - n2' ... (see below), all in GF(q).
Fibers of phi = iota-orbits = the classes; the two tangent classes are
the images of the two fixed points of iota.

g(r) := N(r)/N(iota(r)) in GF(q)* (same class); split of the class of r
is chi_q(g(r)).  Factored:
  g = kappa * (r-rho1)(r-rho2) / ((r-iota rho1)(r-iota rho2)),
  kappa = Nu / Lambda, Lambda = Nu A^2 - n AC + Nv C^2.

This script classifies each line into:
  SWAP   : iota(rho1) = rho2  (then g = kappa const, forced = 1)
  CONJ+  : rho2 = rho1^q and iota rho = rho^q (g const = 1)
  CONJ-  : rho2 = rho1^q, sigma := iota rho != rho^q (g non-constant)
and checks:
  T1  g(r) in GF(q)* for all r in PG1(q)
  T2  psi(r) = chi_q(g(r)) is +1 exactly at the 2 fixed points of iota,
      constant (sigma_L) on all other r  [S3 + sigma dichotomy]
  T3  fixed points of iota are in PG1(q) (hyperbolic) and their classes
      are the two tangent classes of L
  T4  sigma_L = +1 for asym lines, -1 for twins
"""
import sys
sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def run(q):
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
    ncls = q + 1
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']

    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    # components in K-basis {1, g2}
    g2q = F.frob(g2)
    dg = fsub(g2, g2q)          # g2 - g2^q != 0
    dg_inv = F.inv(dg)

    def comp(x):
        # x = a + b*g2 with a,b in GF(q); return (a,b) as ints mod q
        xm = fsub(x, F.frob(x))   # x - x^q = b(g2-g2^q)
        b = F.mul(xm, dg_inv)
        # b in GF(q): single digit
        assert b < q, (hex(x), hex(b))
        a = fsub(x, F.mul(b, g2))
        assert a < q
        return a, b

    def mob(A, B, C, r):
        # iota(r) = (A r + B)/(A - C r); r = None means infinity
        if r is None:
            if C == 0:
                return None
            return (F.mul(A, F.inv(C))) * 0 + (0)  # placeholder, fix below
        num = fadd(F.mul(A, r), B)
        den = fsub(F.mul(C, r), A)
        if den == 0:
            return None
        return F.mul(num, F.inv(den))

    def mob_proj(A, B, C, r):
        # projective iota on PG1: r in GF(q) or None(infty); returns same
        if r is None:
            # iota(infty) = A / (-C)
            if C == 0:
                return None
            return (A * pow(C, -1, q)) % q
        num = (A * r + B) % q
        den = (C * r - A) % q
        if den == 0:
            return None
        return (num * pow(den, -1, q)) % q

    results = {'asym': Counter(), 'twin': Counter()}
    fails = []
    detail = []
    mpairs = st['twin_pairs'] + st['asym_pairs']
    asym_set = set(a for a, b in st['asym_pairs'])
    for (a, b) in mpairs:
        j = a
        li = rep_line[j]
        lp = line_list[li]
        u = point_list[lp[0]]; v = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        a1, a2 = comp(Nu)
        n1, n2 = comp(n)
        v1, v2c = comp(Nv)
        A = (a2 * v1 - a1 * v2c) % q
        B = (n2 * v1 - n1 * v2c) % q
        C = (n2 * a1 - n1 * a2) % q
        det = (-A * A - B * C) % q
        if det == 0:
            fails.append((j, 'degenerate iota'))
            continue
        # roots of N
        mm = fsub(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))  # = tau*tau_K
        twoNu = F.mul(2 % q, Nu)
        r1 = F.mul(fsub(mm, n), F.inv(twoNu))
        r2 = F.mul(fsub(fsub(0, n), mm), F.inv(twoNu))
        # iota on K-roots (field-level)
        def iotak(x):
            num = fadd(F.mul(A, x), B)
            den = fsub(F.mul(C, x), A)
            return F.mul(num, F.inv(den))
        ir1 = iotak(r1); ir2 = iotak(r2)
        swap = (ir1 == r2 and ir2 == r1)
        conj = (F.frob(r2) == r1) or (F.frob(r1) == r2)
        aligned = (ir1 == F.frob(r1)) and (ir2 == F.frob(r2))
        cross = (ir1 == F.frob(r2)) and (ir2 == F.frob(r1))
        fix1 = (ir1 == r1) or (ir2 == r2)
        if swap:
            case = 'SWAP'
        elif conj:
            case = 'CONJ'
        elif aligned:
            case = 'ALIGNED'
        elif cross:
            case = 'CROSS'
        elif fix1:
            case = 'FIX'
        else:
            case = 'OTHER'
        kind = 'asym' if j in asym_set else 'twin'
        results[kind][case] += 1
        # D1: swap identity B*Nu - A*n - C*Nv == 0 (formal, checked in field)
        d1 = fsub(fsub(F.mul(B, Nu), F.mul(A, n)), F.mul(C, Nv))
        # D2: kappa' == (A^2+BC)^{-1} as elements of GF(q)
        Lam = fadd(fadd(F.mul(Nu, F.mul(A, A)), F.mul(n, F.mul(A, C))),
                   F.mul(Nv, F.mul(C, C)))
        kap = F.mul(Nu, F.inv(Lam))
        kap2 = pow((A * A + B * C) % q, -1, q)
        okD1 = (d1 == 0)
        okD2 = (kap < q and kap == kap2)
        if not (okD1 and okD2):
            fails.append((j, kind, 'D1' if not okD1 else '', 'D2' if not okD2 else '',
                         'kap', kap, 'kap2', kap2))
        # g(r), psi(r) over PG1
        def Nf(r):
            return fadd(fadd(F.mul(Nu, F.mul(r, r)), F.mul(n, r)), Nv)
        def Gf(r):
            X = fadd(F.mul(A, r), B)
            Y = fsub(F.mul(C, r), A)
            return fadd(fadd(F.mul(Nu, F.mul(X, X)),
                             F.mul(n, F.mul(X, Y))),
                        F.mul(Nv, F.mul(Y, Y)))
        rs = list(range(q)) + [None]
        psi = {}
        okT1 = True
        for r in rs:
            if r is None:
                # g(infty) = Nu / G(infty); G(infty): X=A r+B ~ A, Y ~ -C at infty
                # projective: g = N(s:t)/G(s:t) at (1:0): N= Nu, G = Nu A^2 + n A C + Nv C^2
                Lam = fadd(fadd(F.mul(Nu, F.mul(A, A)), F.mul(n, F.mul(A, C))),
                           F.mul(Nv, F.mul(C, C)))
                gr = F.mul(Nu, F.inv(Lam))
            else:
                gr = F.mul(Nf(r), F.inv(Gf(r)))
            if not (gr < q):
                okT1 = False
            psi[r] = chi(q, gr) if 0 < gr < q else 0
        # fixed points of iota (projective, GF(q))
        fixed = []
        for r in rs:
            if mob_proj(A, B, C, r) == r:
                fixed.append(r)
        # classes of points
        def cls(r):
            if r is None:
                return Klog[Nu] % ncls
            return Klog[Nf(r)] % ncls
        # tangent classes of the line from nmat: classes with profile 1
        lab2orb = {l: o for o, l in enumerate(orb_label)}
        tang = sorted(i for i in range(ncls)
                      if nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % (2 * (q + 1))]][j] == 1)
        # checks
        if kind == 'asym':
            okT3 = (len(fixed) == 2 and sorted(cls(f) for f in fixed) == tang)
        else:
            okT3 = (len(fixed) == 0 and len(tang) == 0)
        vals = [psi[r] for r in rs if r not in fixed]
        okT2 = (len(set(vals)) == 1 and all(p in (1, -1) for p in vals)
                and all(psi[f] == 1 for f in fixed))
        sig = vals[0] if vals else None
        okT4 = (sig == (1 if kind == 'asym' else -1))
        if not (okT1 and okT2 and okT3 and okT4):
            fails.append((j, kind, case, 'T1' if not okT1 else '',
                          'T2' if not okT2 else '', 'T3' if not okT3 else '',
                          'T4' if not okT4 else '', 'fixed', fixed, 'tang', tang))
        detail.append((j, kind, case, A, B, C, sig))
    stat = {'q': q, 'cases_asym': dict(results['asym']),
            'cases_twin': dict(results['twin']), 'n_mpairs': len(mpairs),
            'all_pass': not fails}
    print(f"q={q}: cases asym={dict(results['asym'])} twin={dict(results['twin'])}")
    if fails:
        print("FAILS:", fails[:8])
    else:
        print("  D1,D2,T1-T4 ALL PASS for all", len(mpairs), "M-pair reps")
    return stat, detail


from collections import Counter
import json
if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [7, 11, 13]
    allstats = []
    for q in qs:
        stat, _ = run(q)
        allstats.append(stat)
    with open('outputs/deck.json', 'w') as f:
        json.dump(allstats, f, indent=1)
    print("saved outputs/deck.json")
