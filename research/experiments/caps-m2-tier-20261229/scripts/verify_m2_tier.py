#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
caps-m2-tier-20261229 verifier (candidate K8091, fast lane).

below-Phi(3) ALL-class tier kit:
  (1) Theorem M2: max{B(C) : all classes C (d>=1), B(C) < Phi(3)}
      = max{M, Phi(3) - rho3}   (d=1 side intruding iff n3 <= t-1)
      M = max{L, B(2,2)}  (K8067 BT, d>=2 side, universal)
  (2) Lemma I:  B1(0) - Phi(3) = (5-t)C(N-2,t-1) + 2C(N-2,t-2) - t - 3
      intrusion (some d=1 value < Phi(3)) <=> B1(0) < Phi(3) <=> n3 <= t-1
  (3) Lemma I2 (intrusion map, universal): intrusion <=> t >= 7, or (t=6, w >= 4)
  (4) NT3 (no-tie, finite): on the intrusion grid rho3 in [1, s-1]
      (s | G2 never observed), so d=1 max below = Phi(3) - rho3 exactly.
  (5) Winner criterion: d=1 wins <=> rho3 < delta, delta = Phi(3) - M >= 4
      (B(2,2) side via K8058 CF1 universal; ladder side >= 9 via K8067 NT).

Engine conventions (K8069/K8086, identical):
  raw_S(p,q) = sum_{r in D}[2C(k-r,t) + r*C(k-r,t-1) - 2h] + sum(D),
  k = sum(p), D = rows with r <= t-1, h = #{r = t}, B = floor(raw_S/|D|).
  Phi(d) = 2C(N-d+1,t) + (t-1)C(N-d+1,t-1) - 2(w-d) + (t-1), N = t(w-1), t = q-1.
  d=1 chain (K8090): B1(x) = 2C(N,t) + xC(N,t-1) - 2(w-1) + x, step s = C(N,t-1)+1,
  B1(x) = Phi(1) - (t-1-x)*s (arithmetic progression).
  Deficit notation (K8067): B(a1,..,ad) means actual rows (t-a1,..,t-ad, t^{w-d})
  (champion (1,1), B(2,2), B(1,1,2) are deficit labels).
  Ladder entries (a, q-2) (K8061, ACTUAL rows) = actual (a, t-1, t^{w-2}),
  same family as K8062/K8073 rungs (j,1) in deficit coords.

All gates fail-closed: any mismatch sets all_pass = False and the script exits nonzero.
"""

import itertools
import json
import sys

from math import comb

OUT_PATH = "output/m2_tier_verification.json"

# ---------------- engine ----------------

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
    N = N_of(t, w)
    return 2 * comb(N, t) + x * comb(N, t - 1) - 2 * (w - 1) + x


def step_s(t, w):
    N = N_of(t, w)
    return comb(N, t - 1) + 1


def G2_of(t, w):
    """G2 = Phi(1) - Phi(3), closed form (Lemma G2)."""
    N = N_of(t, w)
    return (4 * comb(N - 2, t - 1) + 2 * t * comb(N - 2, t - 2)
            + (t - 1) * comb(N - 2, t - 3) - 4)


def n3_of(t, w):
    """n3 = #{j in [0,t-1] : j*s < G2} (capped at t by range)."""
    s = step_s(t, w)
    G2 = G2_of(t, w)
    return sum(1 for j in range(t) if j * s < G2)


def ladder_values(t, w):
    """Ladder entries (a, q-2) = actual rows (a, t-1, t^{w-2}), a = 0..t-1.
    (K8061 entry notation (a, q-2) is ACTUAL rows; K8062/K8073 rung (j,1) is
    the same family in deficit coords: actual (t-j, t-1, t^{w-2}).)
    Top rung a = t-1 is the d=2 champion Phi(2); it is excluded from the
    below-Phi(3) filter automatically."""
    return [B((a, t - 1) + (t,) * (w - 2), t) for a in range(t)]


def M_of(t, w):
    """d>=2 below-Phi(3) tier M = max{L, B(2,2)} (K8067 BT)."""
    P3 = Phi(3, t, w)
    lad = ladder_values(t, w)
    below = [v for v in lad if v < P3]
    L = max(below) if below else None
    b22 = B((t - 2, t - 2) + (t,) * (w - 2), t)  # deficit (2,2)
    cands = [v for v in [L, b22] if v is not None and v < P3]
    if not cands:
        return None, L, b22
    return max(cands), L, b22


