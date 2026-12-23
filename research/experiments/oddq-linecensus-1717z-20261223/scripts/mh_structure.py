"""
Structure of the m = h line-side solutions (CL2 attack).

For each odd prime q, enumerate the valid y of the line-side class
collapse at m = h (via the same class-level y-system as
line_collapse.py), map them to t-space (K3071 Thm 4.1: non-spread
M-pairs biject with GF(q); asymmetric pairs carry the pair values
{t_P}, twins the complement), and analyze the resulting sets

    tau = t of the (unique) mixed twin pair,
    U   = { t' : y(t') = 2 }   (size (q-1)/2, tau not in U),
    spread pattern (y_s0, y_s1) in {(2,0),(0,2)},

against the character-form reduction:
    2 * sum_{t' in U} chi(t_P - t') + chi(t_P - tau) = rho_P  for all P,
    rho_P = R_i / eps_P   (spread (2,0): R_i = 1 - 2[i even]).

Prints per solution: tau, spread, U as a sorted list, and comparison
candidates (residue halves, etc.).
"""
import sys
import json
import time
from collections import Counter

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


def analyze(q, verbose=True):
    out = {'q': q}
    t0 = time.time()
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

    # t per M-pair (same as t_span V1 machinery, orbit-level only)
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

    # t_P, eps_P per pair rep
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

    # rho per pair for each spread pattern
    def rho_of(i, ys0, ys1):
        R = (ys0 + ys1) // 2 - ys0 * (1 - i % 2) - ys1 * (i % 2)
        return R // epsP[i] if R >= 0 else -((-R) // epsP[i])

    # enumerate valid y at m = h via line_collapse.run (keeps solutions)
    res, valid_ys = line_collapse.run(q, verbose=False, enumerate_ys=True)
    mh = [(yns, ysp) for (m, yns, ysp) in valid_ys if m == h]
    out['n_mh_solutions'] = len(mh)
    assert len(mh) == q - 1, (q, len(mh))

    sols = []
    for yns, ysp in mh:
        mixed = [k for k in range(q) if yns[k] == 1]
        assert len(mixed) == 1
        pair = mpairs[mixed[0]]
        assert st['twin'][pair[0]]
        tau = t_mpair[pair]
        assert tau not in tset
        U = sorted(t_mpair[mpairs[k]] for k in range(q) if yns[k] == 2)
        assert len(U) == (q - 1) // 2 and tau not in U
        sols.append({'tau': tau, 'spread': ysp, 'U': U})

    # verify the character-form equation per solution
    ok_char = True
    for s in sols:
        for i in pair_reps:
            lhs = 2 * sum(chi(q, (tP[i] - t2) % q) for t2 in s['U']) \
                + chi(q, (tP[i] - s['tau']) % q)
            if lhs != rho_of(i, *s['spread']):
                ok_char = False
    out['char_form_equation_holds'] = ok_char

    # ---- structural analysis ----
    # 1. combos distinct?
    combos = {(s['tau'], s['spread']) for s in sols}
    out['combos_distinct'] = (len(combos) == q - 1)
    twins = sorted(set(t_mpair.values()) - tset)
    out['all_twin_taus_covered'] = (sorted({s['tau'] for s in sols}) == twins)
    # spread choice per tau
    spread_by_tau = {}
    for s in sols:
        spread_by_tau.setdefault(s['tau'], []).append(s['spread'])
    out['both_spreads_per_tau'] = all(
        sorted(v) == [(0, 2), (2, 0)] for v in spread_by_tau.values())

    # 2. relation of U to residue halves: for each solution, find the
    #    set of centers a with U == {t' != a : chi(t'-a) = 1} or its
    #    complement (chi = -1 side)
    def res_half(a, sign):
        return sorted(t2 for t2 in range(q) if t2 != a and chi(q, (t2 - a) % q) == sign)
    near_miss = []
    for s in sols:
        best = None
        for a in range(q):
            for sign in (1, -1):
                H2 = res_half(a, sign)
                diff = len(set(H2) ^ set(s['U']))
                if best is None or diff < best[0]:
                    best = (diff, a, sign)
        near_miss.append({'tau': s['tau'], 'spread': s['spread'],
                          'best_diff': best[0], 'center': best[1], 'sign': best[2]})
    out['residue_half_best_diffs'] = [x['best_diff'] for x in near_miss]

    if verbose:
        print(f"q={q}: {len(sols)} m=h sols; char-form eq holds: {ok_char}; "
              f"combos distinct: {out['combos_distinct']}; "
              f"both spreads per tau: {out['both_spreads_per_tau']}")
        print(f"  twins (t-values): {twins}")
        print(f"  pair points t_P (by rep class): {[(i, tP[i], epsP[i]) for i in pair_reps]}")
        for s in sols:
            print(f"  tau={s['tau']} spread={s['spread']} U={s['U']}")
        print(f"  residue-half near-miss (diff, center, sign): "
              f"{[(x['best_diff'], x['center'], x['sign']) for x in near_miss]}")
    out['solutions'] = sols
    out['tP'] = {str(i): tP[i] for i in pair_reps}
    out['epsP'] = {str(i): epsP[i] for i in pair_reps}
    out['twins'] = twins
    out['elapsed_s'] = round(time.time() - t0, 1)
    return out


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [3, 5, 7]
    results = []
    for q in qs:
        print(f"--- q={q} ---", flush=True)
        results.append(analyze(q))
        with open('outputs/mh_structure.json', 'w') as f:
            json.dump(results, f, indent=1)
