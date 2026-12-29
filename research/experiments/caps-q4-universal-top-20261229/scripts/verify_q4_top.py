#!/usr/bin/env python3
"""Universal q=4 CAPS top-class theorem -- machine verification (fast lane
2026-12-29, kit caps-q4-universal-top-20261229).

THEOREM (hand-proved in README.md):
  For every w >= 1, over all q=4 row profiles r (length w, entries 0..3,
  at least one deficient row r_i <= 2):
      B_4(r) <= B*_w := 2*C(3w-2, 3) - 2w + 4,
  with equality iff r = (2, 3, ..., 3).

COROLLARY (with K0068's parity threshold T_w = 3 + 2{C(3w-2,3) - (w-1)}):
  B*_w + 1 = T_w for all w >= 1.  Hence the K1693/K1694 CAPS bound alone
  proves K0068's deficient-row claim universally (no row-deficient maximal
  safe config on w x m for any m >= T_w), and it is sharp: the top class
  (2,3,...,3) survives CAPS up to m = T_w - 1, so CAPS alone never proves
  witness-freeness below T_w.

This script verifies, fail-closed:
  V1  enumeration w=1..12: max B_4 == B*_w and argmax == {(2,3^{w-1})},
      with B computed by the closed form AND the iterative DP (and the
      occupancy enumeration for w <= 9) -- all must agree everywhere;
  V2  T_w identity B*_w + 1 == 3 + 2*(C(3w-2,3) - (w-1)) for w = 1..50;
  V3  the phi-inequality steps of the hand proof for w = 2..40:
      phi(d) <= max(phi(2), 2) for all 2 <= d <= w, and phi(2) < B*_w;
  V4  published regression: top B for w=3..7 == 68/236/566/1112/1928
      (K1202/K1207, and the caps-window-atlas G1 gate);
  V5  sharpness witness: B_4((2,3^{w-1})) == B*_w == T_w - 1 for w=1..50.
"""

import json
import os
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT_DIR = os.path.join(KIT, "output")


# --- implementations (same as caps-window-atlas-20261229, cross-validated) ---
def profiles(w, q):
    t = q - 1
    out = []

    def rec(prefix, maxv, left):
        if left == 0:
            p = tuple(reversed(prefix))
            if p != (t,) * w:
                out.append(p)
            return
        for v in range(min(maxv, t) + 1):
            rec(prefix + [v], v, left - 1)

    rec([], t, w)
    return out


def caps_closed(p, q):
    t = q - 1
    k = sum(p)
    D = [r for r in p if r <= t - 1]
    h = sum(1 for r in p if r == t)
    caps = 0
    for ri in D:
        caps += 2 * comb(k - ri, t) + ri * comb(k - ri, t - 1) - 2 * h
    return caps


def caps_dp(p, q):
    t = q - 1
    w = len(p)
    Dset = set(i for i in range(w) if p[i] <= t - 1)
    dp = {(t, 0, 0): 1}
    for i in range(w):
        ndp = {}
        for (rem, contrib, horiz), wt in dp.items():
            for a in range(0, min(p[i], rem) + 1):
                c = contrib
                if i in Dset:
                    if a == 0:
                        c += 2
                    elif a == 1:
                        c += 1
                nh = horiz or (a == t)
                key = (rem - a, c, nh)
                ndp[key] = ndp.get(key, 0) + wt * comb(p[i], a)
        dp = ndp
    total = 0
    for (rem, contrib, horiz), wt in dp.items():
        if rem == 0 and not horiz:
            total += wt * contrib
    return total


def caps_occ(p, q):
    t = q - 1
    w = len(p)
    Dset = set(i for i in range(w) if p[i] <= t - 1)
    total = 0

    def rec(i, rem, weight, contrib, occ):
        nonlocal total
        if i == w:
            if rem == 0:
                if any(x == t for x in occ):
                    return
                total += weight * contrib
            return
        for a in range(0, min(p[i], rem) + 1):
            c = contrib
            if i in Dset:
                if a == 0:
                    c += 2
                elif a == 1:
                    c += 1
            rec(i + 1, rem - a, weight * comb(p[i], a), c, occ + [a])

    rec(0, t, 1, 0, [])
    return total


def b_value(p, q, caps):
    D = [r for r in p if r <= q - 2]
    return (caps + sum(D)) // len(D)


def Bstar(w):
    return 2 * comb(3 * w - 2, 3) - 2 * w + 4


def Tw(w):
    return 3 + 2 * (comb(3 * w - 2, 3) - (w - 1))


def phi(w, d):
    return 2 * comb(3 * w - d - 1, 3) - 2 * (w - d) + 2


