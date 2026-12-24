"""Verify the deck -> t_j closed form (TDEC) and the twin-line extension of
the pencil-trace bridge (K3173 scope note), 0630z fastlane.

New statements under test (universal claims; each is a composition of proved
results, cross-checked here numerically against the model):

TDEC (deck -> t_j closed form; every asym M-pair rep line):
  deck (Nu, n, Nv) of the normalized basis (m(u0,v2) = tau*tau_K),
  m2 = n^2 - 4 Nu Nv            (K3111 Lemma DISC, re-checked as DISC2),
  A = -det(Nu,Nv), B = det(Nv,n), C = det(Nu,n)   (0500z split convention),
  s^2 = A^2 + BC in GF(q)*       (asym: chi = +1, K3077 Thm SZ, re-checked),
  W = C*n + 2*A*Nu in K.
  (a) C != 0: W - 2s Nu and W + 2s Nu are nonzero, their classes are the
      tangent pair tau_j (K3171 (P5a), re-checked as P5), and
        t_j = Tr(m2 * (W - 2s Nu)^(q-1)) / 2
            = Tr(m2 * (W + 2s Nu)^(q-1)) / 2        (TDEC)
      via K3099 (t_P(c) = Tr(m2 zeta^c)/2), zeta^(class x) = x^(q-1),
      and K3109 (t_P(tau_j) = t_j).
  (b) C = 0 (n = lambda*Nu; exactly the degenerate-tangent rows):
      tau_j = {class(Nu), class(lambda^2 Nu - 4 Nv)} (K3171 (P5b)) and
        t_j = Tr(m2 * Nu^(q-1)) / 2
            = Tr(m2 * (lambda^2 Nu - 4 Nv)^(q-1)) / 2.
  Since t_j is the deck t-value Tr(n n^q - 4 Nu Nv^q)/2, TDEC is a
  nontrivial fully explicit deck identity; no line geometry, no class
  discrete log (class enters only through x -> x^(q-1)).

TWIN (K3173 BRIDGE extension to twin lines; LIN is line-free and K3109
  Lemma (D) is proved for all non-spread lines, so BRIDGE extends
  verbatim; this kit supplies the missing numerical coverage):
  for every twin line orbit l (normalized basis, deck t-value t(l)):
  BRIDGET  2 N(g_{c+h}) Delta_c = (t(l) - t_P(c)) det(g_{c+h}, g_c)^2
  XLAMT    disc(T_{c+h}) det(g_{c+h},g_c)^2 = 4 Delta_c
  DISCT    disc(T_{c+h}) N(g_{c+h}) = 2 (t(l) - t_P(c))
  CHIT     chi(Delta_c) = chi(2) chi(N(g_{c+h})) chi(t(l) - t_P(c))
  TWINSEC  Delta_c != 0 for all c (twins have no tangent class);
           profile values in {0,2}; t(l) not in {t_P(c)}
  DEGT     at c0 = class(Nu): alpha = 0, Delta_{c0} = beta^2 != 0
  SZ       chi(A^2 + BC) = -1 for twin lines, +1 for asym lines (re-check)
"""
import sys, json, time
sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure

