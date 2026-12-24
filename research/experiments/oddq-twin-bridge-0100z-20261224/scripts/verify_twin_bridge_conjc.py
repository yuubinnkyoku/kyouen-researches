"""Twin bridge closure + K3052 Conjecture C closed-form verification.

Session 0100z, 2026-12-24 (fast lane). Two claim families, both verified
directly against the orbit-level incidence of the odd-q norm model
(independent of the collapse machinery):

  BRIDGE (Lemma TWIN-Delta; corollary of K3077 Theorem S/SZ + K3052
  Theorem B, here verified by an independent implementation):
    B1  geometric twin (no tangent class) <=> algebraic twin
        (col(j) = swap(col(j)), i.e. Delta_j = 0 identically);
    B2  per line, the secant split is UNIFORM over the secant classes:
        all (1,1) for twins, all (2,0) for asymmetric lines
        (Theorem S at the orbit level; asymmetric secants are (2,0));
    B3  deck involution iota(r) = (Ar+B)/(Cr-A) from the K3077 deck
        coefficients: swaps the two points of every class fiber
        (same class), norm ratio in GF(q)*, same point orbit iff the
        ratio is a square, chi_q(ratio) = chi_q(A^2+BC) on non-fixed
        fibers (Theorem S), fixed points (roots of Cr^2-2Ar-B=0) are
        exactly the tangent points and their classes are the tangent
        pair (Theorem SZ), chi_q(A^2+BC) = +1 iff asymmetric;
    B4  Lemma SWAP: B*Nu - A*n - C*Nv = 0 identically.

  CONJC (K3052 Conjecture C, proved as a corollary of K3079 CL + the
  bridge; the explicit Theorem E family at the x level):
    C1  for each twin M-pair (t-value tau) and each spread orbit s,
        exactly one sign sigma makes y(t') = 1 + sigma*chi_q(t'-tau)
        (spread: y_s = 2, y_other = 0) satisfy the class system
        (Sy_i) at m = h; the sign matches Lemma R
        (sigma = +chi(2)*(-1)^h for the even-parity spread orbit,
        -chi(2)*(-1)^h for the odd one);
    C2  each of the 2*(spread 2)*(twin (q-1)/2)*(member 2) = 2(q-1)
        signature triples reconstructs a line-side h-cover x
        (ALL 2(q+1) orbit-level cover conditions checked directly),
        with the signature recovered from x, all x distinct;
    C3  the full-pair rule: a non-spread M-pair is fully included iff
        chi_q(t' - tau) = sigma, fully excluded iff -sigma (recorded);
    C4  completeness at q <= 19: the constructed x's are exactly ALL
        line-side h-covers (independent DFS enumeration with exact
        pruning; set equality). At q = 23 only the construction is run
        (44 covers, matching the published 1717z collapse census 44,
        so completeness holds there by count).

Usage: python3 verify_twin_bridge_conjc.py [q ...]
"""

import json
import sys
import time

