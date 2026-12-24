"""Verify the pencil-trace bridge (this session).

New statements under test (universal claims, numerically cross-checked here):

 LIN  (linear functional identity, all a in K, all classes c, h=(q+1)/2):
      det(g_{c+h}, g_c) * Tr(a / g_{c+h}) = 2 * det(a, g_c)
      (both sides GF(q)-linear in a; kernels both = GF(q)*g_c)

 LAM  (proportionality constant): Tr(a/g_{c+h}) = lam_c * det(a, g_c)
      with lam_c = 2 / det(g_{c+h}, g_c)   (class-only)

 BRIDGE (exact GF(q) identity, per asym rep line j, per class c):
      2 * N(g_{c+h}) * Delta_c = (t_j - t_P(c)) * det(g_{c+h}, g_c)^2
      where Delta_c = det(n,g_c)^2 - 4 det(Nu,g_c) det(Nv,g_c)  (K3171 pencil disc),
      t_j = Tr_K(n n^q - 4 Nu Nv^q)/2  (deck t-value),
      t_P(c) = Tr(m^2 zeta^c)/2  (pair t-value, pair-constant).

 Derived from LIN + K3109's disc identity disc(T_{c+h}) N(g_{c+h}) = 2(t_j - t_P(c));
 both re-verified here independently:
 DISC  disc(T_{c+h}) * N(g_{c+h}) == 2*(t_j - t_P(c))   (K3109 re-check)
 XLAM  disc(T_{c+h}) * det(g_{c+h},g_c)^2 == 4 * Delta_c

 CHI   chi-level: chi(Delta_c) == chi(2) chi(N(g_{c+h})) chi(t_j - t_P(c))

 TAN   K3109 re-checks: tangent classes {i1,i2} (nmat sum 1) satisfy
       t_P(i) == t_j and Delta_i == 0.

 KAPPA closed form for the K3171 (P4) constant: for non-tangent classes
       kappa_j = Delta_c / (det(g_{i1},g_c) det(g_{i2},g_c))  (c-independent,
       re-checked), and at the degenerate class c0 (when c0 not tangent):
       kappa_j == det(n,g_{c0})^2 / (det(g_{i1},g_{c0}) det(g_{i2},g_{c0})).
       (Derived: P4 at c0 + BRIDGE at c0 with Delta_{c0} = beta^2.)

 DEG   degenerate class c0 = class(Nu): alpha_{c0} == 0, Delta_{c0} = beta^2.
      Two cases, both forced by BRIDGE:
      (a) beta_{c0} != 0 (generic): c0 is NOT tangent, and
          chi(t_j - t_P(c0)) == chi(2) chi(N(g_{c0+h}))  (class-only);
          the map c0 -> that chi value is a function (same value for all
          lines sharing c0).
      (b) beta_{c0} == 0 (degenerate-tangent): t_j == t_P(c0), c0 is one of
          the tangent classes (tangent at the inf point <u0>), and
          chi(t_j - t_P(c0)) == 0. Counted in ndegtan.

 TWIN  (twin rep lines, same m = tau*tau_K normalization): BRIDGE/DISC/XLAM/CHI
       hold verbatim; no class has t_P(c) == t_j (twin t-values are the
       complement of {t_P}, K3109 (iv)); Delta_c != 0 for all c (no tangent
       class); chi(t_j^2 - N(m^2)) == +1 (K3111 dichotomy; asym lines: -1);
       degenerate class c0: beta_{c0} != 0 forced, and
       chi(t_j - t_P(c0)) == chi(2) chi(N(g_{c0+h})) (class-only, so the
       c0 -> chi map is a function across asym+twin lines).

 ALL   (all remaining non-spread line orbits, i.e. the b_ partner orbits of
       each M-pair (a_, b_) and any orbit not covered by the asym/twin
       loops; the non-spread line orbits are exactly the 2q members of the
       q M-pairs, two per t-value, K3071 Thm 4.1): BRIDGE/DISC/XLAM/CHI
       hold verbatim; tangency criterion re-checked per class (nmat
       halfbit sum 1 <=> t_P(c) == t_j <=> Delta_c == 0, K3071 Lem 2.2);
       DEG dichotomy and the c0 -> chi function property extend over all
       non-spread orbits. Together with the asym/twin loops this covers
       EVERY non-spread line orbit of the geometry (all 2q per q).

 PAIRC t_P is pair-constant: t_P(c) == t_P(d - c) for all classes c.
"""
import sys, json
sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure

