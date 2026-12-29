#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
caps-d1-tier-20261229 verifier (candidate K8090, fast lane).

d=1 class universal positioning kit:
  (1) class-1 chain closed form (floor-free, |D|=1)  [K8051 Th.B regression]
  (2) Theorem D1-gap: Phi(1)-Phi(2) = 2C(N-1,t-1)+(t-1)C(N-1,t-2)-2 >= 28
      (equality iff (q,w)=(4,3))  -> SPINE-complete (K8087) extended to d=1
  (3) Corollary TOP-2: global 1st/2nd = d=1 champion/runner-up (unique),
      B1(t-2)-Phi(2) = C(N-1,t-1)+(t-2)C(N-1,t-2)-3 >= 12 (equality iff (4,3))
  (4) Corollary THIRD: global 3rd = B1(t-3) for t>=4, = Phi(2) for t=3,
      B1(t-3)-Phi(2) = (t-3)C(N-1,t-2)-4 (>=17 for t>=4, =-4 for t=3)
  (5) intrusion counts n_d = #{x in [0,t-1] : B1(x) > Phi(d)}
      = #{j in [0,t-1] : j*s < Phi(1)-Phi(d)}, s = C(N,t-1)+1 (nested, explicit)
  (6) Theorem T1-tier: max{B < Phi(2)} over ALL classes
      = max{B1(t-1-n_2), A}, A = d>=2 second (K8052 Th.E);
      winner criterion: B1-side wins iff rho < gap2,
      rho = n_2*s - G(1) in [0,s), gap2 = Phi(2)-A.

Engine convention (K8069/K8086, identical):
  raw_S(p,q) = sum_{r in D}[2C(k-r,t) + r*C(k-r,t-1) - 2h] + sum(D),
  k = sum(p), D = rows with r <= t-1, h = #{r = t}, B = floor(raw_S/|D|).
  Phi(d) = 2C(N-d+1,t) + (t-1)C(N-d+1,t-1) - 2(w-d) + (t-1), N = t(w-1), t = q-1.

All gates are fail-closed: any mismatch sets all_pass = False and the
script exits nonzero.
"""

import itertools
import json
import sys

from math import comb

OUT_PATH = "output/d1_tier_verification.json"

# ---------------------------------------------------------------- engine


def raw_S(profile, t):
    k = sum(profile)
    D = [r for r in profile if r <= t - 1]
    if not D:
        return None
    h = sum(1 for r in profile if r == t)
    tot = sum(2 * comb(k - r, t) + r * comb(k - r, t - 1) - 2 * h for r in D)
    return tot + sum(D)


def B(profile, t):
    s = raw_S(profile, t)
    if s is None:
        return None
    d = sum(1 for r in profile if r <= t - 1)
    return s // d


def N_of(t, w):
    return t * (w - 1)


def Phi(d, t, w):
    N = N_of(t, w)
    return (2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1)
            - 2 * (w - d) + (t - 1))


def B1(x, t, w):
    """d=1 chain closed form: profile (x, t^{w-1}), |D|=1, no floor."""
    N = N_of(t, w)
    return 2 * comb(N, t) + x * comb(N, t - 1) - 2 * (w - 1) + x


def G_closed(d, t, w):
    """K8087 gap closed form G(d) = Phi(d)-Phi(d+1) (valid d<=w)."""
    N = N_of(t, w)
    return 2 * comb(N - d, t - 1) + (t - 1) * comb(N - d, t - 2) - 2


def step_s(t, w):
    N = N_of(t, w)
    return comb(N, t - 1) + 1


def A_profile(t, w):
    """d>=2 second (K8052 Th.E): row values (t-2, t-1, t^{w-2})."""
    return (t - 2, t - 1) + (t,) * (w - 2)


def enumerate_profiles(t, w):
    for p in itertools.combinations_with_replacement(range(t + 1), w):
        if all(r == t for r in p):
            continue  # d = 0 excluded (B undefined)
        yield p


def n2_of(t, w):
    """#{x in [0,t-1] : B1(x) > Phi(2)} via j-form (exact, no tie assumed)."""
    s = step_s(t, w)
    R = Phi(1, t, w) - Phi(2, t, w)
    return sum(1 for j in range(t) if j * s < R)