def d1_side(t, w):
    """d=1 max strictly below Phi(3): (value, x0, n3, rho3) or (None, ..., n3, None)."""
    s = step_s(t, w)
    G2 = G2_of(t, w)
    n3 = n3_of(t, w)
    if n3 >= t:
        return None, None, n3, None
    x0 = t - 1 - n3
    rho3 = n3 * s - G2
    if rho3 <= 0:
        # tie case (s | G2): rung j=n3 lands exactly on Phi(3); the max strictly
        # below is at j0 = n3 + 1 (value Phi(3) - s) if it exists.
        if x0 - 1 >= 0:
            return Phi(3, t, w) - s, x0 - 1, n3, rho3
        return None, None, n3, rho3
    return B1(x0, t, w), x0, n3, rho3


# ---------------- gates ----------------

gates = {}


def gate(name, ok, detail=None):
    gates[name] = {"pass": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + name + ("" if detail is None else " :: " + str(detail)))
    return ok


def main():
    all_ok = True
    report = {}

    # ---- F1: d=1 chain identity + arithmetic progression (K8090 regression)
    bad = 0
    pts = 0
    for q in range(4, 15):
        t = q - 1
        for w in range(3, 13):
            s = step_s(t, w)
            P1 = Phi(1, t, w)
            for x in range(t):
                p = (x,) + (t,) * (w - 1)
                pts += 1
                if B1(x, t, w) != B(p, t) or B1(x, t, w) != P1 - (t - 1 - x) * s:
                    bad += 1
    all_ok &= gate("F1_d1_chain_ap", bad == 0, {"points": pts, "bad": bad})
    report["F1"] = {"points": pts, "bad": bad}

    # ---- F2: G2 closed form == Phi(1)-Phi(3)
    bad = 0
    pts = 0
    for q in range(4, 41):
        t = q - 1
        for w in range(3, 26):
            pts += 1
            if G2_of(t, w) != Phi(1, t, w) - Phi(3, t, w):
                bad += 1
    all_ok &= gate("F2_G2_closed_form", bad == 0, {"points": pts, "bad": bad})
    report["F2"] = {"points": pts, "bad": bad}

    # ---- F3: Lemma I identity B1(0)-Phi(3) == (5-t)C(N-2,t-1)+2C(N-2,t-2)-t-3
    bad = 0
    pts = 0
    for q in range(4, 41):
        t = q - 1
        for w in range(3, 26):
            N = N_of(t, w)
            lhs = B1(0, t, w) - Phi(3, t, w)
            rhs = (5 - t) * comb(N - 2, t - 1) + 2 * comb(N - 2, t - 2) - t - 3
            pts += 1
            if lhs != rhs:
                bad += 1
    all_ok &= gate("F3_lemmaI_identity", bad == 0, {"points": pts, "bad": bad})
    report["F3"] = {"points": pts, "bad": bad}

    # ---- F4: Lemma I2 intrusion map + hand-proof inequality chain
    #     intrusion <=> B1(0) < Phi(3) <=> (t >= 7) or (t == 6 and w >= 4)
    bad = 0
    pts = 0
    for q in range(4, 41):
        t = q - 1
        for w in range(3, 26):
            pts += 1
            pred = (t >= 7) or (t == 6 and w >= 4)
            actual = B1(0, t, w) < Phi(3, t, w)
            if pred != actual:
                bad += 1
    map_bad = bad
    # (a) t <= 5: f(n) > 0 at minimal n and strictly increasing (n = N-2 grid)
    chain_bad = 0
    for t in (3, 4, 5):
        n0 = 2 * t - 2  # w = 3 minimal
        f = lambda n: (5 - t) * comb(n, t - 1) + 2 * comb(n, t - 2) - t - 3
        if f(n0) <= 0:
            chain_bad += 1
        for n in range(n0, n0 + 25):
            if f(n + 1) - f(n) <= 0:
                chain_bad += 1
    # (b) t = 6: f(n) = -C(n,5)+2C(n,4)-9 = C(n,4)(14-n)/5 - 9 (exact), signs
    for n in range(10, 60, 6):  # n = 6w-8 for w = 3..10 -> 10,16,22,...
        f1 = -comb(n, 5) + 2 * comb(n, 4) - 9
        f2 = comb(n, 4) * (14 - n) // 5 - 9
        if f1 != f2 or (n >= 14) != (f1 < 0) or (n == 10) != (f1 > 0):
            chain_bad += 1
    # (c) t >= 7: f(2t-2) < 0 and f non-increasing for n >= 2t-2
    for t in range(7, 25):
        n0 = 2 * t - 2
        f = lambda n: (5 - t) * comb(n, t - 1) + 2 * comb(n, t - 2) - t - 3
        if f(n0) >= 0:
            chain_bad += 1
        for n in range(n0, n0 + 30):
            if f(n + 1) - f(n) > 0:
                chain_bad += 1
    all_ok &= gate("F4_lemmaI2_intrusion_map", map_bad == 0 and chain_bad == 0,
                   {"points": pts, "map_bad": map_bad, "chain_bad": chain_bad})
    report["F4"] = {"points": pts, "map_bad": map_bad, "chain_bad": chain_bad}

    # ---- F5: NT3 no-tie + rho3 in [1, s-1] + B1(x0) == Phi(3)-rho3 (engine)
    bad = 0
    tie = 0
    pts = 0
    x0_bad = 0
    for q in range(7, 41):
        t = q - 1
        for w in range(3, 26):
            val, x0, n3, rho3 = d1_side(t, w)
            if n3 >= t:
                continue  # non-intruding race
            pts += 1
            s = step_s(t, w)
            if rho3 is None or rho3 < 1 or rho3 > s - 1:
                tie += 1
            if x0 is None or x0 < 0 or x0 > t - 1:
                x0_bad += 1
            elif B1(x0, t, w) != Phi(3, t, w) - rho3:
                bad += 1
            elif B1(x0, t, w) != B((x0,) + (t,) * (w - 1), t):
                bad += 1
    all_ok &= gate("F5_nt3_no_tie_rho3", bad == 0 and tie == 0 and x0_bad == 0,
                   {"points": pts, "bad": bad, "ties": tie, "x0_bad": x0_bad})
    report["F5"] = {"points": pts, "bad": bad, "ties": tie, "x0_bad": x0_bad}

    # ---- F6: full enumeration, all-class tier == max{M, d1side}
    races = 0
    bad = 0
    d2_bad = 0
    d1_bad = 0
    fail_rows = []
    for q in range(4, 15):
        t = q - 1
        for w in range(3, 9):
            N = N_of(t, w)
            if N > 42:
                continue
            P3 = Phi(3, t, w)
            vals = []
            for p in itertools.combinations_with_replacement(range(t + 1), w):
                v = B(p, t)
                if v is not None:
                    vals.append((v, sum(1 for r in p if r <= t - 1)))
            below = [v for (v, d) in vals if v < P3]
            tier_enum = max(below) if below else None
            below_d2 = [v for (v, d) in vals if v < P3 and d >= 2]
            tier_d2 = max(below_d2) if below_d2 else None
            below_d1 = [v for (v, d) in vals if v < P3 and d == 1]
            tier_d1 = max(below_d1) if below_d1 else None
            M, L, b22 = M_of(t, w)
            d1v, x0, n3, rho3 = d1_side(t, w)
            pred = max([v for v in [M, d1v] if v is not None])
            races += 1
            row_bad = False
            if tier_enum != pred:
                bad += 1; row_bad = True
            if tier_d2 != M:
                d2_bad += 1; row_bad = True
            if tier_d1 != d1v:
                d1_bad += 1; row_bad = True
            if row_bad:
                fail_rows.append({"q": q, "w": w, "enum": tier_enum, "pred": pred,
                                  "d2": tier_d2, "M": M, "d1": tier_d1, "d1v": d1v})
    all_ok &= gate("F6_full_enumeration", bad == 0 and d2_bad == 0 and d1_bad == 0,
                   {"races": races, "bad": bad, "d2_bad": d2_bad, "d1_bad": d1_bad,
                    "fail_rows": fail_rows[:5]})
    report["F6"] = {"races": races, "bad": bad, "d2_bad": d2_bad, "d1_bad": d1_bad}

    # ---- F7: winner scan (closed forms) + delta >= 4 (CF1 regression) + margins
    pts = 0
    bad = 0
    cf1_bad = 0
    b1_wins = 0
    m_wins = 0
    no_intr = 0
    closest = None
    winner_rows = {}
    for q in range(4, 41):
        t = q - 1
        for w in range(3, 21):
            pts += 1
            P3 = Phi(3, t, w)
            M, L, b22 = M_of(t, w)
            delta = P3 - M
            d1v, x0, n3, rho3 = d1_side(t, w)
            if P3 - b22 < 4:
                cf1_bad += 1  # K8058 CF1: B(2,2) <= Phi(3) - 4
            if d1v is None:
                no_intr += 1
                pred_win = "M"
            else:
                pred_win = "B1" if rho3 < delta else "M"
                gap = abs(rho3 - delta)
                if closest is None or gap < closest[0]:
                    closest = (gap, q, w, rho3, delta, pred_win)
            if pred_win == "B1":
                b1_wins += 1
            else:
                m_wins += 1
            winner_rows[f"{q},{w}"] = {"n3": n3, "rho3": rho3, "delta": delta,
                                        "winner": pred_win}
            # internal consistency: tier = P3 - min(delta, rho3) when intruding
            if d1v is not None and max(M, d1v) != P3 - min(delta, rho3):
                bad += 1
    all_ok &= gate("F7_winner_scan", bad == 0 and cf1_bad == 0,
                   {"points": pts, "bad": bad, "cf1_bad": cf1_bad,
                    "b1_wins": b1_wins, "m_wins": m_wins, "no_intrusion": no_intr,
                    "closest": closest})
    report["F7"] = {"points": pts, "bad": bad, "cf1_bad": cf1_bad,
                    "b1_wins": b1_wins, "m_wins": m_wins, "no_intrusion": no_intr,
                    "closest": closest}
    # store a compact winner map (by q: list of w where B1 wins)
    wmap = {}
    for q in range(4, 41):
        wins = [w for w in range(3, 21) if winner_rows[f"{q},{w}"]["winner"] == "B1"]
        if wins:
            wmap[q] = wins
    report["F7"]["b1_winner_w_by_q"] = wmap

    # ---- F8: K8090 consistency: n3 >= n2, G2 > G(1), n2 law regression
    bad = 0
    pts = 0
    for q in range(4, 41):
        t = q - 1
        for w in range(3, 26):
            pts += 1
            s = step_s(t, w)
            G1 = Phi(1, t, w) - Phi(2, t, w)
            G2 = G2_of(t, w)
            n2 = sum(1 for j in range(t) if j * s < G1)
            n3 = n3_of(t, w)
            if G2 <= G1 or n3 < n2:
                bad += 1
            # K8090 n2 law: n2 = 2 iff t=3, >= 3 iff t >= 4 (regression)
            if (t == 3 and n2 != 2) or (t >= 4 and n2 < 3):
                bad += 1
    all_ok &= gate("F8_k8090_consistency", bad == 0, {"points": pts, "bad": bad})
    report["F8"] = {"points": pts, "bad": bad}

    # ---- F9: non-intrusion races: tier == M and n3 == t exactly
    bad = 0
    pts = 0
    for q in range(4, 41):
        t = q - 1
        for w in range(3, 26):
            pred = (t >= 7) or (t == 6 and w >= 4)
            n3 = n3_of(t, w)
            d1v, x0, n3b, rho3 = d1_side(t, w)
            pts += 1
            if not pred and (n3 != t or d1v is not None):
                bad += 1
            if pred and d1v is None:
                bad += 1
    all_ok &= gate("F9_nonintrusion_tier_is_M", bad == 0, {"points": pts, "bad": bad})
    report["F9"] = {"points": pts, "bad": bad}

    all_pass = all_ok
    out = {"kit": "caps-m2-tier-20261229",
           "candidate_k": "K8091",
           "all_pass": all_pass,
           "gates": gates,
           "report": report}
    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=1)
    print("ALL PASS" if all_pass else "SOME GATE FAILED")
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()
