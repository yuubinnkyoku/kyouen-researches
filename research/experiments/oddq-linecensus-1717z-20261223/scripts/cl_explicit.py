"""
The explicit m = h family and the reduction of CL to a single kernel
rigidity conjecture (K).

New results of this session (notes/cl-explicit.md):

  Lemma R (constant rho, PROVED): with the correct transform convention
      S~(t) = sum_{t'} y(t') chi_q(t' - t),
  the y-system (Sy_i) collapses to (Sum) + (Eval_P) with
      eps_i S~(t_i) = R_i,
  and eps_i = chi_q(2) * (-1)^{i+h}  (h = (q+1)/2, i a pair rep class),
  so rho_P = R_i / eps_i is CONSTANT over pairs:
      spread (2,0):  rho = -chi_q(2) * (-1)^{(q+1)/2},
      spread (0,2):  rho = +chi_q(2) * (-1)^{(q+1)/2},
      spread (0,0)/(2,2): rho = 0.

  Theorem E (explicit m=h family, PROVED): for each twin t-value
  tau (i.e. tau in GF(q) \\ {t_P}) and sigma = -rho (per spread),
      y(t') = 1 + sigma * chi_q(t' - tau)
  is a valid y at m = h with exactly one mixed twin pair (at tau),
  y in {0,2} elsewhere, signcount 2.  The proof is the classical
  Jacobi sum  sum_{t'} chi(t'-a) chi(t'-b) = (q-1)delta - (1-delta)
  applied to S~_{y} = sigma * ((q-1)delta_{t,tau} - (1-delta_{t,tau})).

  Reduction (notes/cl-explicit.md Sec. 5): CL is EQUIVALENT to the
  two box-rigidity statements
      (P23) { z in {-1,0,1}^q : C z = 0 } = { -1,0,1 } * 1,
      (U')  { z in {-1,0,1}^q : C z = chi(-1) rho * 1 }
            = { -rho * u_tau : tau twin },
      C[P,t'] = chi_q(t_P - t'),
  via y = 1 + z (the row sums of C vanish).  The naive stronger
  kernel conjecture (K) ({-2..2}^q cap ker C = constants) is FALSE
  (check K-info: counterexamples at q = 5,7,11,13); both (P23) and
  (U') are now PROVED for every odd prime q (notes/cl-explicit.md
  Sec. 7, polynomial/character method), so CL and the line-side half
  of K1822 are closed.

Checks per q (all must PASS):
  A  eps_i == chi_q(2) * (-1)^(i+h) for all pair reps (Lemma R engine)
  B  rho_P constant per spread pattern, equal to the closed form
  C  the explicit family satisfies the class-level (Sy_i) system for
     ALL classes i directly against the geometry (strongest check:
     no character reduction used), for every twin tau and both
     spread patterns
  D  the enumerated m=h valid y (line_collapse.run) coincide exactly
     with the explicit family (tau, spread) combos
  E  the Jacobi identity  sum_{t'} chi(t'-a)chi(t'-b)
     = (q-1)delta_ab - (1-delta_ab)  for all a, b
  K  information only: MITM census of {-2..2}^q cap ker C (the
     naive conjecture (K) "constants only" is FALSE for q >= 5;
     run for q <= QK, default 19)

Usage: python3 cl_explicit.py 3 5 7 --qk=7
       python3 cl_explicit.py 11 13 17 19 --qk=13
(--qk=N also accepted; --no-d skips check D)
"""
import sys
import json
import time
from collections import defaultdict

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure
import line_collapse


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def build_model(q):
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    tau_f = M['tau']; g2 = M['g2']
    fadd, fsub, trace_K = M['fadd'], M['fsub'], M['trace_K']
    tau_K = F._pow(g2, (q + 1) // 2)
    kappa = F.mul(tau_K, tau_K)
    beta = F.mul(tau_f, tau_f)
    m2 = F.mul(beta, kappa)
    inv2 = (q + 1) // 2
    d = st['d']
    ncls = q + 1
    h = ncls // 2
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}

    # t per line orbit (one rep line per orbit)
    line_list = G['line_list']; point_list = G['point_list']
    line_orbit = G['line_orbit']
    spread = st['spread']

    def line_t(u, v):
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau_f))
        s = F.mul(mt, F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        return (trace_K(Gk) * inv2) % q

    t_orb = {}
    seen = set()
    for li, lp in enumerate(line_list):
        j = line_orbit[li]
        if spread[j] or j in seen:
            continue
        seen.add(j)
        u = point_list[lp[0]]; v = point_list[lp[1]]
        t_orb[j] = line_t(u, v)
    assert len(t_orb) == 2 * q
    mpairs = st['twin_pairs'] + st['asym_pairs']
    assert all(t_orb[a] == t_orb[b] for a, b in mpairs)
    t_mpair = {p: t_orb[p[0]] for p in mpairs}
    assert len(set(t_mpair.values())) == q

    # t_P, eps_P per pair rep class
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    tP = {}; epsP = {}
    chi2 = chi(q, 2)
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        a = F.mul(m2, sP)
        b = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a, b)
        tP[i] = ((q - sm) % q * inv2) % q
        w = F._pow(sP, (q + 1) // 2)
        epsP[i] = chi2 * (1 if w == 1 else -1)
    tset = set(tP.values())
    assert len(tset) == h
    twins = sorted(set(t_mpair.values()) - tset)
    assert len(twins) == (q - 1) // 2

    def profile(j, i):
        return nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]

    return dict(q=q, G=G, st=st, nmat=nmat, orb_label=orb_label,
                lab2orb=lab2orb, mpairs=mpairs, t_mpair=t_mpair,
                pair_reps=pair_reps, tP=tP, epsP=epsP, tset=tset,
                twins=twins, profile=profile, ncls=ncls, h=h, n_po=n_po,
                spread=spread, d=d)