# ---------------------------------------------------------------- gates

gates = {}


def gate(name, ok, detail=None):
    gates[name] = {"pass": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + name + ("" if detail is None else " :: " + str(detail)))
    return ok


def main():
    all_ok = True
    report = {}

    # ---- E1: class-1 chain identity + strict increase + step
    bad = 0
    checked = 0
    for q in range(4, 15):
        t = q - 1
        for w in range(3, 13):
            prev = None
            for x in range(t):
                p = (x,) + (t,) * (w - 1)
                eng = B(p, t)
                cf = B1(x, t, w)
                checked += 1
                if eng != cf:
                    bad += 1
                if prev is not None and not (cf > prev and cf - prev == step_s(t, w)):
                    bad += 1
                prev = cf
    all_ok &= gate("E1_chain_identity", bad == 0,
                   {"points": checked, "bad": bad})
    report["E1"] = {"points": checked, "bad": bad}

    # ---- E2: Phi(1) == B1(t-1) == engine max over d=1 class
    bad = 0
    checked = 0
    for q in range(4, 15):
        t = q - 1
        for w in range(3, 13):
            vals = [B((x,) + (t,) * (w - 1), t) for x in range(t)]
            checked += 1
            if max(vals) != Phi(1, t, w) or vals[-1] != Phi(1, t, w):
                bad += 1
    all_ok &= gate("E2_phi1_champion", bad == 0,
                   {"races": checked, "bad": bad})
    report["E2"] = {"races": checked, "bad": bad}

    # ---- E3: gap closed form at d=1 + sharp min 28 at (3,3)
    bad = 0
    checked = 0
    gmin = None
    gmin_at = []
    for t in range(3, 17):
        for w in range(3, 15):
            g = Phi(1, t, w) - Phi(2, t, w)
            cf = G_closed(1, t, w)
            checked += 1
            if g != cf:
                bad += 1
            if gmin is None or g < gmin:
                gmin = g
                gmin_at = [(t, w)]
            elif g == gmin:
                gmin_at.append((t, w))
    ok = (bad == 0) and gmin == 28 and gmin_at == [(3, 3)]
    all_ok &= gate("E3_d1_gap_closed_form", ok,
                   {"points": checked, "bad": bad, "min": gmin, "min_at": gmin_at})
    report["E3"] = {"points": checked, "bad": bad, "min": gmin, "min_at": gmin_at}

    # ---- E4: full enumeration, global top-3 (q=4..9, w=3..6)
    bad = 0
    checked = 0
    rows = []
    for q in range(4, 10):
        t = q - 1
        for w in range(3, 7):
            vals = []
            for p in enumerate_profiles(t, w):
                vals.append((B(p, t), p))
            vals.sort(key=lambda z: (-z[0], z[1]))
            top1 = vals[0][0]
            top2 = vals[1][0]
            top3 = vals[2][0]
            # uniqueness of ranks 1..3
            uniq = (vals[0][0] > vals[1][0] > vals[2][0] > vals[3][0])
            e1 = top1 == B1(t - 1, t, w) and vals[0][1] == (t - 1,) + (t,) * (w - 1)
            e2 = top2 == B1(t - 2, t, w) and vals[1][1] == (t - 2,) + (t,) * (w - 1)
            if t >= 4:
                e3 = top3 == B1(t - 3, t, w) and vals[2][1] == (t - 3,) + (t,) * (w - 1)
            else:
                e3 = top3 == Phi(2, t, w) and vals[2][1] == (t - 1, t - 1) + (t,) * (w - 2)
            checked += 1
            if not (uniq and e1 and e2 and e3):
                bad += 1
                rows.append({"q": q, "w": w, "top": [top1, top2, top3]})
    all_ok &= gate("E4_global_top3_enumeration", bad == 0,
                   {"races": checked, "bad": bad, "fail_rows": rows[:5]})
    report["E4"] = {"races": checked, "bad": bad}

    # ---- E5: H and J identities + sharp bounds
    badH = badJ = 0
    hmin = None
    hmin_at = []
    jmin_t4 = None
    jmin_at = []
    checked = 0
    for t in range(3, 17):
        for w in range(3, 15):
            N = N_of(t, w)
            H = B1(t - 2, t, w) - Phi(2, t, w)
            Hcf = comb(N - 1, t - 1) + (t - 2) * comb(N - 1, t - 2) - 3
            J = B1(t - 3, t, w) - Phi(2, t, w)
            Jcf = (t - 3) * comb(N - 1, t - 2) - 4
            checked += 1
            if H != Hcf:
                badH += 1
            if J != Jcf:
                badJ += 1
            if hmin is None or H < hmin:
                hmin = H
                hmin_at = [(t, w)]
            elif H == hmin:
                hmin_at.append((t, w))
            if t >= 4:
                if jmin_t4 is None or J < jmin_t4:
                    jmin_t4 = J
                    jmin_at = [(t, w)]
                elif J == jmin_t4:
                    jmin_at.append((t, w))
    okH = (badH == 0) and hmin == 12 and hmin_at == [(3, 3)]
    okJ = (badJ == 0) and jmin_t4 == 17 and jmin_at == [(4, 3)]
    # J at t=3 must be exactly -4 everywhere
    j3ok = all(B1(0, 3, w) - Phi(2, 3, w) == -4 for w in range(3, 15))
    all_ok &= gate("E5_top2_top3_margins", okH and okJ and j3ok,
                   {"points": checked, "badH": badH, "badJ": badJ,
                    "H_min": hmin, "H_min_at": hmin_at,
                    "J_min_t>=4": jmin_t4, "J_min_at": jmin_at, "J_t3_all_-4": j3ok})
    report["E5"] = {"points": checked, "badH": badH, "badJ": badJ,
                    "H_min": hmin, "H_min_at": hmin_at,
                    "J_min_t>=4": jmin_t4, "J_min_at": jmin_at}

    # ---- E6: intrusion counts n_d (j-form == direct), nesting, n_2 law
    bad = 0
    checked = 0
    tie = 0
    n2law_bad = 0
    for q in range(4, 17):
        t = q - 1
        for w in range(3, 13):
            s = step_s(t, w)
            prev = None
            for d in range(2, min(w, 8) + 1):
                direct = sum(1 for x in range(t) if B1(x, t, w) > Phi(d, t, w))
                jform = sum(1 for j in range(t)
                            if j * s < Phi(1, t, w) - Phi(d, t, w))
                tie += sum(1 for x in range(t) if B1(x, t, w) == Phi(d, t, w))
                checked += 1
                if direct != jform:
                    bad += 1
                # n_d is NON-DECREASING in d (Phi(d) decreases => the
                # above-set grows): n_2 <= n_3 <= ...
                if prev is not None and jform < prev:
                    bad += 1
                prev = jform
            n2 = n2_of(t, w)
            # n_2 >= 2 always; n_2 == 2 iff t == 3; n_2 >= 3 iff t >= 4
            if n2 < 2 or (t == 3 and n2 != 2) or (t >= 4 and n2 < 3):
                n2law_bad += 1
    all_ok &= gate("E6_intrusion_counts", bad == 0 and tie == 0 and n2law_bad == 0,
                   {"points": checked, "bad": bad, "ties": tie, "n2_law_bad": n2law_bad})
    report["E6"] = {"points": checked, "bad": bad, "ties": tie, "n2_law_bad": n2law_bad}

    # ---- E7: full spine Phi(1)>...>Phi(w), gap chain strict decrease, regimes
    bad = 0
    checked = 0
    for t in range(3, 17):
        for w in range(3, 15):
            phis = [Phi(d, t, w) for d in range(1, w + 1)]
            if not all(a > b for a, b in zip(phis, phis[1:])):
                bad += 1
            gs = [G_closed(d, t, w) for d in range(1, w + 1)]
            if not all(a > b for a, b in zip(gs, gs[1:])):
                bad += 1
            # gap identities Phi(d)-Phi(d+1) == closed form for d=1..w
            for d in range(1, w + 1):
                checked += 1
                if Phi(d, t, w) - Phi(d + 1, t, w) != G_closed(d, t, w):
                    bad += 1
            # regime minima (K8087 for d>=2 + new d=1)
            if G_closed(1, t, w) < 28 or G_closed(2, t, w) < 18:
                bad += 1
            for d in range(3, w):
                if G_closed(d, t, w) < 40:
                    bad += 1
            if G_closed(w, t, w) < 10:
                bad += 1
    all_ok &= gate("E7_spine_gap_chain", bad == 0,
                   {"gap_identity_points": checked, "bad": bad})
    report["E7"] = {"gap_identity_points": checked, "bad": bad}

    # ---- E8: regressions (K8051 crit / K8051 rank / K8053 Q4 top-6 / K8052 E)
    bad_crit = 0
    pts = 0
    for q in range(4, 15):
        t = q - 1
        for w in range(3, 13):
            N = N_of(t, w)
            for x in range(t):
                pts += 1
                crit = B1(x, t, w) - Phi(2, t, w)
                crit_cf = (x - q + 4) * comb(N - 1, t - 1) + x * comb(N - 1, t - 2) + x - q
                if crit != crit_cf:
                    bad_crit += 1
    all_ok &= gate("E8a_K8051_crit_regression", bad_crit == 0,
                   {"points": pts, "bad": bad_crit})
    report["E8a"] = {"points": pts, "bad": bad_crit}

    # K8051 rank of d2champ == 1 + n_2 (full enumeration)
    bad_rank = 0
    races = 0
    for q in range(4, 10):
        t = q - 1
        for w in range(3, 7):
            vals = sorted((B(p, t) for p in enumerate_profiles(t, w)), reverse=True)
            phi2 = Phi(2, t, w)
            rank = sum(1 for v in vals if v > phi2) + 1
            races += 1
            if rank != 1 + n2_of(t, w):
                bad_rank += 1
    all_ok &= gate("E8b_K8051_rank_regression", bad_rank == 0,
                   {"races": races, "bad": bad_rank})
    report["E8b"] = {"races": races, "bad": bad_rank}

    # K8053 Q4: q=4 top-6 order (finite regression, w=3..6 full enumeration)
    bad_q4 = 0
    w_q4 = 0
    for w in range(3, 7):
        t = 3
        vals = []
        for p in enumerate_profiles(t, w):
            vals.append((B(p, t), p))
        vals.sort(key=lambda z: (-z[0], z[1]))
        expect = [
            (2,) + (3,) * (w - 1),
            (1,) + (3,) * (w - 1),
            (2, 2) + (3,) * (w - 2),
            (0,) + (3,) * (w - 1),
            (1, 2) + (3,) * (w - 2),
            (2, 2, 2) + (3,) * (w - 3),
        ]
        w_q4 += 1
        for i, prof in enumerate(expect):
            if vals[i][1] != prof:
                bad_q4 += 1
        if not all(vals[i][0] > vals[i + 1][0] for i in range(5)):
            bad_q4 += 1
    all_ok &= gate("E8c_K8053_q4_top6_regression", bad_q4 == 0,
                   {"races": w_q4, "bad": bad_q4})
    report["E8c"] = {"races": w_q4, "bad": bad_q4}

    # K8052 Th.E: A closed form regression
    bad_A = 0
    ptsA = 0
    for q in range(4, 15):
        t = q - 1
        for w in range(3, 13):
            N = N_of(t, w)
            a_eng = B(A_profile(t, w), t)
            a_cf = Phi(3, t, w) + (comb(N - 2, t - 1) + (t - 2) * comb(N - 2, t - 2) - 5) // 2
            ptsA += 1
            if a_eng != a_cf:
                bad_A += 1
    all_ok &= gate("E8d_K8052_A_regression", bad_A == 0,
                   {"points": ptsA, "bad": bad_A})
    report["E8d"] = {"points": ptsA, "bad": bad_A}

    # ---- E9: T1-tier (below-Phi(2) over ALL classes) = max{B1(t-1-n2), A}
    #          + winner criterion rho < gap2 + finite winner map
    bad_tier = 0
    bad_crit = 0
    ptsT = 0
    winner_map = {}
    for q in range(4, 17):
        t = q - 1
        for w in range(3, 13):
            s = step_s(t, w)
            g1 = G_closed(1, t, w)
            n2 = n2_of(t, w)
            rho = n2 * s - g1
            a_val = B(A_profile(t, w), t)
            gap2 = Phi(2, t, w) - a_val
            ptsT += 1
            if not (0 <= rho < s):
                bad_tier += 1
            b1_side = B1(t - 1 - n2, t, w)
            if not ((b1_side > a_val) == (rho < gap2)):
                bad_crit += 1
            key = "B1" if b1_side > a_val else ("A" if a_val > b1_side else "TIE")
            winner_map.setdefault(w, {}).setdefault(key, 0)
            winner_map[w][key] += 1
    # full-enumeration tier check for small races
    bad_enum = 0
    racesE = 0
    for q in range(4, 10):
        t = q - 1
        for w in range(3, 7):
            phi2 = Phi(2, t, w)
            below = [B(p, t) for p in enumerate_profiles(t, w) if B(p, t) < phi2]
            tier_eng = max(below)
            n2 = n2_of(t, w)
            tier_cf = max(B1(t - 1 - n2, t, w), B(A_profile(t, w), t))
            racesE += 1
            if tier_eng != tier_cf:
                bad_enum += 1
    all_ok &= gate("E9_t1_tier", bad_tier == 0 and bad_crit == 0 and bad_enum == 0,
                   {"points": ptsT, "bad_rho_range": bad_tier, "bad_criterion": bad_crit,
                    "enum_races": racesE, "bad_enum": bad_enum,
                    "winner_map_by_w": winner_map})
    report["E9"] = {"points": ptsT, "bad_rho_range": bad_tier,
                    "bad_criterion": bad_crit, "enum_races": racesE,
                    "bad_enum": bad_enum, "winner_map_by_w": winner_map}

    # n_2 growth table (finite data, w=3 focus + wide grid)
    n2_table_w3 = {}
    for q in range(4, 41):
        t = q - 1
        n2_table_w3[q] = n2_of(t, 3)
    report["n2_table_w3"] = n2_table_w3

    # ---- E10: wide T1 winner scan + n_3 > n_2 law (finite, wide grid)
    bad_n3 = 0
    ptsW = 0
    winners = {"B1": 0, "A": 0, "TIE": 0}
    rho_gap_min = None
    for q in range(4, 81):
        t = q - 1
        for w in range(3, 16):
            s = step_s(t, w)
            g1 = G_closed(1, t, w)
            n2 = n2_of(t, w)
            rho = n2 * s - g1
            a_val = B(A_profile(t, w), t)
            gap2 = Phi(2, t, w) - a_val
            b1_side = B1(t - 1 - n2, t, w)
            key = "B1" if b1_side > a_val else ("A" if a_val > b1_side else "TIE")
            winners[key] += 1
            ptsW += 1
            rg = gap2 - rho
            if rho_gap_min is None or rg < rho_gap_min:
                rho_gap_min = rg
            # n_3 > n_2 (d=1-below-Phi(2) top entry is above Phi(3))
            n3 = sum(1 for j in range(t) if j * s < Phi(1, t, w) - Phi(3, t, w))
            if w >= 3 and n3 <= n2:
                bad_n3 += 1
    all_ok &= gate("E10_t1_wide_winner_scan", bad_n3 == 0 and winners["A"] == 0 and winners["TIE"] == 0,
                   {"points": ptsW, "winners": winners,
                    "n3_gt_n2_bad": bad_n3,
                    "min_gap2_minus_rho": rho_gap_min})
    report["E10"] = {"points": ptsW, "winners": winners,
                     "n3_gt_n2_bad": bad_n3,
                     "min_gap2_minus_rho": rho_gap_min}

    # ---- E11: Lemma W (gap2 >= s, equality iff (t,w)=(3,3)) + T1 closure
    #   gap2 = Phi(2)-A = (3a + t*b + 1 + eps)/2,  a=C(N-2,t-1), b=C(N-2,t-2),
    #   eps = (a+(t-2)b-5) mod 2;  s = C(N,t-1)+1 = a+2b+c+1, c=C(N-2,t-3).
    #   gap2 >= s  <=>  a + (t-4)b + eps >= 2c + 1.
    bad_id = 0
    bad_ineq = 0
    ptsW2 = 0
    eq_at = []
    margin_min = None
    margin_min_at = []
    for t in range(3, 61):
        for w in range(3, 21):
            N = N_of(t, w)
            n = N - 2
            a = comb(n, t - 1)
            b = comb(n, t - 2)
            c = comb(n, t - 3)
            u = a + (t - 2) * b - 5
            eps = u % 2
            gap2_cf = (3 * a + t * b + 1 + eps) // 2
            a_val = B(A_profile(t, w), t)
            gap2 = Phi(2, t, w) - a_val
            s = step_s(t, w)
            ptsW2 += 1
            if gap2 != gap2_cf:
                bad_id += 1
            if gap2 < s:
                bad_ineq += 1
            if gap2 == s:
                eq_at.append((t, w))
            # T1 - A margin (universal >= 1 via gap2 >= s > rho)
            g1 = G_closed(1, t, w)
            n2 = n2_of(t, w)
            rho = n2 * s - g1
            marg = gap2 - rho
            if margin_min is None or marg < margin_min:
                margin_min = marg
                margin_min_at = [(t, w)]
            elif marg == margin_min:
                margin_min_at.append((t, w))
    # case-analysis identities (universal proof ingredients, machine-checked)
    #  (i) a + b > 2c  <=>  (t(w-2)+1)(t(w-1)-1) > 2(t-1)(t-2)
    bad_ab = 0
    for t in range(3, 61):
        for w in range(3, 21):
            n = N_of(t, w) - 2
            a = comb(n, t - 1)
            b = comb(n, t - 2)
            c = comb(n, t - 3)
            lhs_id = (t * (w - 2) + 1) * (t * (w - 1) - 1)
            rhs_id = 2 * (t - 1) * (t - 2)
            if not ((a + b > 2 * c) == (lhs_id > rhs_id) and lhs_id > rhs_id):
                bad_ab += 1
    #  (ii) t=4: a >= 2c+1 (n=4w-6 >= 6)
    bad_t4 = 0
    for w in range(3, 21):
        n = 4 * w - 6
        if not (comb(n, 3) >= 2 * n + 1):
            bad_t4 += 1
    #  (iii) t=3 corner parity: u = a+b-5 odd at w=3; (w-1)(2w-5)+eps-2 >= 1
    corner_ok = ((comb(4, 2) + comb(4, 1) - 5) % 2 == 1)
    #  (iv) G(2) > s universally (gives n_3 > n_2: B1(t-1-n_2) > Phi(3))
    bad_g2 = 0
    for t in range(3, 61):
        for w in range(3, 21):
            if not (G_closed(2, t, w) > step_s(t, w)):
                bad_g2 += 1
    ok11 = (bad_id == 0 and bad_ineq == 0 and eq_at == [(3, 3)]
            and bad_ab == 0 and bad_t4 == 0 and corner_ok
            and bad_g2 == 0 and margin_min >= 1)
    all_ok &= gate("E11_lemmaW_gap2_ge_s", ok11,
                   {"points": ptsW2, "bad_identity": bad_id, "bad_ineq": bad_ineq,
                    "gap2_eq_s_at": eq_at, "bad_ab2c": bad_ab, "bad_t4": bad_t4,
                    "bad_G2_gt_s": bad_g2, "corner_parity": corner_ok,
                    "T1_minus_A_min": margin_min, "T1_minus_A_min_at": margin_min_at})
    report["E11"] = {"points": ptsW2, "bad_identity": bad_id,
                     "bad_ineq": bad_ineq, "gap2_eq_s_at": eq_at,
                     "bad_ab2c": bad_ab, "bad_t4": bad_t4, "bad_G2_gt_s": bad_g2,
                     "T1_minus_A_min": margin_min,
                     "T1_minus_A_min_at": margin_min_at}

    all_pass = all_ok
    out = {"kit": "caps-d1-tier-20261229",
           "candidate_k": "K8090",
           "all_pass": all_pass,
           "gates": gates,
           "report": report}
    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=1)
    print("ALL PASS" if all_pass else "SOME GATE FAILED")
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()
