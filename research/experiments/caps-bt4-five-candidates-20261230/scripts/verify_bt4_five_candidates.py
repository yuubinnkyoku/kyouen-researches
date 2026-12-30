#!/usr/bin/env python3
"""verify_bt4_five_candidates.py — K8171 (caps-bt4-five-candidates-20261230)

Fail-closed machine verification for Theorem R5 (5-candidate reduction of BT4):

  max{B(C) : d(C) >= 2, B(C) < Phi(4)}
    = max{ L4, B(2,3), B(2,4), B(3,3), B(1,1,3) }   (below-Phi(4) terms only)

New universal identities (J-series; K8169 used I-A..I-G for other statements):
  J-A: S(2,4) - S(2,5) = 2C(N-5,t-1) + (t-2)C(N-5,t-2) + C(N-2,t-1) + 1 > 0
       => 4 S(2,5) < 5 S(2,4) => B(2,5) <= B(2,4)            (t >= 5)
  J-B: 4S(1,1,3) - 3S(1,1,1,2)
         = 5C(N-4,t-1) + 5(t-2)C(N-4,t-2) + 4(t-3)C(N-4,t-3) - 29 >= 46
       => B(1,1,1,2) <= B(1,1,3)                             (t >= 3)
  J-C: 5S(1,1,3) - 3S(2,5)
         = 18C(N-5,t) + (9t+28)C(N-5,t-1) + (16t+2)C(N-5,t-2)
           + (6t+4)C(N-5,t-3) + 2tC(N-5,t-4) - 18w + 9t + 62 > 0
       => B(2,5) <= B(1,1,3)                                 (t >= 5)
With K8169 I-D (B(1,1,3) < Phi(4) always) both (1,1,1,2) and (2,5) are
always below-tier and dominated by (1,1,3), so BT4's 7-candidate max
reduces to 5 candidates.  Corollary: B(2,5) < Phi(4) always (new).

Engine conventions: K8069/K8086/K8091/K8165/K8169 (raw_S/B/Phi, N=t(w-1),
deficit labels, Phi(d) is a B-value with S(1^d) = d*Phi(d) exact).

Usage: python3 verify_bt4_five_candidates.py <output.json>
Standard library only.  Fail-closed: any gate failure = claim is wrong.
"""
import json
import sys
import time

FAILS = []
GATES = []


def gate(name, ok, detail=""):
    GATES.append({"gate": name, "pass": bool(ok), "detail": detail})
    if not ok:
        FAILS.append(name)
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))


def comb(n, k):
    if k < 0 or k > n or n < 0:
        return 0
    r = 1
    for i in range(min(k, n - k)):
        r = r * (n - i) // (i + 1)
    return r


def N_of(t, w):
    return t * (w - 1)


def raw_S(actual, t, w):
    k = sum(actual)
    D = [r for r in actual if r <= t - 1]
    h = len(actual) - len(D)
    return sum(2 * comb(k - r, t) + r * comb(k - r, t - 1) - 2 * h for r in D) + sum(D)


def S(lab, t, w):
    d = len(lab)
    return raw_S([t - a for a in lab] + [t] * (w - d), t, w)


def B(lab, t, w):
    return S(lab, t, w) // len(lab)


def Phi(d, t, w):
    N = N_of(t, w)
    return 2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1) - 2 * (w - d) + (t - 1)


def C(n, k):
    return comb(n, k)