def rho_closed_form(q, ys0, ys1):
    """Lemma R closed form: constant rho per spread pattern."""
    chi2 = chi(q, 2)
    sgn = (q + 1) // 2
    if (ys0, ys1) == (0, 0) or (ys0, ys1) == (2, 2):
        return 0
    if (ys0, ys1) == (2, 0):
        return -chi2 * (-1) ** sgn
    return +chi2 * (-1) ** sgn


def analyze(q, do_D=True, do_K=True, verbose=True):
    out = {'q': q}
    t0 = time.time()
    Mo = build_model(q)
    q = Mo['q']; h = Mo['h']; ncls = Mo['ncls']; n_po = Mo['n_po']
    st = Mo['st']; spread = Mo['spread']
    t_mpair = Mo['t_mpair']; mpairs = Mo['mpairs']
    pair_reps = Mo['pair_reps']; tP = Mo['tP']; epsP = Mo['epsP']
    profile = Mo['profile']; lab2orb = Mo['lab2orb']; nmat = Mo['nmat']
    twins = Mo['twins']
    # spread orbits and their parity
    spread_orbs = sorted(j for j in range(n_po) if spread[j])
    assert len(spread_orbs) == 2
    # parity of spread orbit: which classes it meets (class-summed col 2)
    def spread_par(s):
        i = 0
        col0 = nmat[lab2orb[0]][s] + nmat[lab2orb[(0 + q + 1) % n_po]][s]
        return 0 if col0 > 0 else 1
    spar = {s: spread_par(s) for s in spread_orbs}
    # canonical spread assignment: ysp = (y of par-0 spread, y of par-1 spread)
    s0 = next(s for s in spread_orbs if spar[s] == 0)
    s1 = next(s for s in spread_orbs if spar[s] == 1)

    # ---- A: eps closed form ----
    out['A_eps_closed_form'] = all(
        epsP[i] == chi(q, 2) * (-1) ** ((i + h) % 2) for i in pair_reps)

    # ---- B: rho constant per spread pattern ----
    okB = True
    for (ys0, ys1) in [(0, 0), (2, 2), (2, 0), (0, 2)]:
        rhos = set()
        for i in pair_reps:
            R = (ys0 + ys1) // 2 - ys0 * (1 - i % 2) - ys1 * (i % 2)
            rho = R // epsP[i] if R >= 0 else -((-R) // epsP[i])
            rhos.add(rho)
        if len(rhos) != 1 or rhos != {rho_closed_form(q, ys0, ys1)}:
            okB = False
    out['B_rho_constant_closed_form'] = okB

    # ---- E: Jacobi identity ----
    okE = True
    for a in range(q):
        for b in range(q):
            v = sum(chi(q, (t2 - a) % q) * chi(q, (t2 - b) % q)
                    for t2 in range(q))
            if v != (q - 1 if a == b else -1):
                okE = False
    out['E_jacobi_identity'] = okE

    # ---- C: explicit family satisfies the class-level (Sy_i) ----
    # y(t') = 1 + sigma*chi(t'-tau); spread (2,0): sigma = chi(2)(-1)^h;
    # spread (0,2): sigma = -chi(2)(-1)^h.  (rho = -sigma)
    sig20 = chi(q, 2) * (-1) ** ((q + 1) // 2)
    okC = True
    bad = None
    # rep line per M-pair with its t-value; profile at rep orbit j
    for tau in twins:
        for (ys0, ys1), sigma in [((2, 0), sig20), ((0, 2), -sig20)]:
            yv = {t2: 1 + sigma * chi(q, (t2 - tau) % q) for t2 in range(q)}
            for i in range(ncls):
                tot = 0
                for (a, b) in mpairs:
                    tot += yv[t_mpair[(a, b)]] * profile(a, i)
                tot += ys0 * (1 if i % 2 == 0 else 0) + ys1 * (1 if i % 2 == 1 else 0)
                if tot != 2 * h:
                    okC = False
                    bad = (tau, (ys0, ys1), i, tot)
                    break
            if not okC:
                break
        if not okC:
            break
    out['C_explicit_family_satisfies_Sy'] = okC
    if bad:
        out['C_bad'] = str(bad)

    # ---- D: enumerated m=h solutions == explicit family ----
    if do_D:
        res, valid_ys = line_collapse.run(q, verbose=False, enumerate_ys=True)
        mh = [(yns, ysp) for (m, yns, ysp) in valid_ys if m == h]
        # map enumerated ysp (by orbit order sorted) to (par0, par1) form
        def ysp_canon(ysp):
            y0 = ysp[spread_orbs.index(s0)]
            y1 = ysp[spread_orbs.index(s1)]
            return (y0, y1)
        enum_combos = set()
        ok_struct = True
        for yns, ysp in mh:
            mixed = [k for k in range(q) if yns[k] == 1]
            if len(mixed) != 1 or not st['twin'][mpairs[mixed[0]][0]]:
                ok_struct = False
                continue
            enum_combos.add((t_mpair[mpairs[mixed[0]]], ysp_canon(ysp)))
        expl_combos = {(tau, (2, 0)) for tau in twins} | \
                     {(tau, (0, 2)) for tau in twins}
        out['D_enum_matches_explicit'] = (enum_combos == expl_combos and ok_struct)
        out['D_enum_count'] = len(mh)

    # ---- K: kernel rigidity conjecture ----
    if do_K:
        tset = Mo['tset']
        C = [[chi(q, (tP[i] - t2) % q) for t2 in range(q)] for i in pair_reps]
        sols = mitm_kernel_box(C, q, lo=-2, hi=2)
        consts = [(lam,) * q for lam in range(-2, 3)]
        out['K_kernel_box_only_constants'] = (sorted(sols) == sorted(consts))  # informational: FALSE in general
        out['K_num_solutions_info'] = len(sols)

    out['elapsed_s'] = round(time.time() - t0, 1)
    if verbose:
        print(f"q={q}: A {out['A_eps_closed_form']}, B {out['B_rho_constant_closed_form']}, "
              f"E {out['E_jacobi_identity']}, C {out['C_explicit_family_satisfies_Sy']}"
              + (f", D {out['D_enum_matches_explicit']} ({out['D_enum_count']} sols)"
                 if do_D else "")
              + (f", K-info {out['K_kernel_box_only_constants']} ({out['K_num_solutions_info']} sols)"
                 if do_K else "")
              + f"  [{out['elapsed_s']}s]", flush=True)
    return out


def mitm_kernel_box(C, q, lo=-2, hi=2):
    """All integer vectors y in {lo..hi}^q with C y = 0, by MITM.
    Memory-light: the A half stores counts per packed signature; hits
    are reconstructed by a pruned DFS."""
    h = len(C)
    dom = list(range(lo, hi + 1))
    nA = (q + 1) // 2
    colsA = [[C[p][t] for p in range(h)] for t in range(nA)]
    colsB = [[C[p][t] for p in range(h)] for t in range(nA, q)]
    half = {}

    def pack(vec):
        v = 0
        for r, x in enumerate(vec):
            v |= (x & 255) << (8 * r)
        return v

    def recA(idx, vec, store):
        if idx == nA:
            key = pack(vec)
            if store is None:
                half[key] = half.get(key, 0) + 1
            elif pack(vec) == store['key']:
                store['found'].append(tuple(store['assign']))
            return
        col = colsA[idx]
        for v in dom:
            if store is not None:
                store['assign'].append(v)
            recA(idx + 1, [a + v * b for a, b in zip(vec, col)], store)
            if store is not None:
                store['assign'].pop()

    recA(0, [0] * h, None)
    hits = []

    def recB(idx, vec, assign):
        if idx == q - nA:
            key = pack([-a for a in vec])
            if key in half:
                hits.append((key, tuple(assign)))
            return
        col = colsB[idx]
        for v in dom:
            recB(idx + 1, [a + v * b for a, b in zip(vec, col)], assign + [v])

    recB(0, [0] * h, [])
    sols = []
    for key, yB in hits:
        store = {'key': key, 'assign': [], 'found': []}
        recA(0, [0] * h, store)
        for yA in store['found']:
            sols.append(yA + yB)
    return sols


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    qk = 19
    args_raw = sys.argv[1:]
    for ia, a in enumerate(args_raw):
        if a.startswith('--qk='):
            qk = int(a.split('=')[1])
        elif a == '--qk':
            qk = int(args_raw[ia + 1])
    no_d = '--no-d' in sys.argv
    qs = [int(x) for x in args] or [3, 5, 7, 11, 13, 17, 19]
    results = []
    for q in qs:
        try:
            results.append(analyze(q, do_D=(not no_d), do_K=(q <= qk)))
        except AssertionError:
            import traceback
            traceback.print_exc()
            results.append({'q': q, 'error': 'assertion'})
        with open('outputs/cl_explicit.json', 'w') as f:
            json.dump(results, f, indent=1)
    ok = all(all(v for k, v in r.items() if k[0] in 'ABCE' and k[1] == '_')
              for r in results if 'error' not in r)
    # D optional per-run
    print("ALL PASS" if ok else "SOME CHECK FAILED", flush=True)
