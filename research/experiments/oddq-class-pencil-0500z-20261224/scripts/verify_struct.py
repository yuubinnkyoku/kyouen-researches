"""Verify the structural theorem of the class pencil (this session).

Per odd prime q, per asymmetric line j = <u0,v2> (m = tau*tau_K model):
 S0: T_pair = { t in GF(q) : chi(t^2 - c) = -1 }, c = N(m2)   [universal proof exists]
 S1: class-c points of line j are the GF(q)-roots of
     det(Nu,g) r^2 + det(n,g) r + det(Nv,g) = 0,  g = g2^c
 S2: y1*y2 = (A^2+BC)/alpha^2 ; y1+y2 = -(2A alpha + C beta)/alpha^2  (alpha != 0)
 S3: {y1,y2} = { [C e - (C beta + 2A alpha)]/(2 alpha^2), [-C e - ...]/(2 alpha^2) }
 S4: Delta_c = kappa_j * det(g_i1, g_c) * det(g_i2, g_c)  for ALL classes c
 S5: C != 0:  {class(W - 2s Nu), class(W + 2s Nu)} = {i1, i2}
     C == 0:  class(Nu) in {i1, i2} and class(l^2 Nu - 4 Nv) = the other one
     (W = C*n + 2A*Nu in K, s = sqrt(A^2+BC) in GF(q), n = l*Nu)
 S6: tangent halfbits: chi(y(i)) = Delta_a/b with y(i) = -(C beta_i + 2A alpha_i)/(2 alpha_i^2)
 S7: u_P = chi(y(i1)*y(i2)) for the tangent row
"""
import sys, json
sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure
from itertools import combinations

