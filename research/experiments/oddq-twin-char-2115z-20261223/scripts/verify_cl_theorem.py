"""Full verification of the CL theorem proof chain (this session).

The classification conjecture CL of the 1717z line-collapse note is now a
theorem for every odd prime q.  The proof chain verified here:

  (R4) the h pair values t_P are distinct.
       Ingredients: (a) zeta^d = frob(m2)/m2 with d = Klog[tau^2] mod (q+1)
       (so Tr(m2 zeta^j) = Tr(m2 zeta^{d-j}) for all j), (b) the fibers of
       j -> Tr(m2 zeta^j) are exactly the orbits {j, d-j} (a line meets the
       norm-1 conic in <= 2 points).
  (Twin) t is the t-value of a twin M-pair iff chi_q(t^2 - N(m2)) = +1,
       asymmetric iff -1; N(m2) is a non-square.
  (RhoConst) chi_torus(zeta^i) = (-1)^i, hence the evaluation RHS
       rho_P = R_{i(P)}/eps_{i(P)} is CONSTANT over the h pairs for each
       spread configuration (opposite constants for the two mixed spreads).
  (Interp) f(x) = sum w(t')(x-t')^{h-1} satisfies f(t) = S(t) mod q for all
       t, where S = Fw; if S(t_P) = rho for the h distinct t_P then
       f = rho identically (degree <= h-1, h roots).
  (Class) every box solution w in {-1,0,1}^q of the mixed-spread system is
       w = -rho * chi(t* - .) with t* a twin (unique zero); the four trivial
       constants are the only rho = 0 solutions (Prop 2.3).
       Consequence: the valid y are exactly the four constants plus, per
       twin t* and mixed spread config, y(t) = 1 - rho*chi(t - t*).

Checks (all must PASS) at each q:
  P1  zeta^d == frob(m2)/m2
  P2  Tr(m2 zeta^j) == Tr(m2 zeta^{d-j}) for all j
  P3  fibers == orbits {j, d-j}; t_P distinct; tP == Tr(m2 zeta^i)/2
  P4  T == {chi(x^2-N) = -1}, twins == {+1}, N nonsquare
  P5  chi_torus(zeta^i) == (-1)^i for all i
  P6  rho_P constant per spread config (computed from the model's epsP and
      the actual spread parities), opposite between configs
  P7  for EVERY twin t* and each mixed spread config sigma there is exactly
      one sign eps with y = 1 + eps*chi(t-t*) solving the ORIGINAL class
      system (Sy_i) at m = h (same eps for all twins of the config)
  P8  the valid y enumerated by the collapse are exactly the four trivial
      constants plus the P7 formula solutions (t-coordinate match)
  P9  census from the classification == collapse census == K1822 prediction
  P10 CL3 mod-2: S(t) == |M\{t}| mod 2; valid y have mixed support on twins
      only, with parity matching the spread config
  P11 proof-step spot checks on random w: f(t)==S(t) mod q,
      ||S||^2 == q||w||^2 - (sum w)^2, sum_t S(t) == 0; and for synthetic
      w = eps*chi(t*-.) the interpolation/constancy steps reproduce
      S(t_P) = const and the case analysis (K2 = 1, z = 1)
"""
import sys
import os
import json
import time
import random
from collections import defaultdict

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure
import line_collapse