def main():
    gates = {}
    ok = True

    def gate(name, cond, detail):
        nonlocal ok
        gates[name] = {"pass": bool(cond), "detail": detail}
        if not cond:
            ok = False

    # V1: enumeration w=1..12
    v1 = {}
    v1_ok = True
    for w in range(1, 13):
        profs = profiles(w, 4)
        best = None
        argmax = []
        for p in profs:
            ca = caps_closed(p, 4)
            cd = caps_dp(p, 4)
            if ca != cd:
                raise AssertionError("closed != dp for %r" % (p,))
            if w <= 9:
                co = caps_occ(p, 4)
                if co != ca:
                    raise AssertionError("closed != occ for %r" % (p,))
            b = b_value(p, 4, ca)
            if best is None or b > best:
                best = b
        for p in profs:
            if b_value(p, 4, caps_closed(p, 4)) == best:
                argmax.append(p)
        expect_top = tuple([2] + [3] * (w - 1))
        entry = {
            "classes": len(profs),
            "max_B": best,
            "Bstar": Bstar(w),
            "max_is_Bstar": best == Bstar(w),
            "argmax": [list(p) for p in argmax],
            "argmax_unique_top_profile": argmax == [expect_top],
        }
        v1["w%d" % w] = entry
        if not (best == Bstar(w) and argmax == [expect_top]):
            v1_ok = False
    gate("V1_enumeration_w1_12", v1_ok, v1)

    # V2: T_w identity for w=1..50
    v2 = {}
    ident = all(Bstar(w) + 1 == Tw(w) for w in range(1, 51))
    v2["checked_w"] = "1..50"
    v2["identity_Bstar_plus_1_eq_Tw"] = ident
    v2["sample"] = {str(w): {"Bstar": Bstar(w), "Tw": Tw(w)} for w in (1, 2, 3, 4, 5, 6, 7, 8)}
    gate("V2_Tw_identity", ident, v2)

    # V3: phi-inequality steps of the hand proof, w=2..40
    v3 = {"violations": []}
    for w in range(2, 41):
        for d in range(2, w + 1):
            if phi(w, d) > max(phi(w, 2), 2):
                v3["violations"].append({"w": w, "d": d, "phi": phi(w, d)})
        if phi(w, 2) >= Bstar(w):
            v3["violations"].append({"w": w, "d": 2, "phi2_not_below_Bstar": True})
    v3["phi2_lt_Bstar_all_w_2_40"] = all(phi(w, 2) < Bstar(w) for w in range(2, 41))
    gate("V3_phi_inequalities", len(v3["violations"]) == 0, v3)

    # V4: published q=4 top B regression (K1202/K1207, atlas G1)
    expected_top = {3: 68, 4: 236, 5: 566, 6: 1112, 7: 1928}
    v4 = {}
    match = True
    for w, exp in expected_top.items():
        got = max(b_value(p, 4, caps_closed(p, 4)) for p in profiles(w, 4))
        v4["w%d" % w] = {"computed": got, "expected": exp}
        if got != exp:
            match = False
    gate("V4_published_topB_regression", match, v4)

    # V5: sharpness -- the top profile attains T_w - 1 for w=1..50
    v5 = {}
    sharp = True
    for w in range(1, 51):
        p = tuple([2] + [3] * (w - 1))
        b = b_value(p, 4, caps_closed(p, 4))
        if not (b == Bstar(w) == Tw(w) - 1):
            sharp = False
            v5["violation_w"] = w
    v5["checked_w"] = "1..50"
    v5["top_profile_B_equals_Tw_minus_1"] = sharp
    gate("V5_sharpness_top_profile", sharp, v5)

    if not ok:
        print("GATE FAILURE -- no output written")
        print(json.dumps(gates, indent=1))
        return 1
    result = {
        "meta": {
            "date": "2026-12-29",
            "lane": "fast lane",
            "theorem": ("for all w >= 1: max B_4(r) = 2*C(3w-2,3) - 2w + 4 = T_w - 1, "
                        "achieved uniquely by r = (2,3,...,3); T_w = 3 + 2{C(3w-2,3)-(w-1)} "
                        "is K0068's parity threshold"),
            "claims": ("universal theorem over all w (hand proof in README + machine "
                       "verification of every step); CAPS alone proves K0068's "
                       "deficient-row bound and is sharp at T_w - 1; no witness "
                       "existence claims at any width"),
        },
        "gates": gates,
    }
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "q4_top_verification.json")
    with open(out, "w") as f:
        json.dump(result, f, indent=1)
    print("ALL GATES PASS -- output:", out)
    for w in range(1, 13):
        e = gates["V1_enumeration_w1_12"]["detail"]["w%d" % w]
        print("w=%2d classes=%5d maxB=%d Bstar=%d argmax=%s" %
              (w, e["classes"], e["max_B"], e["Bstar"], e["argmax"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
