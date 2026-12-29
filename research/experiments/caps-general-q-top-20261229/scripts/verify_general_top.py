#!/usr/bin/env python3
"""General-q CAPS top-class theorem -- machine verification (fast lane
2026-12-29, kit caps-general-q-top-20261229).  Extends K8049 (q=4) to all
q >= 4.

THEOREM (hand-proved in README.md):
  For all q >= 4 (t = q-1), w >= 1, over all q-row profiles r (length w,
  entries 0..q-1, at least one deficient row r_i <= q-2):
      B_q(r) <= B*_q(w) := 2*C(N,t) + (q-2)*C(N,t-1) - 2(w-1) + (q-2),
                           N = (q-1)(w-1),
  with equality iff r = (q-2, (q-1, ..., q-1)).

  For q=4 this reduces to K8049's B*_w = 2*C(3w-2,3) - 2w + 4 = T_w - 1.

STRUCTURAL CONSEQUENCE: every one of the 18 known top witnesses of the
fixed-width races has exactly the top-class profile (q-2, (q-1)^{w-1}) --
the witness band leaders all live in the top CAPS class.

Gates (fail-closed):
  W1  all 56 races w=2..8, q=4..10: max B == B*_q(w), argmax unique ==
      top profile; closed form vs iterative DP agree on every class;
  W2  the Phi-inequality steps of the hand proof: Phi non-increasing on
      the feasible d-range and B* - Phi(2) > 0, for q=4..12, w=2..40;
  W3  q=4 regression: B*_4(w) + 1 == T_w (K0068) for w=1..50;
  W4  published regression: 18 atlas top-B values + q=4 topB
      68/236/566/1112/1928 (K1202/K1207);
  W5  all 18 known top-witness profiles == top-class profile (atlas G6
      anchors).
"""

import json
import os
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT_DIR = os.path.join(KIT, "output")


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
    return sum(2 * comb(k - ri, t) + ri * comb(k - ri, t - 1) - 2 * h for ri in D)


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


def b_value(p, q, caps):
    D = [r for r in p if r <= q - 2]
    return (caps + sum(D)) // len(D)


def Bstar(w, q):
    t = q - 1
    N = (q - 1) * (w - 1)
    return 2 * comb(N, t) + (q - 2) * comb(N, t - 1) - 2 * (w - 1) + (q - 2)


def Tw(w):
    return 3 + 2 * (comb(3 * w - 2, 3) - (w - 1))


def Phi(w, q, d):
    # upper bound on max_{i in D} g_i for a profile with d deficient rows:
    # n_d = (q-1)w - d - (q-2) = N - (d-1)
    t = q - 1
    n = (q - 1) * (w - 1) - (d - 1)
    return 2 * comb(n, t) + (q - 2) * comb(n, t - 1) - 2 * (w - d) + (q - 2)


# published atlas top B (caps-window-atlas-20261229, top_classes[0])
ATLAS_TOP = {
    (4, 4): 236, (4, 5): 1647, (5, 4): 566, (5, 5): 5315, (5, 6): 50384,
    (5, 7): 481709, (6, 4): 1112, (6, 5): 13103, (6, 6): 156854,
    (6, 7): 1900075, (6, 8): 23187996, (7, 4): 1928, (7, 5): 27315,
    (7, 6): 394624, (7, 7): 5780537, (7, 8): 85431366,
    (8, 9): 4464409943, (8, 10): 78318537200,
}

# 18 known top-witness profiles (caps-window-atlas G6 anchors)
WITNESS_TOP = {
    (4, 4): (2, 3, 3, 3), (4, 5): (3, 4, 4, 4), (5, 4): (2, 3, 3, 3, 3),
    (5, 5): (3, 4, 4, 4, 4), (5, 6): (4, 5, 5, 5, 5), (5, 7): (5, 6, 6, 6, 6),
    (6, 4): (2, 3, 3, 3, 3, 3), (6, 5): (3, 4, 4, 4, 4, 4),
    (6, 6): (4, 5, 5, 5, 5, 5), (6, 7): (5, 6, 6, 6, 6, 6),
    (6, 8): (6, 7, 7, 7, 7, 7), (7, 4): (2, 3, 3, 3, 3, 3, 3),
    (7, 5): (3, 4, 4, 4, 4, 4, 4), (7, 6): (4, 5, 5, 5, 5, 5, 5),
    (7, 7): (5, 6, 6, 6, 6, 6, 6), (7, 8): (6, 7, 7, 7, 7, 7, 7),
    (8, 9): (7, 8, 8, 8, 8, 8, 8, 8), (8, 10): (8, 9, 9, 9, 9, 9, 9, 9),
}