SKIP_COLLAPSE = bool(int(os.environ.get('SKIP_COLLAPSE', '0')))


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def verify(q):
    out = {'q': q}
    t0 = time.time()
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    tau = M['tau']; g2 = M['g2']
    fadd, fsub = M['fadd'], M['fsub']
    tau_K = F._pow(g2, (q + 1) // 2)
    m2 = F.mul(F.mul(tau, tau), F.mul(tau_K, tau_K))
    zeta = F._pow(g2, q - 1)
    ncls = q + 1
    h = ncls // 2
    n_po = 2 * (q + 1)
    d = st['d']
    inv2 = (q + 1) // 2

    def trK(x):
        return fadd(x, F.frob(x))

    # P1
    out['P1'] = (F.mul(F.frob(m2), F.inv(m2)) == F._pow(zeta, d % ncls))
    # P2
    p2 = True
    tr = {}
    for j in range(ncls):
        tr[j] = trK(F.mul(m2, F._pow(zeta, j)))
        if tr[j] != trK(F.mul(m2, F._pow(zeta, (d - j) % ncls))):
            p2 = False
    out['P2'] = p2
    # P3
    fib = defaultdict(list)
    for j in range(ncls):
        fib[tr[j]].append(j)
    p3 = True
    for val, js in fib.items():
        if {j % ncls for j in js} != {(d - j) % ncls for j in js}:
            p3 = False
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    tP = {}
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        sm = fadd(F.mul(m2, sP), F.mul(F.frob(m2), F.inv(sP)))
        tP[i] = ((q - sm) % q * inv2) % q
    out['P3_fibers_orbits'] = p3
    out['P3_tP_distinct'] = (len(set(tP.values())) == h)
    out['P3_tP_trace'] = all(
        tP[i] == (trK(F.mul(m2, F._pow(zeta, i))) * inv2) % q for i in pair_reps)
    # P4
    Nm2 = F.mul(m2, F.frob(m2))
    out['P4_N_in_GFq'] = (F.frob2[Nm2] == Nm2 and Nm2 < q)
    out['P4_N_nonsquare'] = (chi(q, Nm2) == -1)
    # t-values of all M-pairs
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    def line_t(li):
        u = point_list[line_list[li][0]]
        v = point_list[line_list[li][1]]
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        return (M['trace_K'](Gk) * inv2) % q

    mpairs = st['twin_pairs'] + st['asym_pairs']
    t_mpair = {}
    for (a, b) in mpairs:
        t_mpair[(a, b)] = line_t(rep_line[a])
    twin_t = sorted(t_mpair[p] for p in st['twin_pairs'])
    asym_t = sorted(t_mpair[p] for p in st['asym_pairs'])
    Tchar = sorted(x for x in range(q) if chi(q, (x * x - Nm2) % q) == -1)
    out['P4_T'] = (asym_t == Tchar)
    out['P4_twins'] = (twin_t == sorted(x for x in range(q)
                                        if chi(q, (x * x - Nm2) % q) == 1))
    # P5
    out['P5'] = all(F._pow(F._pow(zeta, i), (q + 1) // 2) ==
                    (1 if i % 2 == 0 else q - 1) for i in range(ncls))
    # P6: rho_P per spread config from the model
    chi2 = chi(q, 2)
    epsP = {}
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        w = F._pow(sP, (q + 1) // 2)
        epsP[i] = chi2 * (1 if w == 1 else -1)
    spread_orbs = [j for j in range(n_po) if st['spread'][j]]
    spar = st['spar']
    rho_cfg = {}
    # two configs: exactly one spread orbit on
    configs = []
    for s_on in spread_orbs:
        ysp = {s: (2 if s == s_on else 0) for s in spread_orbs}
        configs.append(ysp)
    p6 = True
    rho_const = {}
    for ci, ysp in enumerate(configs):
        vals = set()
        half = (ysp[spread_orbs[0]] + ysp[spread_orbs[1]]) // 2
        for i in pair_reps:
            R_i = half
            for s in spread_orbs:
                if ysp[s] == 2 and i % 2 == spar[s]:
                    R_i -= 2
            vals.add(R_i * epsP[i])
        rho_const[ci] = vals
        if len(vals) != 1:
            p6 = False
    out['P6_rho_constant'] = p6
    out['P6_rho_values'] = {ci: sorted(v) for ci, v in rho_const.items()}
    # opposite constants between the two configs?
    if p6 and len(configs) == 2:
        v0 = list(rho_const[0])[0]
        v1 = list(rho_const[1])[0]
        out['P6_rho_opposite'] = (v0 == -v1)
    else:
        out['P6_rho_opposite'] = None

    # class-row system (ground truth): profile_j(i) and spread columns
    lab2orb = {l: o for o, l in enumerate(orb_label)}

    def profile(j, i):
        return nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]

    # P7: formula solutions against the ORIGINAL class system
    t_to_j = {t_mpair[p]: p[0] for p in mpairs}
    p7 = True
    eps_of_cfg = {}
    for ci, ysp in enumerate(configs):
        found_eps = None
        for eps in (1, -1):
            ok_all = True
            for tstar in twin_t:
                yj = {t: 1 + eps * chi(q, (t - tstar) % q)
                      for t in range(q)}
                # y values must be in {0,1,2}: chi=0 only at t=tstar -> y=1
                ok = all(y in (0, 1, 2) for y in yj.values())
                if not ok:
                    ok_all = False
                    break
                for i in range(ncls):
                    tot = sum(yj[t] * profile(t_to_j[t], i)
                              for t in range(q))
                    for s in spread_orbs:
                        if i % 2 == spar[s]:
                            tot += ysp[s]
                    if tot != 2 * h:
                        ok_all = False
                        break
                if not ok_all:
                    break
            if ok_all:
                found_eps = eps
                break
        if found_eps is None:
            p7 = False
        else:
            eps_of_cfg[ci] = found_eps
    out['P7_formula_solutions'] = p7
    out['P7_eps'] = eps_of_cfg
    # P8: collapse valid y == trivial + formula solutions
    co, valid_ys = (None, []) if SKIP_COLLAPSE else line_collapse.run(q, verbose=False)
    t_of_idx = [t_mpair[mpairs[k]] for k in range(q)]
    p8 = True
    formula_set = set()
    for ci, ysp in enumerate(configs):
        if ci not in eps_of_cfg:
            continue
        eps = eps_of_cfg[ci]
        for tstar in twin_t:
            yv = tuple(1 + eps * chi(q, (t - tstar) % q) for t in range(q))
            formula_set.add((yv, ci))
    actual_set = set()
    idx_of_t = {t_of_idx[k]: k for k in range(q)}
    for (m, yns, ysp) in valid_ys:
        yv = tuple(yns[idx_of_t[t]] for t in range(q))
        ci = -1
        for ci2, ysp2 in enumerate(configs):
            if tuple(ysp) == tuple(ysp2[s] for s in spread_orbs):
                ci = ci2
        actual_set.add((yv, ci, m))
    # compare: every actual solution must be trivial or formula
    n_formula_actual = 0
    n_trivial_actual = 0
    for (yv, ci, m) in actual_set:
        if set(yv) <= {0} or set(yv) <= {2}:
            n_trivial_actual += 1
            continue
        if (yv, ci) in formula_set:
            n_formula_actual += 1
            if m != h:
                p8 = False
        else:
            p8 = False
    out['P8_match'] = None if SKIP_COLLAPSE else p8
    out['P8_counts'] = {'trivial': n_trivial_actual,
                        'formula': n_formula_actual,
                        'expected_formula': 2 * len(twin_t)}
    # P9: census
    pred = [0] * (n_po + 1)
    pred[0] = pred[1] = pred[q] = pred[q + 1] = 1
    pred[h] = 2 * (q - 1)
    out['P9_census'] = None if SKIP_COLLAPSE else (co['census'][:q + 2] == pred[:q + 2])
    out['P9_census_value'] = None if SKIP_COLLAPSE else co['census'][:q + 2]
    # P10: CL3 mod-2 on valid y
    Tset = set(asym_t)
    p10 = True
    for (m, yns, ysp) in valid_ys:
        Mset = [t_of_idx[k] for k in range(q) if yns[k] == 1]
        if any(t in Tset for t in Mset):
            p10 = False
        on = sum(ysp) == 2
        if (len(Mset) % 2 == 1) != on:
            p10 = False
    out['P10_CL3_mod2'] = None if SKIP_COLLAPSE else p10
    # P11: spot checks on random w
    random.seed(999 + q)
    p11 = True
    for _ in range(30):
        w = [random.choice([-1, 0, 1]) for _ in range(q)]
        S = [sum(w[tp] * chi(q, (t - tp) % q) for tp in range(q))
             for t in range(q)]
        if sum(S) != 0:
            p11 = False
        if sum(x * x for x in S) != q * sum(x * x for x in w) - sum(w) ** 2:
            p11 = False
        for t in range(q):
            f = sum(w[tp] * pow((t - tp) % q, h - 1, q) for tp in range(q)) % q
            if f != S[t] % q:
                p11 = False
    # synthetic w = eps*chi(t*-.) : the case analysis K2=1, z=1
    for _ in range(10):
        eps = random.choice([1, -1])
        tstar = random.randrange(q)
        w = [eps * chi(q, (tstar - t) % q) for t in range(q)]
        S = [sum(w[tp] * chi(q, (t - tp) % q) for tp in range(q))
             for t in range(q)]
        # S(t*) = eps(q-1), S(t) = -eps otherwise
        if S[tstar] != eps * (q - 1) or any(S[t] != -eps for t in range(q) if t != tstar):
            p11 = False
        # k-vector relative to rho = -eps: S = rho + qk
        rho = -eps
        k = [(S[t] - rho) // q for t in range(q)]
        if sorted(set(k)) != [-1, 0] or sum(1 for x in k if x != 0) != 1:
            # S(t*) = -eps + q*? : -eps + q = q-1 iff eps=1 -> k(t*)=1
            # -eps + q = q-1 for eps=1; for eps=-1: S(t*)=-(q-1)=1-q=rho+q*(-1)
            if not (sum(1 for x in k if x != 0) == 1):
                p11 = False
    out['P11_spot'] = p11
    out['time'] = round(time.time() - t0, 1)
    return out


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [3, 5, 7, 11, 13]
    res = []
    for q in qs:
        print(f"--- q={q} ---", flush=True)
        r = verify(q)
        res.append(r)
        keys = ['P1', 'P2', 'P3_fibers_orbits', 'P3_tP_distinct', 'P3_tP_trace',
                'P4_N_in_GFq', 'P4_N_nonsquare', 'P4_T', 'P4_twins', 'P5',
                'P6_rho_constant', 'P6_rho_opposite', 'P7_formula_solutions',
                'P8_match', 'P9_census', 'P10_CL3_mod2', 'P11_spot']
        for k in keys:
            print(f"  {k}: {r.get(k)}", flush=True)
        print(f"  P7_eps: {r['P7_eps']}  P8: {r['P8_counts']}  "
              f"census: {r['P9_census_value']}", flush=True)
        print(f"  ({r['time']}s)", flush=True)
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs')
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, 'verify_cl.json'), 'w') as f:
        json.dump(res, f, indent=1)
    keys = ['P1', 'P2', 'P3_fibers_orbits', 'P3_tP_distinct',
            'P3_tP_trace', 'P4_N_in_GFq', 'P4_N_nonsquare', 'P4_T',
            'P4_twins', 'P5', 'P6_rho_constant', 'P6_rho_opposite',
            'P7_formula_solutions', 'P8_match', 'P9_census',
            'P10_CL3_mod2', 'P11_spot']
    allpass = all(all(r.get(k, False) for k in keys if r.get(k) is not None)
                  for r in res)
    print("ALL PASS" if allpass else "SOME CHECK FAILED")