def chi(q, x):
    x %= q
    if x == 0: return 0
    return 1 if pow(x, (q-1)//2, q) == 1 else -1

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
    m2 = F.mul(F.mul(tau, tau), F.mul(tau_K, tau_K))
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

    def split(x):
        xq = F.frob1[x]
        den = fsub(g2, F.frob1[g2])
        bb = F.mul(fsub(x, xq), F.inv(den))
        aa = fsub(x, F.mul(bb, g2))
        return aa % q, bb % q
    def det2(x, y):
        ax, bx = split(x); ay, by = split(y)
        return (ax*by - bx*ay) % q
    def trK(x):
        t = fadd(x, F.frob1[x])
        assert t < q, ('trace not in GF(q)', x, t)
        return t
    def class_of(x):
        if x == 0: return None
        L = F.log[x]
        assert L % (q*q+1) == 0, (x, L)
        return (L // (q*q+1)) % ncls

    zeta = F._pow(g2, q-1)   # order q+1
    gcls = [F._pow(g2, c) for c in range(ncls)]
    gopp = [F._pow(g2, (c+h) % ncls) for c in range(ncls)]  # g_{c+h}
    Ng = [F._pow(g, q+1) for g in gopp]                     # N(g_{c+h}) in GF(q)*
    Dg = [det2(gopp[c], gcls[c]) for c in range(ncls)]     # det(g_{c+h}, g_c)

    # LIN: for all c, all a in {g_k} (spans K with 1=g_0 and g2=g_1)
    R = {'LIN': True, 'LAM': True, 'BRIDGE': True, 'DISC': True, 'XLAM': True,
         'CHI': True, 'TAN': True, 'DEG': True, 'PAIRC': True, 'KAPPA': True,
         'TWIN': True, 'TWCHI': True}
    fails = []
    nlin = 0
    for c in range(ncls):
        gp = gopp[c]; Dc = Dg[c]
        assert Dc != 0, ('det(g_{c+h},g_c)=0', c)
        ginv = F.inv(gp)
        for k in range(ncls):
            a = gcls[k]
            lhs = (Dc * trK(F.mul(a, ginv))) % q
            rhs = (2 * det2(a, gcls[c])) % q
            nlin += 1
            if lhs != rhs:
                R['LIN'] = False; fails.append(('LIN', q, c, k, lhs, rhs))
        # extra: a = 1 + g2 (generic element)
        a = fadd(1, g2)
        lhs = (Dc * trK(F.mul(a, ginv))) % q
        rhs = (2 * det2(a, gcls[c])) % q
        if lhs != rhs:
            R['LIN'] = False; fails.append(('LINx', q, c, lhs, rhs))

    # t_P per class
    tP = {}
    for c in range(ncls):
        x = F.mul(m2, F._pow(zeta, c))
        tP[c] = (trK(x) * inv2) % q
    for c in range(ncls):
        if tP[c] != tP[(d - c) % ncls]:
            R['PAIRC'] = False; fails.append(('PAIRC', q, c, tP[c], tP[(d-c)%ncls]))

    nrow = 0; ncls_chk = 0; ndegtan = 0
    c0_chi = {}
    c0_list = []
    Nm2 = F._pow(m2, q + 1)   # N(m^2) in GF(q); m2 = tau^2 tau_K^2 = m^2 (K3111)
    for (a_, b_) in asym_pairs:
        j = a_
        li = rep_line[j]; lp = line_list[li]
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        s_ = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(s_))
        Nu = F._pow(u0, q*q+1); Nv = F._pow(v2, q*q+1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        # t_j = Tr_K(n n^q - 4 Nu Nv^q)/2 = n n^q - 2(Nu Nv^q + Nu^q Nv)
        tj = fsub(fsub(F.mul(n, F.frob1[n]), F.mul(2 % q, F.mul(Nu, F.frob1[Nv]))),
                  F.mul(2 % q, F.mul(F.frob1[Nu], Nv)))
        assert tj < q and F.frob1[tj] == tj, ('t_j not in GF(q)', q, j, tj)
        tj = tj % q
        nrow += 1
        # K3111 dichotomy re-check (asym: chi(t^2 - N(m^2)) == -1)
        sgn = chi(q, (tj*tj - Nm2) % q)
        if sgn != -1:
            R['TWCHI'] = False; fails.append(('TWCHI-asym', q, j, sgn))
        al = {}; be = {}; ga = {}
        for c in range(ncls):
            g = gcls[c]
            al[c] = det2(Nu, g); be[c] = det2(n, g); ga[c] = det2(Nv, g)
        # tangent classes
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][j] + nmat[lab2orb[(i+q+1) % n_po]][j] == 1]
        if len(ones) != 2:
            R['TAN'] = False; fails.append(('TANcount', q, j, ones))
        for i in ones:
            if tP[i] != tj:
                R['TAN'] = False; fails.append(('TANtP', q, j, i, tP[i], tj))
            if (be[i]*be[i] - 4*al[i]*ga[i]) % q != 0:
                R['TAN'] = False; fails.append(('TANdisc', q, j, i))
        # KAPPA: (P4) constant and its closed form at the degenerate class
        c0 = class_of(Nu)
        i1, i2 = ones
        kappa = None
        for c in range(ncls):
            if c in (i1, i2): continue
            Dc = (be[c]*be[c] - 4*al[c]*ga[c]) % q
            den = (det2(gcls[i1], gcls[c]) * det2(gcls[i2], gcls[c])) % q
            kc = (Dc * pow(den, q-2, q)) % q
            if kappa is None: kappa = kc
            elif kc != kappa:
                R['KAPPA'] = False; fails.append(('KAPPA-c', q, j, c, kc, kappa))
        if c0 not in (i1, i2) and be[c0] != 0:
            den0 = (det2(gcls[i1], gcls[c0]) * det2(gcls[i2], gcls[c0])) % q
            k0 = (be[c0]*be[c0] * pow(den0, q-2, q)) % q
            if k0 != kappa:
                R['KAPPA'] = False; fails.append(('KAPPA0', q, j, c0, k0, kappa))
        # per-class checks
        for c in range(ncls):
            ncls_chk += 1
            Dc = (be[c]*be[c] - 4*al[c]*ga[c]) % q          # Delta_c
            gp = gopp[c]; D2 = Dg[c]; Nc = Ng[c]
            # XLAM: disc(T_{c+h}) = 4 Delta_c / D2^2
            gi = F.inv(gp)
            tA = trK(F.mul(Nu, gi)); tB = trK(F.mul(n, gi)); tC = trK(F.mul(Nv, gi))
            disc = (tB*tB - 4*tA*tC) % q
            if (disc * D2 * D2) % q != (4 * Dc) % q:
                R['XLAM'] = False; fails.append(('XLAM', q, j, c, disc, Dc))
            # DISC (K3109 re-check)
            if (disc * Nc) % q != (2 * (tj - tP[c])) % q:
                R['DISC'] = False; fails.append(('DISC', q, j, c, (disc*Nc) % q, (2*(tj-tP[c])) % q))
            # BRIDGE exact
            lhs = (2 * Nc * Dc) % q
            rhs = ((tj - tP[c]) * D2 * D2) % q
            if lhs != rhs:
                R['BRIDGE'] = False; fails.append(('BRIDGE', q, j, c, lhs, rhs))
            # CHI level
            ch = chi(q, Dc)
            chp = chi(q, 2) * chi(q, Nc) * chi(q, tj - tP[c])
            if ch != chp:
                R['CHI'] = False; fails.append(('CHI', q, j, c, ch, chp))
        # DEG: degenerate class c0 = class(Nu); alpha = 0 always.
        # Delta_{c0} = beta^2; BRIDGE gives t_j = t_P(c0) iff beta = 0,
        # i.e. the degenerate class is then TANGENT (at the inf point <u0>).
        c0_list.append(c0)
        if al[c0] != 0:
            R['DEG'] = False; fails.append(('DEGalpha', q, j, c0))
        Dc0 = (be[c0]*be[c0] - 4*al[c0]*ga[c0]) % q
        if Dc0 != (be[c0]*be[c0]) % q:
            R['DEG'] = False; fails.append(('DEGdisc', q, j, c0))
        if be[c0] == 0:
            # degenerate-tangent: t_j == t_P(c0), c0 among tangent classes
            ndegtan += 1
            if tP[c0] != tj:
                R['DEG'] = False; fails.append(('DEGtan-t', q, j, c0, tP[c0], tj))
            if c0 not in ones:
                R['DEG'] = False; fails.append(('DEGtan-c', q, j, c0, ones))
            if chi(q, tj - tP[c0]) != 0:
                R['DEG'] = False; fails.append(('DEGtan-0', q, j, c0))
        else:
            ch0 = chi(q, tj - tP[c0])
            ch0_pred = chi(q, 2) * chi(q, Ng[c0])
            if ch0 != ch0_pred:
                R['DEG'] = False; fails.append(('DEGchi', q, j, c0, ch0, ch0_pred))
            if ch0 == 0:
                R['DEG'] = False; fails.append(('DEGchi0', q, j, c0))
            if c0 in ones:
                R['DEG'] = False; fails.append(('DEGsect', q, j, c0))
            c0_chi.setdefault(c0, set()).add(ch0)
    for c0, s in c0_chi.items():
        if len(s) != 1:
            R['DEG'] = False; fails.append(('DEGfunc', q, c0, sorted(s)))

    # ---- twin rep lines: same m = tau*tau_K normalization ----
    ntwin = 0; ncls_twin = 0
    twin_tjs = []
    for (a_, b_) in st['twin_pairs']:
        j = a_
        li = rep_line[j]; lp = line_list[li]
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        assert m != 0, ('twin rep line has m=0 (spread?)', q, j)
        s_ = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(s_))
        Nu = F._pow(u0, q*q+1); Nv = F._pow(v2, q*q+1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        tj = fsub(fsub(F.mul(n, F.frob1[n]), F.mul(2 % q, F.mul(Nu, F.frob1[Nv]))),
                  F.mul(2 % q, F.mul(F.frob1[Nu], Nv)))
        assert tj < q and F.frob1[tj] == tj, ('t_j not in GF(q)', q, j, tj)
        tj = tj % q
        ntwin += 1
        twin_tjs.append(tj)
        # K3111 dichotomy re-check (twin: chi(t^2 - N(m^2)) == +1)
        sgn = chi(q, (tj*tj - Nm2) % q)
        if sgn != 1:
            R['TWCHI'] = False; fails.append(('TWCHI-twin', q, j, sgn))
        al = {}; be = {}; ga = {}
        for c in range(ncls):
            g = gcls[c]
            al[c] = det2(Nu, g); be[c] = det2(n, g); ga[c] = det2(Nv, g)
        # twin: no tangent class, so t_j must miss every t_P(c)
        for c in range(ncls):
            if tP[c] == tj:
                R['TWIN'] = False; fails.append(('TWIN-tP', q, j, c, tj))
        # per-class checks (BRIDGE/DISC/XLAM/CHI verbatim)
        for c in range(ncls):
            ncls_twin += 1
            Dc = (be[c]*be[c] - 4*al[c]*ga[c]) % q
            if Dc == 0:
                R['TWIN'] = False; fails.append(('TWIN-disc0', q, j, c))
            gp = gopp[c]; D2 = Dg[c]; Nc = Ng[c]
            gi = F.inv(gp)
            tA = trK(F.mul(Nu, gi)); tB = trK(F.mul(n, gi)); tC = trK(F.mul(Nv, gi))
            disc = (tB*tB - 4*tA*tC) % q
            if (disc * D2 * D2) % q != (4 * Dc) % q:
                R['XLAM'] = False; fails.append(('XLAMt', q, j, c, disc, Dc))
            if (disc * Nc) % q != (2 * (tj - tP[c])) % q:
                R['DISC'] = False; fails.append(('DISCt', q, j, c))
            lhs = (2 * Nc * Dc) % q
            rhs = ((tj - tP[c]) * D2 * D2) % q
            if lhs != rhs:
                R['BRIDGE'] = False; fails.append(('BRIDGEt', q, j, c, lhs, rhs))
            ch = chi(q, Dc)
            chp = chi(q, 2) * chi(q, Nc) * chi(q, tj - tP[c])
            if ch != chp:
                R['CHI'] = False; fails.append(('CHIt', q, j, c, ch, chp))
        # DEG at c0 (twin: beta_{c0} != 0 forced, case (b) impossible)
        c0 = class_of(Nu)
        c0_list.append(c0)
        if al[c0] != 0:
            R['DEG'] = False; fails.append(('DEGalpha-t', q, j, c0))
        Dc0 = (be[c0]*be[c0] - 4*al[c0]*ga[c0]) % q
        if Dc0 != (be[c0]*be[c0]) % q or be[c0] == 0:
            R['DEG'] = False; fails.append(('DEGbeta-t', q, j, c0, be[c0]))
        ch0 = chi(q, tj - tP[c0])
        ch0_pred = chi(q, 2) * chi(q, Ng[c0])
        if ch0 != ch0_pred or ch0 == 0:
            R['DEG'] = False; fails.append(('DEGchi-t', q, j, c0, ch0, ch0_pred))
        c0_chi.setdefault(c0, set()).add(ch0)
    # TWIN-COMP: {t_P values} disjoint union {twin t_j} = GF(q)  (K3109 (iv))
    tPset = set(tP.values())
    tset = set(twin_tjs)
    if len(tPset) != (q + 1) // 2:
        R['TWIN'] = False; fails.append(('TWIN-ntP', q, len(tPset)))
    if len(twin_tjs) != (q - 1) // 2 or len(tset) != len(twin_tjs):
        R['TWIN'] = False; fails.append(('TWIN-uniq', q, twin_tjs))
    if tPset & tset:
        R['TWIN'] = False; fails.append(('TWIN-inter', q, sorted(tPset & tset)))
    if (tPset | tset) != set(range(q)):
        R['TWIN'] = False; fails.append(('TWIN-cover', q, sorted(tPset | tset)))

    # ---- all remaining non-spread line orbits (partner b_ orbits etc.) ----
    # BRIDGE/DISC/XLAM/CHI and the tangency criterion are line-type-free;
    # this loop covers every non-spread orbit not already checked above
    # (the b_ partner of each M-pair; non-spread orbits = 2q = q M-pairs
    # x 2 orbits, one pair per t-value, K3071 Thm 4.1), so the whole run
    # checks EVERY non-spread line orbit.
    mpair_orbs = set(a_ for (a_, b_) in asym_pairs) | set(a_ for (a_, b_) in st['twin_pairs'])
    nall = 0; ncls_all = 0; nspread = 0; ndegtan_all = 0
    for j in sorted(set(line_orbit)):
        if j in mpair_orbs: continue
        li = rep_line[j]; lp = line_list[li]
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        if m == 0:
            nspread += 1
            continue
        s_ = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(s_))
        Nu = F._pow(u0, q*q+1); Nv = F._pow(v2, q*q+1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        tj = fsub(fsub(F.mul(n, F.frob1[n]), F.mul(2 % q, F.mul(Nu, F.frob1[Nv]))),
                  F.mul(2 % q, F.mul(F.frob1[Nu], Nv)))
        assert tj < q and F.frob1[tj] == tj, ('t_j not in GF(q)', q, j, tj)
        tj = tj % q
        nall += 1
        al = {}; be = {}; ga = {}
        for c in range(ncls):
            g = gcls[c]
            al[c] = det2(Nu, g); be[c] = det2(n, g); ga[c] = det2(Nv, g)
        # tangency criterion (K3071 Lem 2.2 re-check, all lines):
        # nmat halfbit sum 1  <=>  t_P(c) = t_j  <=>  Delta_c = 0
        ones = [i for i in range(ncls)
               if nmat[lab2orb[i]][j] + nmat[lab2orb[(i+q+1) % n_po]][j] == 1]
        zeros = [c for c in range(ncls) if tP[c] == tj]
        if set(ones) != set(zeros):
            R['TAN'] = False; fails.append(('TANall-tP', q, j, ones, zeros))
        for c in range(ncls):
            ncls_all += 1
            Dc = (be[c]*be[c] - 4*al[c]*ga[c]) % q
            if (Dc == 0) != (c in set(ones)):
                R['TAN'] = False; fails.append(('TANall-disc', q, j, c, Dc))
            gp = gopp[c]; D2 = Dg[c]; Nc = Ng[c]
            gi = F.inv(gp)
            tA = trK(F.mul(Nu, gi)); tB = trK(F.mul(n, gi)); tC = trK(F.mul(Nv, gi))
            disc = (tB*tB - 4*tA*tC) % q
            if (disc * D2 * D2) % q != (4 * Dc) % q:
                R['XLAM'] = False; fails.append(('XLAMa', q, j, c, disc, Dc))
            if (disc * Nc) % q != (2 * (tj - tP[c])) % q:
                R['DISC'] = False; fails.append(('DISCa', q, j, c))
            lhs = (2 * Nc * Dc) % q
            rhs = ((tj - tP[c]) * D2 * D2) % q
            if lhs != rhs:
                R['BRIDGE'] = False; fails.append(('BRIDGEa', q, j, c, lhs, rhs))
            ch = chi(q, Dc)
            chp = chi(q, 2) * chi(q, Nc) * chi(q, tj - tP[c])
            if ch != chp:
                R['CHI'] = False; fails.append(('CHIa', q, j, c, ch, chp))
        # DEG at c0 (same dichotomy, now on all lines)
        c0 = class_of(Nu)
        c0_list.append(c0)
        if al[c0] != 0:
            R['DEG'] = False; fails.append(('DEGalpha-a', q, j, c0))
        Dc0 = (be[c0]*be[c0] - 4*al[c0]*ga[c0]) % q
        if Dc0 != (be[c0]*be[c0]) % q:
            R['DEG'] = False; fails.append(('DEGdisc-a', q, j, c0))
        if be[c0] == 0:
            ndegtan_all += 1
            if tP[c0] != tj or c0 not in set(ones):
                R['DEG'] = False; fails.append(('DEGtan-a', q, j, c0))
        else:
            ch0 = chi(q, tj - tP[c0])
            ch0_pred = chi(q, 2) * chi(q, Ng[c0])
            if ch0 != ch0_pred or ch0 == 0:
                R['DEG'] = False; fails.append(('DEGchi-a', q, j, c0, ch0, ch0_pred))
            c0_chi.setdefault(c0, set()).add(ch0)
    # c0 -> chi function property over ALL non-spread lines (asym+twin+other)
    for c0, s in c0_chi.items():
        if len(s) != 1:
            R['DEG'] = False; fails.append(('DEGfunc-a', q, c0, sorted(s)))
    return dict(q=q, nlin=nlin, nrow=nrow, ntwin=ntwin, ncls_chk=ncls_chk,
                ncls_twin=ncls_twin, ndegtan=ndegtan, nall=nall,
                ncls_all=ncls_all, nspread=nspread, ndegtan_all=ndegtan_all,
                R=R, c0_list=c0_list,
                c0_chi={k: sorted(v) for k, v in c0_chi.items()},
                fails=fails[:10])

if __name__ == '__main__':
    import os
    qs = [int(x) for x in sys.argv[1:]] or [5, 7]
    out = []
    if os.path.exists('outputs/verify_bridge.json'):
        with open('outputs/verify_bridge.json') as f:
            out = [r for r in json.load(f) if r['q'] not in qs]
    for q in qs:
        r = analyze(q)
        print(json.dumps(r))
        out.append(r)
    out.sort(key=lambda r: r['q'])
    with open('outputs/verify_bridge.json', 'w') as f:
        json.dump(out, f, indent=1)