def chi(q, x):
    x %= q
    if x == 0: return 0
    return 1 if pow(x, (q-1)//2, q) == 1 else -1

def analyze(q):
    t0 = time.time()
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
    line_orbit = G['line_orbit']
    spread = st['spread']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line: rep_line[j] = li
    asym_pairs = st['asym_pairs']

    inv_den = F.inv(fsub(g2, F.frob1[g2]))
    def split(x):
        xq = F.frob1[x]
        bb = F.mul(fsub(x, xq), inv_den)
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
    gopp = [F._pow(g2, (c+h) % ncls) for c in range(ncls)]
    Ng = [F._pow(g, q+1) for g in gopp]
    Dg = [det2(gopp[c], gcls[c]) for c in range(ncls)]
    inv_gopp = [F.inv(g) for g in gopp]
    # sqrt table in GF(q)
    sq = {}
    for s in range(1, q):
        sq.setdefault(s*s % q, s)

    # t_P per class (model m2)
    tP = {}
    for c in range(ncls):
        tP[c] = (trK(F.mul(m2, F._pow(zeta, c))) * inv2) % q

    R = {'DISC2': True, 'P5': True, 'TDEC': True, 'SZ': True,
         'BRIDGET': True, 'XLAMT': True, 'DISCT': True, 'CHIT': True,
         'TWINSEC': True, 'DEGT': True}
    fails = []
    n_asym = 0; n_twin = 0; n_cls_chk = 0; n_degtan = 0
    ndec0 = 0  # C == 0 rows (should equal degenerate-tangent rows)

    def deck_of(li):
        lp = line_list[li]
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        s_ = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(s_))
        Nu = F._pow(u0, q*q+1); Nv = F._pow(v2, q*q+1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        tj = fsub(fsub(F.mul(n, F.frob1[n]), F.mul(2 % q, F.mul(Nu, F.frob1[Nv]))),
                  F.mul(2 % q, F.mul(F.frob1[Nu], Nv)))
        assert tj < q and F.frob1[tj] == tj, ('t not in GF(q)', q, tj)
        return Nu, Nv, n, tj % q

    def t_pred(x):
        # Tr(m2_deck * x^(q-1))/2 for x in K*
        return (trK(F.mul(m2_deck, F._pow(x, q-1))) * inv2) % q

    # ---- asym rep lines: TDEC ----
    for (a_, b_) in asym_pairs:
        j = a_
        Nu, Nv, n, tj = deck_of(rep_line[j])
        n_asym += 1
        m2_deck = fsub(F.mul(n, n), F.mul(4 % q, F.mul(Nu, Nv)))
        if m2_deck != m2:
            R['DISC2'] = False; fails.append(('DISC2', q, j))
        A = (-det2(Nu, Nv)) % q
        B = det2(Nv, n)
        C = det2(Nu, n)
        s2v = (A*A + B*C) % q
        if chi(q, s2v) != 1:
            R['SZ'] = False; fails.append(('SZasym', q, j, s2v))
        s = sq.get(s2v)
        assert s is not None, ('no sqrt', q, j, s2v)
        W = fadd(F.mul(C, n), F.mul(2 % q, F.mul(A, Nu)))
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][j] + nmat[lab2orb[(i+q+1) % n_po]][j] == 1]
        assert len(ones) == 2, ('tangent count', q, j, ones)
        c0 = class_of(Nu)
        beta_c0 = det2(n, gcls[c0])
        if (C == 0) != (beta_c0 == 0):
            R['P5'] = False; fails.append(('CvsBeta', q, j, C, beta_c0))
        if C == 0:
            n_degtan += 1
        ndec0 += (1 if C == 0 else 0)
        if C != 0:
            x1 = fsub(W, F.mul((2*s) % q, Nu))
            x2 = fadd(W, F.mul((2*s) % q, Nu))
            if x1 == 0 or x2 == 0:
                R['P5'] = False; fails.append(('P5zero', q, j))
            else:
                cl1 = class_of(x1); cl2 = class_of(x2)
                if {cl1, cl2} != set(ones):
                    R['P5'] = False; fails.append(('P5a', q, j, cl1, cl2, ones))
                if t_pred(x1) != tj or t_pred(x2) != tj:
                    R['TDEC'] = False; fails.append(('TDEC', q, j, t_pred(x1), t_pred(x2), tj))
        else:
            # n = lambda * Nu, lambda in GF(q) (possibly 0)
            if n == 0:
                lam = 0
            else:
                ratio = F.mul(n, F.inv(Nu))
                assert F.frob1[ratio] == ratio and ratio < q, ('lam not GF(q)', q, j)
                lam = ratio
            y1 = Nu
            y2 = fsub(F.mul(lam*lam % q, Nu), F.mul(4 % q, Nv))
            cl1 = class_of(y1)
            if cl1 not in ones:
                R['P5'] = False; fails.append(('P5b1', q, j, cl1, ones))
            if y2 == 0:
                R['P5'] = False; fails.append(('P5bzero', q, j))
            else:
                cl2 = class_of(y2)
                if cl2 not in ones or cl1 == cl2:
                    R['P5'] = False; fails.append(('P5b2', q, j, cl1, cl2, ones))
                if t_pred(y2) != tj:
                    R['TDEC'] = False; fails.append(('TDECb2', q, j, t_pred(y2), tj))
            if t_pred(y1) != tj:
                R['TDEC'] = False; fails.append(('TDECb1', q, j, t_pred(y1), tj))

    # ---- twin line orbits: BRIDGE extension ----
    for j in range(n_po):
        if spread[j] or not st['twin'][j]:
            continue
        Nu, Nv, n, t = deck_of(rep_line[j])
        n_twin += 1
        A = (-det2(Nu, Nv)) % q
        B = det2(Nv, n)
        C = det2(Nu, n)
        if chi(q, (A*A + B*C) % q) != -1:
            R['SZ'] = False; fails.append(('SZtwin', q, j))
        tang_any = False
        for c in range(ncls):
            n_cls_chk += 1
            g = gcls[c]
            al = det2(Nu, g); be = det2(n, g); ga = det2(Nv, g)
            Dc = (be*be - 4*al*ga) % q
            gp = gopp[c]; D2 = Dg[c]; Nc = Ng[c]; gi = inv_gopp[c]
            tA = trK(F.mul(Nu, gi)); tB = trK(F.mul(n, gi)); tC = trK(F.mul(Nv, gi))
            disc = (tB*tB - 4*tA*tC) % q
            if (disc * D2 * D2) % q != (4 * Dc) % q:
                R['XLAMT'] = False; fails.append(('XLAMT', q, j, c))
            if (disc * Nc) % q != (2 * (t - tP[c])) % q:
                R['DISCT'] = False; fails.append(('DISCT', q, j, c))
            lhs = (2 * Nc * Dc) % q
            rhs = ((t - tP[c]) * D2 * D2) % q
            if lhs != rhs:
                R['BRIDGET'] = False; fails.append(('BRIDGET', q, j, c, lhs, rhs))
            if chi(q, Dc) != chi(q, 2) * chi(q, Nc) * chi(q, t - tP[c]):
                R['CHIT'] = False; fails.append(('CHIT', q, j, c))
            prof_c = nmat[lab2orb[c]][j] + nmat[lab2orb[(c+q+1) % n_po]][j]
            if prof_c not in (0, 2):
                R['TWINSEC'] = False; fails.append(('TWINprof', q, j, c, prof_c))
            if t == tP[c]:
                R['TWINSEC'] = False; fails.append(('TWINtP', q, j, c))
            if Dc == 0:
                tang_any = True
        if tang_any:
            R['TWINSEC'] = False; fails.append(('TWINtan', q, j))
        c0 = class_of(Nu)
        if det2(Nu, gcls[c0]) != 0:
            R['DEGT'] = False; fails.append(('DEGTalpha', q, j, c0))
        if det2(n, gcls[c0]) == 0:
            R['DEGT'] = False; fails.append(('DEGTbeta', q, j, c0))

    out = dict(q=q, n_asym=n_asym, n_twin=n_twin, n_cls_chk=n_cls_chk,
               n_degtan=n_degtan, ndec0=ndec0, R=R,
               time=round(time.time() - t0, 1), fails=fails[:10])
    return out

if __name__ == '__main__':
    import os
    qs = [int(x) for x in sys.argv[1:]] or [5, 7]
    out = []
    if os.path.exists('outputs/verify_tdec_twin.json'):
        with open('outputs/verify_tdec_twin.json') as f:
            out = [r for r in json.load(f) if r['q'] not in qs]
    for q in qs:
        r = analyze(q)
        ok = all(r['R'].values())
        print(f"q={r['q']}: asym={r['n_asym']} twin={r['n_twin']} degtan={r['n_degtan']} "
              f"{'ALL PASS' if ok else 'FAIL'} ({r['time']}s) {json.dumps(r['R']) if not ok else ''}",
              flush=True)
        out.append(r)
    out.sort(key=lambda r: r['q'])
    with open('outputs/verify_tdec_twin.json', 'w') as f:
        json.dump(out, f, indent=1)