def main():
    t0 = time.time()
    # ---------------- G1: engine regression ----------------
    ok = True
    npts = 0
    for t in range(3, 9):
        for w in range(4, 8):
            N = N_of(t, w)
            for d in range(2, 6):
                if w < d:
                    continue
                # champion value via full-class enumeration == Phi(d)
                best = None
                # enumerate deficit labels (a1<=...<=ad), 1<=ai<=t
                def enum_defs(rem, cur):
                    if len(cur) == d:
                        yield tuple(cur)
                        return
                    start = cur[-1] if cur else 1
                    for a in range(start, min(t, rem - (d - len(cur) - 1)) + 1):
                        yield from enum_defs(rem - a, cur + [a])
                for lab in enum_defs(d * t, []):
                    v = B(lab, t, w)
                    if best is None or v > best:
                        best = v
                if best != Phi(d, t, w):
                    ok = False
                npts += 1
            # S(1^d) = d * Phi(d) exact
            for d in range(2, 6):
                if w < d:
                    continue
                if S((1,) * d, t, w) != d * Phi(d, t, w):
                    ok = False
    # ladder closed form (K8169 Lemma L)
    for t in range(3, 25):
        for w in range(4, 15):
            N = N_of(t, w)
            for j in range(1, t + 1):
                lhs = S((1, j), t, w)
                rhs = (2 * C(N - j, t) + (t - 1) * C(N - j, t - 1) + 2 * C(N - 1, t)
                       + (t - j) * C(N - 1, t - 1) - 4 * (w - 2) + 2 * t - 1 - j)
                if lhs != rhs:
                    ok = False
    gate("G1 engine regression (champion=Phi(d), S(1^d)=d*Phi(d), ladder closed form)",
         ok, "%d champion enums + ladder grid" % npts)

    # ---------------- G2: J-A identity + B(2,5) <= B(2,4) ----------------
    ok = True
    npts = 0
    mindiff = None
    for t in range(5, 41):
        for w in range(4, 26):
            N = N_of(t, w)
            lhs = S((2, 4), t, w) - S((2, 5), t, w)
            rhs = 2 * C(N - 5, t - 1) + (t - 2) * C(N - 5, t - 2) + C(N - 2, t - 1) + 1
            if lhs != rhs or lhs <= 0:
                ok = False
                npts += 10**6
            # floor domination: 4*S(2,5) < 5*S(2,4) => B(2,5) <= B(2,4)
            if not (4 * S((2, 5), t, w) < 5 * S((2, 4), t, w)):
                ok = False
            if B((2, 5), t, w) > B((2, 4), t, w):
                ok = False
            npts += 1
    gate("G2 J-A identity + B(2,5) <= B(2,4) (t=5..40, w=4..25)", ok, "%d pts" % npts)

    # ---------------- G3: J-B identity + B(1,1,1,2) <= B(1,1,3) ----------------
    ok = True
    npts = 0
    mn = None
    mnpt = None
    for t in range(3, 41):
        for w in range(4, 26):
            N = N_of(t, w)
            lhs = 4 * S((1, 1, 3), t, w) - 3 * S((1, 1, 1, 2), t, w)
            rhs = (5 * C(N - 4, t - 1) + 5 * (t - 2) * C(N - 4, t - 2)
                   + 4 * (t - 3) * C(N - 4, t - 3) - 29)
            if lhs != rhs:
                ok = False
                npts += 10**6
            if mn is None or lhs < mn:
                mn = lhs
                mnpt = (t, w)
            if not (3 * S((1, 1, 1, 2), t, w) < 4 * S((1, 1, 3), t, w)):
                ok = False
            if B((1, 1, 1, 2), t, w) > B((1, 1, 3), t, w):
                ok = False
            npts += 1
    # monotonicity in w at the boundary t=3 and in t at w=4 (memo argument support)
    mono = True
    for t in range(3, 40):
        if (4 * S((1, 1, 3), t, 4) - 3 * S((1, 1, 1, 2), t, 4)) >= (
                4 * S((1, 1, 3), t + 1, 4) - 3 * S((1, 1, 1, 2), t + 1, 4)):
            mono = False
    for w in range(4, 25):
        if (4 * S((1, 1, 3), 3, w) - 3 * S((1, 1, 1, 2), 3, w)) >= (
                4 * S((1, 1, 3), 3, w + 1) - 3 * S((1, 1, 1, 2), 3, w + 1)):
            mono = False
    gate("G3 J-B identity + B(1,1,1,2) <= B(1,1,3) (t=3..40, w=4..25)", ok and mono,
         "%d pts, min diff=%d at %s, monotone in t,w at boundary" % (npts, mn, mnpt))

    # ---------------- G4: J-C identity + B(2,5) <= B(1,1,3) ----------------
    ok = True
    npts = 0
    mn = None
    mnpt = None
    bound_ok = True
    for t in range(5, 41):
        for w in range(4, 26):
            N = N_of(t, w)
            lhs = 5 * S((1, 1, 3), t, w) - 3 * S((2, 5), t, w)
            rhs = (18 * C(N - 5, t) + (9 * t + 28) * C(N - 5, t - 1)
                   + (16 * t + 2) * C(N - 5, t - 2) + (6 * t + 4) * C(N - 5, t - 3)
                   + 2 * t * C(N - 5, t - 4) - 18 * w + 9 * t + 62)
            if lhs != rhs:
                ok = False
                npts += 10**6
            if mn is None or lhs < mn:
                mn = lhs
                mnpt = (t, w)
            # crude bound chain: C(N-5,t) >= C(N-5,2) >= w
            if C(N - 5, t) < C(N - 5, 2) or C(N - 5, 2) < w:
                bound_ok = False
            if not (3 * S((2, 5), t, w) < 5 * S((1, 1, 3), t, w)):
                ok = False
            if B((2, 5), t, w) > B((1, 1, 3), t, w):
                ok = False
            npts += 1
    gate("G4 J-C identity + B(2,5) <= B(1,1,3) + crude bound chain (t=5..40, w=4..25)",
         ok and bound_ok, "%d pts, min diff=%d at %s" % (npts, mn, mnpt))

    # ---------------- G5: K8169 regressions (I-D, I-B, CAP4) ----------------
    ok = True
    npts = 0
    for t in range(3, 41):
        for w in range(4, 26):
            N = N_of(t, w)
            # I-D: S(1,1,3) - 3Phi(4) = -4C(N-4,t-1) - (t+1)C(N-4,t-2) + (t-3)C(N-4,t-3) - 8 < 0
            lhs = S((1, 1, 3), t, w) - 3 * Phi(4, t, w)
            rhs = -4 * C(N - 4, t - 1) - (t + 1) * C(N - 4, t - 2) + (t - 3) * C(N - 4, t - 3) - 8
            if lhs != rhs or lhs >= 0 or B((1, 1, 3), t, w) >= Phi(4, t, w):
                ok = False
            # I-B: S(3,3) - 2Phi(4) = -4C(N-4,t-1) - 4C(N-4,t-2) - 12
            lhs2 = S((3, 3), t, w) - 2 * Phi(4, t, w)
            rhs2 = -4 * C(N - 4, t - 1) - 4 * C(N - 4, t - 2) - 12
            if lhs2 != rhs2 or lhs2 >= 0 or B((3, 3), t, w) > Phi(4, t, w) - 6:
                ok = False
            # CAP4: S(1,1,1,2) - 4Phi(4) = -7C(N-4,t-1) - (3t-2)C(N-4,t-2) - 1
            lhs3 = S((1, 1, 1, 2), t, w) - 4 * Phi(4, t, w)
            rhs3 = -7 * C(N - 4, t - 1) - (3 * t - 2) * C(N - 4, t - 2) - 1
            if lhs3 != rhs3 or lhs3 >= 0:
                ok = False
            npts += 1
    gate("G5 K8169 regressions I-D / I-B / CAP4 (t=3..40, w=4..25)", ok, "%d pts" % npts)

    # ---------------- G6: new corollary B(2,5) < Phi(4) always ----------------
    ok = True
    npts = 0
    for t in range(5, 51):
        for w in range(4, 31):
            if B((2, 5), t, w) >= Phi(4, t, w):
                ok = False
            npts += 1
    gate("G6 corollary B(2,5) < Phi(4) (t=5..50, w=4..30)", ok, "%d pts" % npts)

    # ---------------- G7: Theorem R5 direct ----------------
    # (a) full-profile exhaustive enumeration == 5-candidate max
    ok = True
    races = 0
    for t in range(3, 10):
        for w in range(4, 9):
            p4 = Phi(4, t, w)
            # full enumeration over d=2..min(5,w) deficit labels
            full = None
            for d in range(2, min(5, w) + 1):
                def enum_defs(rem, cur):
                    if len(cur) == d:
                        yield tuple(cur)
                        return
                    start = cur[-1] if cur else 1
                    for a in range(start, min(t, rem - (d - len(cur) - 1)) + 1):
                        yield from enum_defs(rem - a, cur + [a])
                for lab in enum_defs(d * t, []):
                    v = B(lab, t, w)
                    if v < p4 and (full is None or v > full):
                        full = v
            # 5-candidate max
            lad = [B((1, j), t, w) for j in range(1, t + 1) if B((1, j), t, w) < p4]
            cand = []
            if lad:
                cand.append(max(lad))
            if t >= 3 and B((2, 3), t, w) < p4:
                cand.append(B((2, 3), t, w))
            if t >= 4 and B((2, 4), t, w) < p4:
                cand.append(B((2, 4), t, w))
            cand.append(B((3, 3), t, w))
            cand.append(B((1, 1, 3), t, w))
            red = max(cand)
            if full != red:
                ok = False
            races += 1
    gate("G7a Theorem R5 full enumeration == 5-candidate max (t=3..9, w=4..8)", ok,
         "%d races" % races)

    # (b) 7-candidate (BT4) max == 5-candidate max, wide grid
    ok = True
    npts = 0
    for t in range(3, 46):
        for w in range(4, 29):
            p4 = Phi(4, t, w)
            lad = [B((1, j), t, w) for j in range(1, t + 1) if B((1, j), t, w) < p4]
            c7 = []
            if lad:
                c7.append(max(lad))
            if t >= 3 and B((2, 3), t, w) < p4:
                c7.append(B((2, 3), t, w))
            if t >= 4 and B((2, 4), t, w) < p4:
                c7.append(B((2, 4), t, w))
            if t >= 5 and B((2, 5), t, w) < p4:
                c7.append(B((2, 5), t, w))
            if B((3, 3), t, w) < p4:
                c7.append(B((3, 3), t, w))
            if B((1, 1, 3), t, w) < p4:
                c7.append(B((1, 1, 3), t, w))
            if B((1, 1, 1, 2), t, w) < p4:
                c7.append(B((1, 1, 1, 2), t, w))
            c5 = []
            if lad:
                c5.append(max(lad))
            if t >= 3 and B((2, 3), t, w) < p4:
                c5.append(B((2, 3), t, w))
            if t >= 4 and B((2, 4), t, w) < p4:
                c5.append(B((2, 4), t, w))
            if B((3, 3), t, w) < p4:
                c5.append(B((3, 3), t, w))
            if B((1, 1, 3), t, w) < p4:
                c5.append(B((1, 1, 3), t, w))
            a = max(c7) if c7 else None
            b = max(c5) if c5 else None
            if a != b or a is None:
                ok = False
            npts += 1
    gate("G7b BT4 7-candidate max == 5-candidate max (t=3..45, w=4..28)", ok, "%d pts" % npts)

    # ---------------- G8: winner map + minimality observation ----------------
    hist = {}
    j4dist = {}
    for t in range(3, 51):
        for w in range(4, 17):
            p4 = Phi(4, t, w)
            entries = {}
            lad = [(B((1, j), t, w), j) for j in range(1, t + 1) if B((1, j), t, w) < p4]
            if lad:
                entries["L4"] = max(v for v, _ in lad)
                j4 = min(j for v, j in lad if v == entries["L4"])
                j4dist[j4] = j4dist.get(j4, 0) + 1
            if t >= 3 and B((2, 3), t, w) < p4:
                entries["(2,3)"] = B((2, 3), t, w)
            if t >= 4 and B((2, 4), t, w) < p4:
                entries["(2,4)"] = B((2, 4), t, w)
            if B((3, 3), t, w) < p4:
                entries["(3,3)"] = B((3, 3), t, w)
            if B((1, 1, 3), t, w) < p4:
                entries["(1,1,3)"] = B((1, 1, 3), t, w)
            # unique argmax among 5 (observation: cross-tie structure)
            mx = max(entries.values())
            winners = [k for k, v in entries.items() if v == mx]
            for k in winners:
                hist[k] = hist.get(k, 0) + 1
    need5 = {"L4", "(2,3)", "(2,4)", "(3,3)", "(1,1,3)"}
    ok = need5.issubset(set(hist))
    gate("G8 winner map: all 5 candidates win somewhere (t=3..50, w=4..16)", ok,
         "histogram=%s j4dist=%s" % (json.dumps(hist, sort_keys=True), json.dumps(j4dist, sort_keys=True)))

    elapsed = time.time() - t0
    all_pass = not FAILS
    print()
    print("ALL GATES PASS" if all_pass else "GATES FAILED: %s" % FAILS)
    print("elapsed: %.1f s" % elapsed)
    out = {
        "kit": "caps-bt4-five-candidates-20261230",
        "item": "K8171",
        "status": "ALL GATES PASS" if all_pass else "FAIL",
        "theorem": "R5: tier max (d>=2, below Phi(4)) = max{L4, B(2,3), B(2,4), B(3,3), B(1,1,3)} (below terms)",
        "identities": {
            "J-A": "S(2,4)-S(2,5) = 2C(N-5,t-1)+(t-2)C(N-5,t-2)+C(N-2,t-1)+1 > 0  => B(2,5) <= B(2,4)",
            "J-B": "4S(1,1,3)-3S(1,1,1,2) = 5C(N-4,t-1)+5(t-2)C(N-4,t-2)+4(t-3)C(N-4,t-3)-29 >= 46  => B(1,1,1,2) <= B(1,1,3)",
            "J-C": "5S(1,1,3)-3S(2,5) = 18C(N-5,t)+(9t+28)C(N-5,t-1)+(16t+2)C(N-5,t-2)+(6t+4)C(N-5,t-3)+2tC(N-5,t-4)-18w+9t+62 > 0  => B(2,5) <= B(1,1,3)"
        },
        "corollaries": [
            "B(2,5) < Phi(4) always (t>=5) [new, via J-C + K8169 I-D]",
            "B(2,5) <= B(2,4) (t>=5) [via J-A]",
            "spine (d>=5 side, value Phi(5)) <= B(1,1,3) - 6 [K8169 GSL(4) + J-B]"
        ],
        "gates": GATES,
        "winner_histogram": hist,
        "landing_rung_distribution": j4dist,
        "elapsed_seconds": round(elapsed, 1),
    }
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as f:
            json.dump(out, f, indent=1, sort_keys=True)
        print("wrote %s" % sys.argv[1])
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