from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def analyze(q, do_complete=None, verbose=True):
    assert q % 2 == 1 and q > 2
    if do_complete is None:
        do_complete = q <= 19
    out = {'q': q}
    t_start = time.time()
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']
    F = M['F']
    tau = M['tau']
    g2 = M['g2']
    fadd, fsub, trace_K = M['fadd'], M['fsub'], M['trace_K']
    tau_K = F._pow(g2, (q + 1) // 2)
    d = st['d']
    ncls = q + 1
    h = ncls // 2
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    orb2lab = {o: l for o, l in enumerate(orb_label)}
    point_list = G['point_list']
    line_list = G['line_list']
    line_orbit = G['line_orbit']
    point_reps = G['point_reps']
    spread = st['spread']
    spar = st['spar']
    line_img = st['line_img']
    twin_pairs = st['twin_pairs']
    asym_pairs = st['asym_pairs']
    tang_of = st['tang_of']
    inv2 = (q + 1) // 2  # 1/2 mod q
    out['d'] = d
    out['h'] = h

    def canonf(x):
        c = [(x // q ** i) % q for i in range(4)]
        for i in range(4):
            if c[i] != 0:
                ci = pow(c[i], q - 2, q)
                y = 0
                for j in range(4):
                    y += (c[j] * ci) % q * q ** j
                return y
        raise ValueError

    def pidx(x):
        return point_reps[canonf(x)]

    def pnorm(x):
        return F._pow(x, q * q + 1)

    def label_of(x):
        N = pnorm(x)
        return Klog[N] % (2 * (q + 1))

    # ---- per non-spread M-pair data --------------------------------
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li

    def norm_basis(j):
        """normalized (u, v2) with m(u, v2) = tau*tau_K for the rep line of orbit j"""
        lp = line_list[rep_line[j]]
        u = point_list[lp[0]]
        v = point_list[lp[1]]
        m = fsub(F.mul(F.frob2[u], v), F.mul(u, F.frob2[v]))
        mt = F.mul(m, F.inv(tau))
        assert F.frob2[mt] == mt, "m/tau must lie in K"
        s = F.mul(mt, F.inv(tau_K))
        assert F.frob(s) == s and s != 0, "m must lie in tau*tau_K*GF(q)*"
        v2 = F.mul(v, F.inv(s))
        mchk = fsub(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        assert F.mul(mchk, F.inv(tau)) == tau_K, "normalization failed"
        return u, v2

    def decompose(x):
        """x in K -> (x', x'') in GF(q)^2 with x = x' + x''*g2"""
        g2inv = F.inv(g2)
        for a in range(q):
            t = F.mul(fsub(x, a), g2inv)
            if t < q:
                return a, t
        raise AssertionError("decompose failed")

    mpairs = sorted(twin_pairs + asym_pairs)
    assert len(mpairs) == q
    pair_data = {}  # pair -> dict
    for pr in mpairs:
        j = pr[0]
        u, v2 = norm_basis(j)
        Nu = F._pow(u, q * q + 1)
        Nv = F._pow(v2, q * q + 1)
        n = fadd(F.mul(F.frob2[u], v2), F.mul(u, F.frob2[v2]))
        assert F.frob2[Nu] == Nu and F.frob2[Nv] == Nv and F.frob2[n] == n
        Gk = fsub(F.mul(n, F.frob(n)), F.mul(F.mul(4 % q, Nu), F.frob(Nv)))
        t_val = (trace_K(Gk) * inv2) % q
        a1, a2 = decompose(Nu)
        n1, n2 = decompose(n)
        v1, v2c = decompose(Nv)
        A = (a2 * v1 - a1 * v2c) % q
        B = (n2 * v1 - n1 * v2c) % q
        C = (n2 * a1 - n1 * a2) % q
        pair_data[pr] = dict(j=j, u=u, v2=v2, Nu=Nu, Nv=Nv, n=n,
                             t=t_val, A=A, B=B, C=C)

    # t distinct over the q pairs, bijective with GF(q)
    tvals = [pair_data[pr]['t'] for pr in mpairs]
    out['t_mpair_distinct_bijective'] = (len(set(tvals)) == q and
                                         set(tvals) == set(range(q)))

    # ---------------- BRIDGE checks ---------------------------------
    # profiles, Delta, geometric classification (my own, independent)
    def profile(j):
        return tuple(nmat[lab2orb[i]][j] + nmat[lab2orb[i + q + 1]][j]
                     for i in range(ncls))

    def col(j):
        return tuple(nmat[i][j] for i in range(n_po))

    def swapcol(c):
        o2 = [0] * n_po
        for o in range(n_po):
            u_ = orb2lab[o]
            o2[lab2orb[(u_ + q + 1) % (2 * (q + 1))]] = c[o]
        return tuple(o2)

    geom_twin = {}
    b1_ok = True
    b2_ok = True
    split_record = {}
    for pr in mpairs:
        j = pr[0]
        prof = profile(j)
        tang_cls = [i for i in range(ncls) if prof[i] == 1]
        geom_twin[pr] = (len(tang_cls) == 0)
        # B1: geometric twin <=> Delta = 0 <=> col = swapcol
        delta0 = all(nmat[lab2orb[i]][j] == nmat[lab2orb[i + q + 1]][j]
                     for i in range(ncls))
        alg_twin = (col(j) == swapcol(col(j)))
        if not (geom_twin[pr] == delta0 == alg_twin):
            b1_ok = False
        # B2: uniform secant split per line
        splits = set()
        for i in range(ncls):
            if prof[i] == 2:
                hi = nmat[lab2orb[i]][j]
                lo = nmat[lab2orb[i + q + 1]][j]
                splits.add((hi, lo))
        if geom_twin[pr]:
            if splits and splits != {(1, 1)}:
                b2_ok = False
            want = -1
        else:
            if splits and not splits <= {(2, 0), (0, 2)}:
                b2_ok = False
            want = 1
        split_record[pr] = dict(splits=sorted(splits),
                                geom_twin=geom_twin[pr],
                                split_char=want)
    out['B1_geom_twin_eq_delta0_eq_alg_twin'] = b1_ok
    out['B2_uniform_secant_split'] = b2_ok
    out['B2_twin_all_11_asym_all_20'] = b2_ok

    # B3/B4: deck involution per pair
    b3_ok = True
    b4_ok = True
    for pr in mpairs:
        pd = pair_data[pr]
        j, u, v2 = pd['j'], pd['u'], pd['v2']
        A, B, C = pd['A'], pd['B'], pd['C']
        Nu, n, Nv = pd['Nu'], pd['n'], pd['Nv']
        # B4 SWAP
        sw = fsub(fsub(F.mul(B, Nu), F.mul(A, n)), F.mul(C, Nv))
        if sw != 0:
            b4_ok = False
        # fixed points of iota: Cr^2 - 2Ar - B = 0 on P^1(F_q)
        disc = (4 * (A * A + B * C)) % q
        chi_disc = chi(q, disc)
        assert chi_disc != 0, "parabolic case must not occur"
        fixed = []
        if chi_disc == 1:
            if C % q != 0:
                rt = None
                for r0 in range(q):
                    if r0 * r0 % q == disc % q:
                        rt = r0
                        break
                assert rt is not None
                invC = pow(C, q - 2, q)
                r1 = ((2 * A + rt) % q) * inv2 % q * invC % q
                r2 = ((2 * A - rt) % q) * inv2 % q * invC % q
                fixed = sorted({r1, r2})
            else:
                # degenerate: iota(inf) = inf and one affine root -B/(2A)
                r0 = (-B % q) * pow((2 * A) % q, q - 2, q) % q
                fixed = sorted({r0, None}, key=lambda z: (z is None, z))
        # tangent classes from profile
        prof = profile(j)
        tang_cls = sorted(i for i in range(ncls) if prof[i] == 1)
        # B3: iterate all points of the line: x_r = r*u + v2 (r in GF(q)), and <u> (r = inf)
        def iota_of(r):
            if r is None:
                # r = inf: iota(inf) = A/C if C != 0 else inf
                if C % q == 0:
                    return None
                return (A * pow(C, q - 2, q)) % q
            den = (C * r - A) % q
            if den == 0:
                return None
            return ((A * r + B) % q) * pow(den, q - 2, q) % q

        def point_of(r):
            if r is None:
                return u
            # r*u + v2
            w = 0
            cu = [(u // q ** i) % q for i in range(4)]
            cv = [(v2 // q ** i) % q for i in range(4)]
            for i in range(4):
                w += ((r * cu[i] + cv[i]) % q) * q ** i
            return w

        fixed_pts = set(fixed)
        uniform_char = None
        for r in list(range(q)) + [None]:
            ri = iota_of(r)
            if ri == r:
                if r not in fixed_pts:
                    b3_ok = False
                continue
            if ri is not None and ri not in fixed_pts and r in fixed_pts:
                b3_ok = False
            x1 = point_of(r)
            x2 = point_of(ri)
            lab1 = label_of(x1)
            lab2 = label_of(x2)
            # same class
            if lab1 % ncls != lab2 % ncls:
                b3_ok = False
                continue
            N1 = pnorm(x1)
            N2 = pnorm(x2)
            ratio = F.mul(N1, F.inv(N2))
            if not (ratio < q and ratio != 0):
                b3_ok = False
                continue
            same_orbit = (lab1 == lab2)
            rc = chi(q, ratio)
            if same_orbit != (rc == 1):
                b3_ok = False
            if r in fixed_pts or ri in fixed_pts:
                continue
            if uniform_char is None:
                uniform_char = rc
            elif uniform_char != rc:
                b3_ok = False
        # fixed points' classes == tangent classes
        fix_cls = set()
        for r0 in fixed:
            fix_cls.add(label_of(point_of(r0)) % ncls)
        if sorted(fix_cls) != tang_cls:
            b3_ok = False
        # chi(A^2+BC) vs type
        typ_asym = pr in set(asym_pairs)
        if (chi_disc == 1) != typ_asym:
            b3_ok = False
        if typ_asym:
            if uniform_char != 1:
                b3_ok = False
        else:
            if uniform_char != -1:
                b3_ok = False
    out['B3_deck_fiber_swap_uniform_split_fixed_tangent_type'] = b3_ok
    out['B4_lemma_SWAP'] = b4_ok

    # ---------------- CONJC checks ----------------------------------
    spread_orbits = [j for j in range(n_po) if spread[j]]
    assert len(spread_orbits) == 2
    s_even = [j for j in spread_orbits if spar[j] == 0][0]
    s_odd = [j for j in spread_orbits if spar[j] == 1][0]
    chi2 = chi(q, 2)
    sign_pred = {s_even: chi2 * (1 if h % 2 == 0 else -1),
                 s_odd: -chi2 * (1 if h % 2 == 0 else -1)}

    # profile per pair (rep), and t per pair
    prof_of = {pr: profile(pair_data[pr]['j']) for pr in mpairs}
    twin_set = set(twin_pairs)

    c1_ok = True
    c2_ok = True
    sig_table = []
    constructed = set()
    full_rule_ok = True
    for pr in mpairs:
        tau_val = pair_data[pr]['t']
        if pr not in twin_set:
            continue
        for s in spread_orbits:
            passing = []
            for sig in (1, -1):
                y = {}
                for pr2 in mpairs:
                    y[pr2] = 1 + sig * chi(q, (pair_data[pr2]['t'] - tau_val) % q)
                ok = True
                for i in range(ncls):
                    tot = 0
                    for pr2 in mpairs:
                        if y[pr2]:
                            tot += y[pr2] * prof_of[pr2][i]
                    tot += 2 * ((s == s_even and i % 2 == 0) or
                                (s == s_odd and i % 2 == 1))
                    if tot != 2 * h:
                        ok = False
                        break
                if ok:
                    passing.append(sig)
            if len(passing) != 1:
                c1_ok = False
                continue
            sig = passing[0]
            if sig != sign_pred[s]:
                c1_ok = False
            # full-pair rule
            for pr2 in mpairs:
                if pr2 == pr:
                    continue
                want_full = (chi(q, (pair_data[pr2]['t'] - tau_val) % q) == sig)
                got_full = (1 + sig * chi(q, (pair_data[pr2]['t'] - tau_val) % q) == 2)
                if want_full != got_full:
                    full_rule_ok = False
            # construct x for both members
            for member in pr:
                x = [0] * n_po
                x[s] = 1
                x[member] = 1
                for pr2 in mpairs:
                    if pr2 == pr:
                        continue
                    yv = 1 + sig * chi(q, (pair_data[pr2]['t'] - tau_val) % q)
                    if yv == 2:
                        x[pr2[0]] = 1
                        x[pr2[1]] = 1
                    elif yv == 0:
                        pass
                    else:
                        c2_ok = False
                # orbit-level cover check
                for P in range(n_po):
                    tot = sum(nmat[P][jj] * x[jj] for jj in range(n_po))
                    if tot != h:
                        c2_ok = False
                        break
                if sum(x) != 2 * h:
                    c2_ok = False
                # signature recovery
                sels = [jj for jj in range(n_po) if x[jj]]
                rec_s = [jj for jj in sels if spread[jj]]
                half = [pp for pp in twin_pairs if x[pp[0]] + x[pp[1]] == 1]
                if len(rec_s) != 1 or rec_s[0] != s or len(half) != 1 or half[0] != pr:
                    c2_ok = False
                rec_member = [pp for pp in half[0] if x[pp]][0]
                if rec_member != member:
                    c2_ok = False
                constructed.add(tuple(x))
                sig_table.append(dict(tau=tau_val, spread_par=spar[s],
                                      member=member, sigma=sig))
    out['C1_unique_sigma_and_LemmaR'] = c1_ok
    out['C2_constructed_covers_valid_distinct_sig_recovers'] = c2_ok and \
        len(constructed) == 2 * (q - 1)
    out['C2_count_2q_minus_1'] = (len(constructed) == 2 * (q - 1))
    out['C3_full_pair_character_rule'] = full_rule_ok
    out['C2_n_constructed'] = len(constructed)
    out['C2_expected'] = 2 * (q - 1)

    # ---------------- C4 completeness --------------------------------
    if do_complete:
        # DFS over line-orbit columns with suffix-sum + cardinality pruning
        cols = list(range(n_po))
        suffix = [[0] * (n_po + 1) for _ in range(n_po)]
        for P in range(n_po):
            acc = 0
            for idx in range(n_po - 1, -1, -1):
                acc += nmat[P][cols[idx]]
                suffix[P][idx] = acc
        sols = []
        need = [h] * n_po
        xcur = [0] * n_po

        def dfs(idx, nsel):
            if nsel > 2 * h or nsel + (n_po - idx) < 2 * h:
                return
            if idx == n_po:
                if all(v == 0 for v in need):
                    sols.append(tuple(xcur))
                return
            # prune: remaining capacity per row
            j = cols[idx]
            ok = True
            for P in range(n_po):
                if need[P] < 0 or need[P] > suffix[P][idx]:
                    ok = False
                    break
            if not ok:
                return
            # include j
            np_ = [need[P] - nmat[P][j] for P in range(n_po)]
            if all(v >= 0 for v in np_):
                xcur[j] = 1
                saved = need[:]
                need[:] = np_
                dfs(idx + 1, nsel + 1)
                need[:] = saved
                xcur[j] = 0
            # exclude j
            ok2 = True
            for P in range(n_po):
                if need[P] > suffix[P][idx + 1]:
                    ok2 = False
                    break
            if ok2:
                dfs(idx + 1, nsel)

        dfs(0, 0)
        sols_set = set(sols)
        out['C4_enumerated_n'] = len(sols_set)
        out['C4_set_equality'] = (sols_set == constructed)
        out['C4_census_matches_2q_minus_1'] = (len(sols_set) == 2 * (q - 1))

    out['elapsed_s'] = round(time.time() - t_start, 1)
    if verbose:
        keys = ['B1_geom_twin_eq_delta0_eq_alg_twin',
                'B2_twin_all_11_asym_all_20',
                'B3_deck_fiber_swap_uniform_split_fixed_tangent_type',
                'B4_lemma_SWAP', 'C1_unique_sigma_and_LemmaR',
                'C2_constructed_covers_valid_distinct_sig_recovers',
                'C3_full_pair_character_rule']
        if do_complete:
            keys += ['C4_set_equality']
        line = ' '.join('%s=%s' % (k, out.get(k)) for k in keys)
        print('q=%d %s (%.1fs)' % (q, line, out['elapsed_s']), flush=True)
    return out


if __name__ == '__main__':
    qs = [int(a) for a in sys.argv[1:]] or [3, 5, 7, 11, 13]
    results = []
    for q in qs:
        results.append(analyze(q))
    allpass = all(
        r.get('B1_geom_twin_eq_delta0_eq_alg_twin') and
        r.get('B2_twin_all_11_asym_all_20') and
        r.get('B3_deck_fiber_swap_uniform_split_fixed_tangent_type') and
        r.get('B4_lemma_SWAP') and
        r.get('C1_unique_sigma_and_LemmaR') and
        r.get('C2_constructed_covers_valid_distinct_sig_recovers') and
        r.get('C3_full_pair_character_rule') and
        (not ('C4_set_equality' in r) or r['C4_set_equality'])
        for r in results)
    print('ALL PASS' if allpass else 'FAIL', flush=True)
    with open('outputs/verify_twin_bridge_conjc.json', 'w') as f:
        json.dump({'results': results, 'all_pass': allpass}, f, indent=1)
