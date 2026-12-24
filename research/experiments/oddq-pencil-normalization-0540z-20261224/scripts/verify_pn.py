"""
Pencil normalization theorem (PN) verification (0530z fastlane).

Theorem PN (universal; proof in notes/notes-0530z.md of this kit):
For every non-spread line l = <u0, v2> (m(u0,v2) = tau*tau_K) of the
odd-q norm model and every class c in Z_{q+1} (rep g_c = g2^c):

    Delta_c = gamma_q * eta^c * ( t(l) - t_P(c) )

with model constants (q-only, line- and class-independent)
    eta   = N_{K/GF(q)}(g2) = g2^(q+1)   (generator of GF(q)*),
    delta = (g2 - g2^sigma) / tau_K      (in GF(q)*),
    gamma_q = -2 / (eta * delta^2)       (in GF(q)*),

where Delta_c = beta_c^2 - 4 alpha_c gamma_c is the class-pencil
discriminant (K3171 (P1)/(P4)), t(l) = Tr(n n^sigma - 4 Nu Nv^sigma)/2
is the line t-value, and t_P(c) = Tr(m^2 zeta^c)/2 (zeta = g2^(q-1)) is
the pair t-value.

Checks per q (all non-spread line orbits j, all classes c):
  B0  constants: delta in GF(q)* (g2-coordinate 0), eta in GF(q)*,
      chi(eta) = -1, chi(gamma_q) = -chi(-2)
  B1  Lemma TP at form level:
      Tr(x / g2^{c+h}) = -(delta * eta^{-c}) * det(x, g2^c)
      for x in {Nu, n, Nv}  (h = (q+1)/2)
  B2  discriminant proportionality:
      disc_c = (delta * eta^{-c})^2 * Delta_c
      (disc_c = trace-form disc with rep g2^{c+h})
  B3  (D) re-check (K3109/2350z, = K3071 Lem 2.2 normalization):
      disc_c * N(g2^{c+h}) = 2*(t(l) - t_P(c))
  B4  PN main identity: Delta_c = gamma_q*eta^c*(t(l) - t_P(c))
      for ALL classes c (both sides 0 exactly at the tangent classes)
  B5  profile formula in t-terms:
      prof_c = 2*[chi(gamma_q)*(-1)^c*chi(t - t_P(c)) = +1]
             + [t = t_P(c)]
  B6  asym lines (tangent pair {i1,i2}, kappa_j from K3171 (P4)):
      kappa_j * det(g_{i1},g_c) * det(g_{i2},g_c)
        = gamma_q*eta^c*(t - t_P(c))  for all c;
      twin lines: Delta_c != 0 for all c and t(l) not in {t_P}
  B7  deck -> t closed form (K3171 (P5) + K3109):
      t(l) = t_P(i) for both tangent classes i computed from deck data
      alone (C != 0: class(W - 2s Nu), class(W + 2s Nu);
       C == 0: class(Nu), class(l^2 Nu - 4 Nv))
  B8  t_P reconstruction / j-independence:
      t_P(c) = t(l) - Delta_c/(gamma_q*eta^c) for all c, for EVERY
      non-spread line l (each line's pencil reproduces the global
      pair t-value table)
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


def sqrtq(q, x):
    x %= q
    if x == 0:
        return 0
    if pow(x, (q - 1) // 2, q) != 1:
        return None
    if q % 4 == 3:
        return pow(x, (q + 1) // 4, q)
    for v in range(1, q):
        if v * v % q == x:
            return v
    return None


def analyze(q):
    t0 = time.time()
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    g2 = M['g2']; tau = M['tau']
    fadd, fsub = M['fadd'], M['fsub']
    trace_K = M['trace_K']
    tau_K = F._pow(g2, (q + 1) // 2)
    m2 = F.mul(F.mul(tau, tau), F.mul(tau_K, tau_K))
    zeta = F._pow(g2, q - 1)
    ncls = q + 1
    n_po = 2 * (q + 1)
    h = ncls // 2
    d = st['d']
    inv2 = (q + 1) // 2
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']
    spread = st['spread']

    def split(x):
        xq = F.frob1[x]
        den = fsub(g2, F.frob1[g2])
        bb = F.mul(fsub(x, xq), F.inv(den))
        aa = fsub(x, F.mul(bb, g2))
        return aa % q, bb % q

    def det2(x, y):
        ax, bx = split(x); ay, by = split(y)
        return (ax * by - bx * ay) % q

    def class_of(x):
        if x == 0:
            return None
        L = F.log[x]
        assert L % (q * q + 1) == 0, (x, L)
        return (L // (q * q + 1)) % ncls

    # ---- model constants (B0) ----
    D = fsub(g2, F.frob1[g2])          # g2 - g2^sigma, trace-zero
    delta_K = F.mul(D, F.inv(tau_K))   # claim: in GF(q)*
    d1, d2 = split(delta_K)
    eta = F._pow(g2, q + 1)            # generator of GF(q)*
    B0 = (d2 == 0 and 0 < d1 < q and 0 < eta < q
          and chi(q, eta) == -1)
    delta = d1
    gam = (q - 2) * pow(eta * delta % q * delta % q, q - 2, q) % q
    B0 = B0 and (chi(q, gam) == -chi(q, (q - 2) % q))

    # pair t-values t_P(c) = Tr(m^2 zeta^c)/2 (model class c)
    tP = {}
    for i in range(ncls):
        zi = F._pow(zeta, i)
        tP[i] = (trace_K(F.mul(m2, zi)) * inv2) % q
    for i in range(ncls):
        assert tP[i] == tP[(d - i) % ncls], ("pair invariance", q, i)
    tPset = set(tP.values())

    # class reps and norms
    gcls = [F._pow(g2, c) for c in range(ncls)]
    Ncls = [F._pow(g, q + 1) for g in gcls]        # = eta^c
    # trace-form reps g2^{c+h} with the RAW exponent (no mod-(q+1)
    # reduction): g2^{c+h} = g2^c * tau_K exactly, which is what
    # Lemma TP uses.  (The reduced rep g2^{(c+h) mod (q+1)} differs
    # by an element of GF(q)* = eta^k, k = floor((c+h)/(q+1)), which
    # rescales the trace form by eta^{-k} and its disc by eta^{-2k};
    # both conventions satisfy their own version of (D).)
    crep = [F._pow(g2, c + h) for c in range(ncls)]
    Ncrep = [pow(eta, c + h, q) for c in range(ncls)]
    for x in Ncls + Ncrep:
        assert x < q

    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    R = {'B0': B0, 'B1': True, 'B2': True, 'B3': True, 'B4': True,
         'B5': True, 'B6': True, 'B7': True, 'B8': True}
    fails = []
    n_lines = 0; n_asym = 0; n_twin = 0

    for j in range(n_po):
        if spread[j]:
            continue
        n_lines += 1
        li = rep_line[j]
        lp = line_list[li]
        u0 = point_list[lp[0]]; v0_ = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u0], v0_), F.mul(u0, F.frob2[v0_]))
        s_ = F.mul(F.mul(m, F.inv(tau)), F.inv(tau_K))
        v2 = F.mul(v0_, F.inv(s_))
        Nu = F._pow(u0, q * q + 1); Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u0], v2), F.mul(u0, F.frob2[v2]))
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        t = (trace_K(Gk) * inv2) % q
        is_twin = st['twin'][j]
        if is_twin:
            n_twin += 1
        else:
            n_asym += 1
        prof = [nmat[lab2orb[c]][j] + nmat[lab2orb[(c + q + 1) % n_po]][j]
                for c in range(ncls)]
        ones = [c for c in range(ncls) if prof[c] == 1]

        # deck coefficients (split convention)
        a1, a2 = split(Nu); n1, n2 = split(n); v1, v2c = split(Nv)
        A = (a2 * v1 - a1 * v2c) % q
        B = (n2 * v1 - n1 * v2c) % q
        C = (n2 * a1 - n1 * a2) % q
        s2 = (A * A + B * C) % q

        alp = {}; bet = {}; gamc = {}; Dl = {}
        for c in range(ncls):
            g = gcls[c]
            alp[c] = det2(Nu, g); bet[c] = det2(n, g); gamc[c] = det2(Nv, g)
            Dl[c] = (bet[c] * bet[c] - 4 * alp[c] * gamc[c]) % q

        for c in range(ncls):
            etac = Ncls[c]                      # eta^c
            inv_etac = pow(etac, q - 2, q)
            fac = delta * inv_etac % q          # delta/eta^c
            cr = crep[c]
            # B1: Lemma TP at form level
            for (x, al) in ((Nu, alp[c]), (n, bet[c]), (Nv, gamc[c])):
                tr = trace_K(F.mul(x, F.inv(cr))) % q
                if tr != (-fac * al) % q:
                    R['B1'] = False
                    fails.append(('B1', q, j, c, tr, (-fac * al) % q))
            # B2: disc proportionality
            TrA = trace_K(F.mul(Nu, F.inv(cr))) % q
            TrB = trace_K(F.mul(n, F.inv(cr))) % q
            TrC = trace_K(F.mul(Nv, F.inv(cr))) % q
            disc = (TrB * TrB - 4 * TrA * TrC) % q
            if disc != (fac * fac * Dl[c]) % q:
                R['B2'] = False
                fails.append(('B2', q, j, c, disc, (fac * fac * Dl[c]) % q))
            # B3: (D) re-check
            if (disc * Ncrep[c]) % q != (2 * (t - tP[c])) % q:
                R['B3'] = False
                fails.append(('B3', q, j, c))
            # B4: PN main
            rhs = gam * etac % q * ((t - tP[c]) % q) % q
            if Dl[c] != rhs:
                R['B4'] = False
                fails.append(('B4', q, j, c, Dl[c], rhs))
            # B5: profile formula in t-terms
            if t == tP[c]:
                pred = 1
            else:
                sgn = chi(q, gam) * (1 if c % 2 == 0 else -1) * chi(q, (t - tP[c]) % q)
                pred = 2 if sgn == 1 else 0
            if pred != prof[c]:
                R['B5'] = False
                fails.append(('B5', q, j, c, pred, prof[c]))
            # B8: t_P reconstruction
            tprec = (t - Dl[c] * pow(gam * etac % q, q - 2, q)) % q
            if tprec != tP[c]:
                R['B8'] = False
                fails.append(('B8', q, j, c, tprec, tP[c]))

        if is_twin:
            # B6 twin side
            if any(Dl[c] == 0 for c in range(ncls)):
                R['B6'] = False
                fails.append(('B6twin-D0', q, j))
            if t in tPset:
                R['B6'] = False
                fails.append(('B6twin-t', q, j))
        else:
            # tangent pair from profile
            if len(ones) != 2:
                R['B6'] = False; R['B7'] = False
                fails.append(('B6-ones', q, j, ones))
            else:
                i1, i2 = ones
                # kappa_j from the first class with nonzero det product
                kappa = None
                for c in range(ncls):
                    dd = (det2(gcls[i1], gcls[c]) * det2(gcls[i2], gcls[c])) % q
                    if dd != 0:
                        kappa = Dl[c] * pow(dd, q - 2, q) % q
                        break
                for c in range(ncls):
                    dd = (det2(gcls[i1], gcls[c]) * det2(gcls[i2], gcls[c])) % q
                    lhs = kappa * dd % q
                    rhs = gam * Ncls[c] % q * ((t - tP[c]) % q) % q
                    if lhs != rhs:
                        R['B6'] = False
                        fails.append(('B6', q, j, c, lhs, rhs))
                # B7: deck -> t
                if chi(q, s2) != 1:
                    R['B7'] = False
                    fails.append(('B7-chi', q, j, s2))
                else:
                    eS = sqrtq(q, s2)
                    if C != 0:
                        W = fadd(F.mul(C, n), F.mul((2 * A) % q, Nu))
                        Xm = fsub(W, F.mul((2 * eS) % q, Nu))
                        Xp = fadd(W, F.mul((2 * eS) % q, Nu))
                        dcls = {class_of(Xm), class_of(Xp)}
                    else:
                        lam = (n1 * pow(a1, q - 2, q)) % q if a1 != 0 \
                            else (n2 * pow(a2, q - 2, q)) % q
                        Xo = fsub(F.mul((lam * lam) % q, Nu), F.mul(4 % q, Nv))
                        dcls = {class_of(Nu), class_of(Xo)}
                    if dcls != {i1, i2}:
                        R['B7'] = False
                        fails.append(('B7-cls', q, j, sorted(dcls, key=str), [i1, i2]))
                    for i in dcls:
                        if tP[i] != t:
                            R['B7'] = False
                            fails.append(('B7-t', q, j, i, tP[i], t))

    out = {'q': q, 'n_lines': n_lines, 'n_asym': n_asym, 'n_twin': n_twin,
           'eta': eta, 'delta': delta, 'gamma_q': gam,
           'R': R, 'fails': fails[:10], 'time': round(time.time() - t0, 1)}
    ok = all(v for v in R.values())
    print(f"q={q}: lines={n_lines} (asym={n_asym}, twin={n_twin}) "
          f"B0={R['B0']} B1={R['B1']} B2={R['B2']} B3={R['B3']} "
          f"B4={R['B4']} B5={R['B5']} B6={R['B6']} B7={R['B7']} "
          f"B8={R['B8']} ({out['time']}s) {'ALL PASS' if ok else 'FAIL'}",
          flush=True)
    return out


def main():
    import os
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11]
    results = []
    for q in qs:
        results.append(analyze(q))
    outname = os.environ.get('PN_OUT',
                             'outputs/verify_pn.json')
    with open(outname, 'w') as f:
        json.dump(results, f, indent=1)
    print('saved ' + outname, flush=True)


if __name__ == '__main__':
    main()