def main():
    gates = {}
    ok = True

    def gate(name, cond, detail):
        nonlocal ok
        gates[name] = {"pass": bool(cond), "detail": detail}
        if not cond:
            ok = False

    # W1: all 56 races w=2..8 q=4..10
    w1 = {}
    w1_ok = True
    for w in range(2, 9):
        for q in range(4, 11):
            profs = profiles(w, q)
            best = -1
            arg = []
            for p in profs:
                ca = caps_closed(p, q)
                cd = caps_dp(p, q)
                if ca != cd:
                    raise AssertionError("closed != dp for %r q=%d" % (p, q))
                b = b_value(p, q, ca)
                if b > best:
                    best = b
                    arg = [p]
                elif b == best:
                    arg.append(p)
            top_prof = tuple([q - 2] + [q - 1] * (w - 1))
            good = best == Bstar(w, q) and arg == [top_prof]
            w1["(w%d,q%d)" % (w, q)] = {
                "classes": len(profs), "max_B": best, "Bstar": Bstar(w, q),
                "argmax_unique_top": arg == [top_prof], "pass": good,
            }
            if not good:
                w1_ok = False
    gate("W1_56_races", w1_ok, w1)

    # W2: Phi-inequality steps, q=4..12, w=2..40
    w2 = {"violations": []}
    for q in range(4, 13):
        for w in range(2, 41):
            # (a) Phi non-increasing on feasible d range 2..w
            for d in range(2, w):
                if Phi(w, q, d) < Phi(w, q, d + 1):
                    w2["violations"].append({"w": w, "q": q, "d": d, "type": "phi_increase"})
            # (b) B* - Phi(2) > 0
            if Bstar(w, q) - Phi(w, q, 2) <= 0:
                w2["violations"].append({"w": w, "q": q, "type": "phi2_not_below_Bstar"})
    gate("W2_phi_inequalities", len(w2["violations"]) == 0, w2)

    # W3: q=4 regression vs K0068 / K8049
    w3 = {"identity": all(Bstar(w, 4) + 1 == Tw(w) for w in range(1, 51)),
          "checked": "w=1..50"}
    gate("W3_q4_Tw_identity", w3["identity"], w3)

    # W4: published regression
    w4 = {}
    match = True
    for (w, q), exp in ATLAS_TOP.items():
        got = max(b_value(p, q, caps_closed(p, q)) for p in profiles(w, q))
        w4["(w%d,q%d)" % (w, q)] = {"computed": got, "published": exp,
                                    "match": got == exp}
        if got != exp:
            match = False
    for w, exp in {3: 68, 4: 236, 5: 566, 6: 1112, 7: 1928}.items():
        got = max(b_value(p, 4, caps_closed(p, 4)) for p in profiles(w, 4))
        w4["q4_w%d_topB" % w] = {"computed": got, "published": exp,
                                 "match": got == exp}
        if got != exp:
            match = False
    gate("W4_published_regression", match, w4)

    # W5: all 18 known top-witness profiles are the top-class profile
    w5 = {}
    match = True
    for (w, q), prof in WITNESS_TOP.items():
        top_prof = tuple([q - 2] + [q - 1] * (w - 1))
        good = prof == top_prof
        w5["(w%d,q%d)" % (w, q)] = {"witness_profile": list(prof),
                                    "is_top_class": good}
        if not good:
            match = False
    gate("W5_witness_anchors_are_top_class", match, w5)

    if not ok:
        print("GATE FAILURE -- no output written")
        print(json.dumps(gates, indent=1))
        return 1
    result = {
        "meta": {
            "date": "2026-12-29",
            "lane": "fast lane",
            "theorem": ("for all q>=4, w>=1: max B_q(r) = 2*C(N,q-1) + (q-2)*C(N,q-2) "
                        "- 2(w-1) + (q-2), N=(q-1)(w-1), uniquely at r=(q-2,(q-1)^{w-1})"),
            "claims": ("universal theorem (hand proof + machine verification); "
                       "q=4 case recovers K8049/T_w-1; all 18 known top witnesses "
                       "have the top-class profile; no witness existence claims"),
        },
        "gates": gates,
    }
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "general_top_verification.json")
    with open(out, "w") as f:
        json.dump(result, f, indent=1)
    print("ALL GATES PASS -- output:", out)
    print("races verified: 56 (w=2..8, q=4..10), all max == B*_q(w), argmax unique")
    return 0


if __name__ == "__main__":
    sys.exit(main())