def chi(q, x):
    x %= q
    if x == 0: return 0
    return 1 if pow(x, (q-1)//2, q) == 1 else -1

def sqrtq(q, x):
    x %= q
    if x == 0: return 0
    if pow(x, (q-1)//2, q) != 1: return None
    if q % 4 == 3: return pow(x, (q+1)//4, q)
    for v in range(1, q):
        if v*v % q == x: return v
    return None

def coords(x, q): return [(x // q**i) % q for i in range(4)]

def analyze(q):
    F0 = GF4(q); apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    g2 = M['g2']; tau = M['tau']
    fadd, fsub = M['fadd'], M['fsub']
    tau_K = F._pow(g2, (q+1)//2)
    beta_t = F.mul(tau, tau)
    m2 = F.mul(beta_t, F.mul(tau_K, tau_K))
    ncls = q+1; n_po = 2*(q+1); h = ncls//2; d = st['d']
    inv2 = (q+1)//2
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']; point_orbit = G['point_orbit']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line: rep_line[j] = li
    asym_pairs = st['asym_pairs']
    pair_of = {i: min(i, (d-i) % ncls) for i in range(ncls)}
    pair_reps = sorted(set(pair_of.values()))

    def split(x):
        xq = F.frob1[x]
        den = fsub(g2, F.frob1[g2])
        bb = F.mul(fsub(x, xq), F.inv(den))
        aa = fsub(x, F.mul(bb, g2))
        return aa % q, bb % q
    def det2(x, y):
        ax, bx = split(x); ay, by = split(y)
        return (ax*by - bx*ay) % q
    def solve_ab(xp, u0, v2):
        U = coords(u0, q); V = coords(v2, q); X = coords(xp, q)
        rows = [[U[i], V[i]] for i in range(4)]
        for (r1, r2) in combinations(range(4), 2):
            a11, a12 = rows[r1]; a21, a22 = rows[r2]
            detm = (a11*a22 - a12*a21) % q
            if detm == 0: continue
            b1, b2 = X[r1], X[r2]
            al = (b1*a22 - a12*b2) * pow(detm, q-2, q) % q
            be = (a11*b2 - b1*a21) * pow(detm, q-2, q) % q
            if all((al*rows[i][0] + be*rows[i][1] - X[i]) % q == 0 for i in range(4)):
                return al, be
        return None
    def class_of(x):
        if x == 0: return None
        L = F.log[x]
        assert L % (q*q+1) == 0, (x, L)
        return (L // (q*q+1)) % ncls

    # S0
    c_const = F.mul(m2, F.frob1[m2]) % q
    Tdef = set(t for t in range(q) if chi(q, (t*t - c_const) % q) == -1)
    t_pair = {}
    for P in pair_reps:
        uc = (P+h) % ncls
        cc = F._pow(g2, uc)
        sP = F._pow(cc, q-1)
        a_ = F.mul(m2, sP); b_ = F.mul(F.frob1[m2], F.inv(sP))
        sm = fadd(a_, b_)
        t_pair[P] = ((q - sm) % q * inv2) % q
    S0 = (set(t_pair.values()) == Tdef)

    R = {'S0': S0, 'S1': True, 'S2': True, 'S3': True, 'S4': True, 'S5': True, 'S6': True, 'S7': True}
    ndeg = 0; nsec = 0; nlin = 0
    fails = []
    for (a_, b_) in asym_pairs:
        j = a_
        li = rep_line[j]; lp = line_list[li]
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        s_ = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(s_))
        Nu = F._pow(u0, q*q+1); Nv = F._pow(v2, q*q+1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        a1, a2 = split(Nu); n1, n2 = split(n); v1, v2c = split(Nv)
        A = (a2*v1 - a1*v2c) % q
        B = (n2*v1 - n1*v2c) % q
        C = (n2*a1 - n1*a2) % q
        s2 = (A*A + B*C) % q
        if chi(q, s2) != 1:
            R['S5'] = False; fails.append(('S5-chi', q, j, s2)); continue
        eS = sqrtq(q, s2)
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][j] + nmat[lab2orb[(i+q+1) % n_po]][j] == 1]
        i1, i2 = ones
        # S5
        if C != 0:
            W = fadd(F.mul(C, n), F.mul((2*A) % q, Nu))
            Xm = fsub(W, F.mul((2*eS) % q, Nu))
            Xp = fadd(W, F.mul((2*eS) % q, Nu))
            cls = {class_of(Xm), class_of(Xp)}
            if cls != {i1, i2}:
                R['S5'] = False; fails.append(('S5', q, j, sorted(cls, key=str), sorted([i1, i2])))
        else:
            # n = l*Nu, l in GF(q)*
            l = (n1 * pow(a1, q-2, q)) % q if a1 != 0 else (n2 * pow(a2, q-2, q)) % q
            Xo = fsub(F.mul((l*l) % q, Nu), F.mul(4 % q, Nv))
            cls = {class_of(Nu), class_of(Xo)}
            if cls != {i1, i2}:
                R['S5'] = False; fails.append(('S5deg', q, j, sorted(cls, key=str), sorted([i1, i2])))
        gcache = {}
        def al_be_ga(c):
            if c not in gcache:
                g = F._pow(g2, c)
                gcache[c] = (det2(Nu, g), det2(n, g), det2(Nv, g), g)
            return gcache[c]
        # S4
        kappa = None
        for c in range(ncls):
            if c in (i1, i2): continue
            al, be, ga, g = al_be_ga(c)
            Dl = (be*be - 4*al*ga) % q
            rhs_base = (det2(F._pow(g2, i1), g) * det2(F._pow(g2, i2), g)) % q
            k_c = Dl * pow(rhs_base, q-2, q) % q
            if kappa is None: kappa = k_c
            elif k_c != kappa:
                R['S4'] = False; fails.append(('S4', q, j, c, k_c, kappa))
        # secant classes
        sec_pts = {}
        for c in range(ncls):
            pts = [p for p in lp if orb_label[point_orbit[p]] % ncls == c]
            if len(pts) == 2: sec_pts[c] = pts
        for c, pts in sec_pts.items():
            nsec += 1
            al, be, ga, g = al_be_ga(c)
            ys = []
            for p in pts:
                ab = solve_ab(point_list[p], u0, v2)
                aa, bb = ab
                r = (aa * pow(bb, q-2, q)) % q if bb != 0 else None
                Qr = Nu if r is None else fadd(fadd(F.mul(Nu, r*r % q), F.mul(n, r)), Nv)
                ys.append(F.mul(Qr, F.inv(g)) % q)
            # S1 direct: finite points' r are roots of the class equation
            for p in pts:
                ab = solve_ab(point_list[p], u0, v2)
                aa, bb = ab
                if bb != 0:
                    rr = (aa * pow(bb, q-2, q)) % q
                    if (al*rr*rr + be*rr + ga) % q != 0:
                        R['S1'] = False; fails.append(('S1root', q, j, c, rr))
            if al == 0:
                ndeg += 1
                # degenerate: linear quad beta r + gamma = 0, one finite root + inf point
                r0 = (-ga * pow(be, q-2, q)) % q
                Qr = fadd(fadd(F.mul(Nu, r0*r0 % q), F.mul(n, r0)), Nv)
                yfin = F.mul(Qr, F.inv(g)) % q
                yinf = F.mul(Nu, F.inv(g)) % q
                if not ({yfin, yinf} <= set(ys)):
                    R['S1'] = False; fails.append(('S1deg', q, j, c, (yfin, yinf), ys))
                continue
            Dl = (be*be - 4*al*ga) % q
            y1, y2 = ys
            prod_pred = s2 * pow(al, 2*(q-2), q) % q
            sum_pred = (-(2*A*al + C*be) % q) * pow(al, 2*(q-2), q) % q
            if prod_pred != y1*y2 % q:
                R['S2'] = False; fails.append(('S2p', q, j, c, prod_pred, y1*y2 % q))
            if sum_pred != (y1+y2) % q:
                R['S2'] = False; fails.append(('S2s', q, j, c, sum_pred, (y1+y2) % q))
            e = sqrtq(q, Dl)
            if e is not None:
                y1p = ((C*e - (C*be + 2*A*al)) % q) * pow((2*al*al) % q, q-2, q) % q
                y2p = ((-C*e - (C*be + 2*A*al)) % q) * pow((2*al*al) % q, q-2, q) % q
                if {y1p, y2p} != {y1 % q, y2 % q}:
                    R['S3'] = False; fails.append(('S3', q, j, c, (y1p, y2p), (y1, y2)))
            else:
                R['S1'] = False; fails.append(('S1-disc', q, j, c, Dl))
        # S6/S7
        tang_D = {}
        for i in (i1, i2):
            tang_D[i] = nmat[lab2orb[i]][j] - nmat[lab2orb[(i+q+1) % n_po]][j]
        yts = {}
        for i in (i1, i2):
            al, be, ga, g = al_be_ga(i)
            # S1 direct: tangent point's r is the double root
            tpts = [p for p in lp if orb_label[point_orbit[p]] % ncls == i]
            if len(tpts) != 1:
                R['S1'] = False; fails.append(('S1-tancount', q, j, i, len(tpts)))
            else:
                ab = solve_ab(point_list[tpts[0]], u0, v2)
                aa, bb = ab
                if bb != 0:
                    rr = (aa * pow(bb, q-2, q)) % q
                    if (al*rr*rr + be*rr + ga) % q != 0:
                        R['S1'] = False; fails.append(('S1tanroot', q, j, i, rr))
                elif al != 0:
                    R['S1'] = False; fails.append(('S1taninf', q, j, i))
            if al == 0:
                ndeg += 1; continue
            if Dl == 0 and (be*be - 4*al*ga) % q != 0:
                pass
            y_t = (-(C*be + 2*A*al) % q) * pow((2*al*al) % q, q-2, q) % q
            yts[i] = y_t
            if (be*be - 4*al*ga) % q != 0:
                R['S4'] = False; fails.append(('S4-tan', q, j, i))
            if chi(q, y_t) != tang_D[i]:
                R['S6'] = False; fails.append(('S6', q, j, i, chi(q, y_t), tang_D[i]))
        if len(yts) == 2:
            u_model = tang_D[i1]*tang_D[i2]
            u_pred = chi(q, yts[i1]*yts[i2] % q)
            if u_pred != u_model:
                R['S7'] = False; fails.append(('S7', q, j, u_pred, u_model))
    return dict(q=q, nsec=nsec, ndeg=ndeg, R=R, fails=fails[:10])

if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [5, 7]
    out = []
    for q in qs:
        r = analyze(q)
        print(json.dumps(r))
        out.append(r)
    with open('outputs/verify_struct.json', 'w') as f:
        json.dump(out, f, indent=1)
