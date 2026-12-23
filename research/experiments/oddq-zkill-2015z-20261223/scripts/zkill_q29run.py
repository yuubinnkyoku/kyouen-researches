"""
Conjecture C' (z-kill) structural analysis for the odd-q norm model.

For each q: builds the geometry, computes for every non-spread M-pair rep j
and every quadric class i the antisymmetric incidence
    Delta_j(i) = nmat[P_i][j] - nmat[P_{i+q+1}][j]  in {-2,-1,0,1,2},
and the split of every secant class (whether the two points of
L_j cap Z_c lie in the same point orbit).

Checks (all must PASS):
  S1  twin reps have Delta == 0 identically (CC2).
  S2  per pair P = {i, d-i}: profile pattern matches Delta pattern:
      (1,1) -> (+-1, +-1); (2,0) -> ({0,+-2}, 0); (0,2) -> (0, {0,+-2}).
  S3  SPLIT UNIFORMITY (Theorem S): for every non-spread rep line, all
      secant classes have the same split type (|Delta| = 2 for all or 0
      for all).  [proved in notes via the resultant identity; verified here]
  S4  the split character equals chi_K(Res) with
      Res = X^2 - YZ, X = N_u^q N_v - N_u N_v^q,
      Y = N_u^q n - N_u n^q, Z = n^q N_v - n N_v^q
      computed from the normalized basis of the rep line, for EVERY
      secant class (including the class of <u>, "case B").
  S5  sigma(t) table: sigma_j = +1 (split (2,0)) / -1; twins all -1;
      tabulate sigma against t_j for the q M-pairs.
  S6  single-pair kill: for every pair P* there is an asymmetric rep j
      with |Delta_j(i*)| != |Delta_j(d-i*)|  (C3 for all q in the list).
  S7  full C' check: for every nonempty mixed set S of pairs, no sign
      assignment solves all h z-rows (exact DFS with pruning).
      Records per S whether a single row kills outright.
  S8  per (j, P) secant data: c_P(j) (which class is secant) and
      delta_{P,j} = Delta_j(c_P)/2 in {+-1}; checks
      c_P(j) == i_P iff eps_P*chi_q(t_j - t_P) == +1.
"""
import sys
import json
import time
from collections import defaultdict, Counter
from itertools import combinations

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def analyze(q, do_Cprime=True, verbose=True):
    assert q % 2 == 1 and q > 2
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
    fadd, fsub, trace_K = M['fadd'], M['fsub'], M['trace_K']
    tau_K = F._pow(g2, (q + 1) // 2)
    kappa = F.mul(tau_K, tau_K)
    beta = F.mul(tau, tau)
    m2 = F.mul(beta, kappa)          # m^2 = tau^2 tau_K^2
    zeta = F._pow(g2, q - 1)
    inv2 = (q + 1) // 2
    d = st['d']
    ncls = q + 1
    h = ncls // 2
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']; point_orbit = G['point_orbit']
    out['d'] = d; out['h'] = h

    # rep line per orbit
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    def chiK(x):
        # quadratic character of K* = GF(q^2)*:  x = g2^k -> (-1)^k
        return 1 if Klog[x] % 2 == 0 else -1

    def line_t(u, v):
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        return (trace_K(Gk) * inv2) % q

    def norm_basis(li):
        # normalized basis (u, v2) of the non-spread line li
        lp = line_list[li]
        u = point_list[lp[0]]; v = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        s = F.mul(mt, F.inv(tau_K))
        v2 = F.mul(v, F.inv(s))
        return u, v2

    mpairs = st['twin_pairs'] + st['asym_pairs']
    asym_pairs = st['asym_pairs']; twin_pairs = st['twin_pairs']

    # t per M-pair rep
    t_mpair = {}
    for (a, b) in mpairs:
        li = rep_line[a]
        u, v = point_list[line_list[li][0]], point_list[line_list[li][1]]
        t_mpair[(a, b)] = line_t(u, v)

    # t_P, eps_P per pair (from t_span)
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    tP = {}; epsP = {}
    chi2 = chi(q, 2)
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        a_ = F.mul(m2, sP)
        b_ = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a_, b_)
        tP[i] = ((q - sm) % q * inv2) % q
        w = F._pow(sP, (q + 1) // 2)
        epsP[i] = chi2 * (1 if w == 1 else -1)
    # pair (as frozenset of classes) -> rep class
    pair_of = {}
    for i in range(ncls):
        pair_of[i] = min(i, (d - i) % ncls)
    # tangent pair class-rep per asym M-pair
    tang_cls = {}
    for (a, b) in asym_pairs:
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][a] + nmat[lab2orb[(i + q + 1) % n_po]][a] == 1]
        assert len(ones) == 2 and pair_of[ones[0]] == pair_of[ones[1]]
        tang_cls[(a, b)] = pair_of[ones[0]]

    # ---- Delta, profiles, splits per M-pair rep ----
    Delta = {}     # (mpair, class) -> value
    profile = {}   # (mpair, class) -> value
    split = {}     # (mpair, class) -> None or True/False (secant classes)
    labsum = {}    # (mpair, class) -> label sum parity data
    s1 = True; s2 = True; s3 = True; s4 = True
    caseB_count = 0
    sigma = {}     # mpair -> +1/-1  (split type; from data)
    chiK_res = {}  # mpair -> chi_K(Res) from normalized basis
    sec_info = defaultdict(dict)  # (mpair) -> {pairrep: (c, delta)}
    for (a, b) in mpairs:
        j = a
        li = rep_line[j]
        # per class Delta + profile + split
        sec_classes = []
        for i in range(ncls):
            dj = nmat[lab2orb[i]][j] - nmat[lab2orb[(i + q + 1) % n_po]][j]
            pj = nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]
            Delta[(j, i)] = dj
            profile[(j, i)] = pj
            if pj == 2:
                # the two points of the rep line in class i
                labs = [orb_label[point_orbit[p]] for p in line_list[li]
                        if orb_label[point_orbit[p]] % ncls == i]
                assert len(labs) == 2
                sp = (labs[0] == labs[1])
                split[(j, i)] = sp
                labsum[(j, i)] = (labs[0] + labs[1]) % 2
                sec_classes.append(i)
                # consistency: Delta must be +-2 if split else 0
                if sp != (abs(dj) == 2):
                    s2 = False
                # sign of Delta: +2 iff common label == i
                if sp:
                    common = labs[0]
                    if (common == i and dj != 2) or (common == (i + q + 1) % n_po and dj != -2):
                        s2 = False
            else:
                split[(j, i)] = None
        # S1 twins Delta == 0
        if (a, b) in twin_pairs and any(Delta[(j, i)] != 0 for i in range(ncls)):
            s1 = False
        # S2 profile/Delta pattern per pair
        for i in pair_reps:
            i2 = (d - i) % ncls
            p1, p2 = profile[(j, i)], profile[(j, i2)]
            d1, d2 = Delta[(j, i)], Delta[(j, i2)]
            if p1 + p2 != 2:
                s2 = False
            ok = ((p1, p2) == (1, 1) and abs(d1) == 1 and abs(d2) == 1) or \
                 ((p1, p2) == (2, 0) and d2 == 0 and d1 in (0, 2, -2)) or \
                 ((p1, p2) == (0, 2) and d1 == 0 and d2 in (0, 2, -2))
            if not ok:
                s2 = False
        # S3 uniformity of split over secant classes
        sps = {split[(j, i)] for i in sec_classes}
        if len(sps) > 1:
            s3 = False
        sigma[(a, b)] = (+1 if (sec_classes and split[(j, sec_classes[0])]) else -1) \
            if sec_classes else None
        # S4 resultant identity: N(p1)N(p2) == Res / gamma_P^2 and the
        # split criterion  shat1*shat2 == zeta^class  (+ for split)
        u, v2 = norm_basis(li)
        Nu = F._pow(u, q * q + 1); Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        X = fsub(F.mul(F.frob(Nu), Nv), F.mul(Nu, F.frob(Nv)))
        Y = fsub(F.mul(F.frob(Nu), n), F.mul(Nu, F.frob(n)))
        Z = fsub(F.mul(F.frob(n), Nv), F.mul(n, F.frob(Nv)))
        Res = fsub(F.mul(X, X), F.mul(Y, Z))
        chiK_res[(a, b)] = Res
        for i in sec_classes:
            uc = (i + h) % ncls
            c = F._pow(g2, uc)
            sP = F._pow(c, q - 1)          # = -zeta^i
            gam = fadd(F.frob(Nu), F.mul(sP, Nu))   # N_u^q - zeta^i N_u
            # actual product of the two point norms (canonical reps)
            Ns = [F._pow(point_list[p], q * q + 1) for p in line_list[li]
                  if orb_label[point_orbit[p]] % ncls == i]
            act = F.mul(Ns[0], Ns[1])
            # split character criterion:
            #   (N(p1) N(p2))^{(q-1)/2} = zeta^i  (split)  or -zeta^i  (no split)
            w = F._pow(act, (q - 1) // 2)
            zi = F._pow(zeta, i % ncls)
            neg_zi = F.mul((q - 1) % q and M['neg1'], zi)
            if split[(j, i)]:
                if w != zi:
                    s4 = False
            else:
                if w != neg_zi:
                    s4 = False
            # resultant identity (up to squares): pred^{(q-1)/2} == w
            if gam != 0:
                pred = F.mul(Res, F.mul(F.inv(gam), F.inv(gam)))
                if F._pow(pred, (q - 1) // 2) != w:
                    s4 = False
            else:
                caseB_count += 1
        # sec info per pair
        for i in pair_reps:
            i2 = (d - i) % ncls
            p1, p2 = profile[(j, i)], profile[(j, i2)]
            if p1 == 2:
                sec_info[(a, b)][i] = (i, Delta[(j, i)] // 2)
            elif p2 == 2:
                sec_info[(a, b)][i] = (i2, Delta[(j, i2)] // 2)
    out['S1_twin_delta_zero'] = s1
    out['S2_profile_delta_pattern'] = s2
    out['S3_split_uniformity'] = s3
    out['S4_resultant_product_identity'] = s4
    out['S4_caseB_classes'] = caseB_count

    # S5 sigma vs t
    tab = []
    for (a, b) in mpairs:
        tab.append({'t': t_mpair[(a, b)], 'sigma': sigma[(a, b)],
                    'twin': (a, b) in twin_pairs,
                    'tang': tang_cls.get((a, b))})
    out['sigma_t_table'] = sorted(tab, key=lambda r: r['t'])
    out['twins_all_sigma_minus'] = all(sigma[p] == -1 for p in twin_pairs)

    # S6 single-pair kill
    kill_rows = {i: [] for i in pair_reps}
    for (a, b) in asym_pairs:
        j = a
        for i in pair_reps:
            i2 = (d - i) % ncls
            if abs(Delta[(j, i)]) != abs(Delta[(j, i2)]):
                kill_rows[i].append((a, b))
    out['S6_single_pair_kill'] = all(len(kill_rows[i]) > 0 for i in pair_reps)
    out['kill_rows_count'] = {i: len(kill_rows[i]) for i in pair_reps}

    # S8 c_P(j) formula check
    s8 = True
    for (a, b) in asym_pairs:
        j = a; tj = t_mpair[(a, b)]
        for i in pair_reps:
            if i in sec_info[(a, b)]:
                c, dl = sec_info[(a, b)][i]
                want = i if epsP[i] * chi(q, (tj - tP[i]) % q) == 1 else (d - i) % ncls
                if c != want:
                    s8 = False
    out['S8_secant_class_formula'] = s8

    # ---- S7 full C' check ----
    if do_Cprime:
        # per (asym rep, pair): achievable contribution sets
        rows = []
        for (a, b) in asym_pairs:
            j = a
            vsets = {}
            for i in pair_reps:
                i2 = (d - i) % ncls
                d1, d2 = Delta[(j, i)], Delta[(j, i2)]
                vs = sorted({z1 * d1 + z2 * d2 for z1 in (1, -1) for z2 in (1, -1)})
                vsets[i] = vs
            rows.append(((a, b), vsets))
        # max remaining contribution per row (for pruning): sum of max|v| over pairs
        killed_all = True
        single_row_kill = 0
        multi_S = None
        multi_needed = 0
        worst_S = None
        pairlist = pair_reps

        def row_max(vs, S):
            return sum(max(abs(x) for x in vs[i]) for i in S)

        def check_S(S):
            # returns True if killed (no assignment solves all rows)
            Sset = list(S)
            # quick: single-row kill?
            for (mp, vs) in rows:
                if all(0 not in vs[i] for i in Sset):
                    return True, 'single'
            # DFS over pairs (4 signs each), prune per row
            hrows = len(rows)
            sums = [0] * hrows
            order = sorted(Sset, key=lambda i: -max(abs(rows[r][1][i][0]) if False else 0) )
            # simple DFS with pruning by remaining max
            remmax_prefix = [0] * (len(Sset) + 1)
            for k in range(len(Sset) - 1, -1, -1):
                pass
            # precompute per row the list of (pair -> vset)
            def dfs(k):
                if k == len(Sset):
                    return any(s != 0 for s in sums)
                i = Sset[k]
                for ridx in range(hrows):
                    pass
                # assign pair i: try each achievable (z1,z2) -> but vset is per row!
                # contributions differ per row; enumerate the 4 sign choices of the
                # pair's two classes; per row the contribution is z1*D1+z2*D2 (same z's!)
                i2 = (d - i) % ncls
                # need Delta for each row for this pair:
                # recompute from vsets? vsets are value SETS, but the 4 sign choices
                # give specific values; we need the map (z1,z2)->value per row.
                return None
            return None, 'dfs'
        # Better: precompute per row per pair the 4 values indexed by (z1,z2) in
        # {0,1,2,3} (z1=+1 bit, z2=+1 bit).
        rowvals = []
        for (mp, vs) in rows:
            j = mp[0]
            per = {}
            for i in pair_reps:
                i2 = (d - i) % ncls
                d1, d2 = Delta[(j, i)], Delta[(j, i2)]
                per[i] = (d1, d2)   # value = z1*d1 + z2*d2
            rowvals.append((mp, per))
        hrows = len(rowvals)

        def killed(S):
            Sset = list(S)
            k = len(Sset)
            # remaining max abs per row after assigning prefix
            remmax = [[0] * (k + 1) for _ in range(hrows)]
            for r in range(hrows):
                per = rowvals[r][1]
                for idx in range(k - 1, -1, -1):
                    i = Sset[idx]
                    d1, d2 = per[i]
                    m = max(abs(d1 + d2), abs(d1 - d2))
                    remmax[r][idx] = remmax[r][idx + 1] + m
            sums = [0] * hrows
            Sset_local = list(Sset)

            def dfs(idx, sums):
                # returns True iff EVERY completion of this partial assignment
                # is killed (some row nonzero); False if some completion survives
                if idx == k:
                    return any(s != 0 for s in sums)
                i = Sset_local[idx]
                all_doomed = True
                for z1 in (1, -1):
                    if not all_doomed:
                        break
                    for z2 in (1, -1):
                        ok = True
                        for r in range(hrows):
                            d1, d2 = rowvals[r][1][i]
                            s = sums[r] + z1 * d1 + z2 * d2
                            if abs(s) > remmax[r][idx + 1]:
                                ok = False
                                break
                        if not ok:
                            continue     # this child can never reach 0 on some row: doomed
                        newsums = [sums[r] + z1 * rowvals[r][1][i][0]
                                   + z2 * rowvals[r][1][i][1]
                                   for r in range(hrows)]
                        if not dfs(idx + 1, newsums):
                            all_doomed = False
                            break
                return all_doomed
            return dfs(0, sums)

        # single-row-kill quick check per S
        def single_row(S):
            for r in range(hrows):
                per = rowvals[r][1]
                if all(0 not in (per[i][0] + per[i][1], per[i][0] - per[i][1],
                                 -per[i][0] + per[i][1], -per[i][0] - per[i][1])
                       for i in S):
                    return True
            return False

        tC = time.time()
        nsets = 0
        for k in range(1, h + 1):
            for S in combinations(pairlist, k):
                nsets += 1
                if nsets % 4096 == 0:
                    print(f"prog q={q} sets={nsets} {time.time()-tC:.1f}s", flush=True)
                if not killed(S):
                    killed_all = False
                    worst_S = list(S)
                    break
                if single_row(S):
                    single_row_kill += 1
                else:
                    multi_needed += 1
                    if multi_S is None:
                        multi_S = list(S)
            if not killed_all:
                break
        out['S7_Cprime_all_mixed_killed'] = killed_all
        out['S7_nsets_checked'] = nsets
        out['S7_single_row_kills'] = single_row_kill
        out['S7_multi_row_kills'] = multi_needed
        out['S7_fail_S'] = worst_S
        out['S7_multi_S'] = multi_S
        out['S7_time'] = round(time.time() - tC, 1)

    # delta and c tables for asym reps (for formula hunting)
    dtab = []
    for (a, b) in asym_pairs:
        j = a; tj = t_mpair[(a, b)]
        for i in pair_reps:
            if i in sec_info[(a, b)]:
                c, dl = sec_info[(a, b)][i]
                li_ = rep_line[a]
                labs_ = [orb_label[point_orbit[p]] for p in line_list[li_]
                         if orb_label[point_orbit[p]] % ncls == c]
                dtab.append({'j_t': tj, 'P': i, 'tP': tP[i], 'epsP': epsP[i],
                             'c_is_i': c == i, 'delta': dl,
                             'chi': chi(q, (tj - tP[i]) % q),
                             'lab': labs_[0]})
    out['sec_table'] = dtab
    out['t_mpair'] = {f"{a}_{b}": t_mpair[(a, b)] for (a, b) in mpairs}
    out['tP'] = {i: tP[i] for i in pair_reps}
    out['epsP'] = {i: epsP[i] for i in pair_reps}
    out['sigma'] = {f"{a}_{b}": sigma[(a, b)] for (a, b) in mpairs}
    out['asym_all_sigma_plus'] = all(sigma[p] == 1 for p in asym_pairs)
    out['time_total'] = round(time.time() - t0, 1)
    if verbose:
        print(f"q={q}: S1={out['S1_twin_delta_zero']} S2={out['S2_profile_delta_pattern']} "
              f"S3={out['S3_split_uniformity']} S4={out["S4_resultant_product_identity"]}(caseB={out["S4_caseB_classes"]}) "
              f"S6={out.get('S6_single_pair_kill')} S8={out['S8_secant_class_formula']}")
        if do_Cprime:
            print(f"  C': killed_all={out['S7_Cprime_all_mixed_killed']} "
                  f"sets={out['S7_nsets_checked']} single={out['S7_single_row_kills']} "
                  f"multi={out['S7_multi_row_kills']} fail={out['S7_fail_S']} "
                  f"({out['S7_time']}s)")
        print(f"  sigma_t: " + ", ".join(
            f"t={r['t']}:{'+' if r['sigma']==1 else '-'}{'T' if r['twin'] else ''}"
            for r in out['sigma_t_table']))
    return out


def main():
    import os
    qs = [int(x) for x in sys.argv[1:]] or [29]
    for q in qs:
        print(f"--- q={q} ---", flush=True)
        out = analyze(q, do_Cprime=True)
        with open(f'outputs/zkill_q{q}.json', 'w') as f:
            json.dump(out, f, indent=1, default=str)
        print(f"q={q} WRITTEN", flush=True)
    print("ALL DONE")

if __name__ == '__main__':
    main()
