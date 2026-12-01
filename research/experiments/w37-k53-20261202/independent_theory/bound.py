"""The f >= q extension of Theorem C: the arithmetic core.

Theorem C (R1) gives, for a blocking set C inside D(x,y) u Z with
f = |C n Z| and f <= q-1:   |C| >= q^2 + q - 1 + f .

This script evaluates the bound that survives past f = q-1:

  Proposition I (PROVED).  Each z in Z is collinear with exactly one point
  p(z) of L, that point lies in P = L \\ {x,y}, and the fibres Z_p (size q^2)
  are disjoint.  Hence  k := #{p in P : p not in C} <= min(floor(f/q), q-1).

  Proposition II (PROVED).  In component K_{q,q}(U_t,W_t) put
  i_t = |U_t \\ C|, j_t = |W_t \\ C|; then i_t * j_t <= f.

  ==>   |C| >= max(0, q-1-k) + q * (2q - h(f)) + f ,
        h(f) = max{ i+j : 0<=i,j<=q, i*j<=f } = min(2q, max(q, f+1)) .

  The tempting extra constraint "i>=1 ==> j<=q-1" is FALSE (see PROOF.md
  Lemma P and verify_extremal.py); with it one would get f0 = 30 at q = 7
  instead of the correct f0 = 14.

Theorem N2 of PROOF.md sharpens f = q by one further point:
|C| >= q^2+q-1 (not q^2+q-2) when f = q, because the equality case forces the
star configuration and then C n W = empty leaves the q GQ lines through y
unblocked.  That does not change f0 (the counting bound already excludes f=q),
but it removes the value q^2+q-2 from the whole profile.

Output: bound.json
"""
from __future__ import annotations

import json


def admissible(f, q):
    """(i,j) with i*j <= f, 0 <= i,j <= q.  The extra rigidity constraints
    "i>=1 ==> j<=q-1" are FALSE (verify_extremal.py S2: a_t(z)=a_t(z') for all t
    is realised by the q points of R_z^perp, which include two points of the
    same fibre), so they are not imposed."""
    out = []
    for i in range(0, q + 1):
        for j in range(0, q + 1):
            if i * j <= f:
                out.append((i, j))
    return out


def h_of(f, q):
    adm = admissible(f, q)
    best = max(adm, key=lambda ij: ij[0] + ij[1])
    return best[0] + best[1], best


def h_theoremC(f, q):
    """The h used by Theorem C: only i*j <= f (no rigidity)."""
    best, arg = -1, None
    for i in range(q + 1):
        for j in range(q + 1):
            if i * j <= f and i + j > best:
                best, arg = i + j, (i, j)
    return best, arg


def bound(f, q):
    """Theorem J lower bound for |C|."""
    k = min(f // q, q - 1)
    h, _ = h_of(f, q)
    comp = 2 * q - h
    if comp < 0:
        comp = 0
    return max(0, q - 1 - k) + q * comp + f


def bound_theoremC(f, q):
    """Theorem C's bound with the same base-line/projection bookkeeping but
    WITHOUT the rigidity (valid only for f <= q-1; shown for comparison)."""
    k = min(f // q, q - 1)
    h, _ = h_theoremC(f, q)
    comp = max(0, 2 * q - h)
    return max(0, q - 1 - k) + q * comp + f


def first_gap(q, kmax, target):
    """Smallest f with bound(f) <= target (i.e. f not excluded for a
    blocking set of size target).  Returns None if all f <= kmax excluded."""
    for f in range(0, kmax + 1):
        if bound(f, q) <= target:
            return f
    return None


def main():
    OUT = {}
    for q in (3, 5, 7):
        TAB = []
        for f in range(0, 3 * q + 2):
            h, arg = h_of(f, q)
            hC, argC = h_theoremC(f, q)
            TAB.append({
                "f": f,
                "k_max": min(f // q, q - 1),
                "h": h, "h_arg": list(arg), "h_theoremC": hC,
                "h_arg_theoremC": list(argC),
                "components": q * max(0, 2 * q - h),
                "bound_ThmJ": bound(f, q),
                "bound_ThmC_extrapolated": bound_theoremC(f, q),
                "linear_extrapolation": q * q + q - 1 + f,
            })
        OUT[f"q{q}"] = {
            "q": q, "q2_plus_q_minus_1": q * q + q - 1,
            "table": TAB,
            "f_star_drop": q,      # first f where the bound is below q^2+q-1+f
        }
        print(f"=== q = {q} : q^2+q-1 = {q*q+q-1} ===")
        print("  f   k   h  (i,j)  comp   ThmJ    ThmC*  linear")
        for t in TAB:
            print(f"  {t['f']:2d}  {t['k_max']}   {t['h']:2d} "
                  f"{str(tuple(t['h_arg'])):7s} {t['components']:4d} "
                  f"{t['bound_ThmJ']:5d} {t['bound_ThmC_extrapolated']:6d} "
                  f"{t['linear_extrapolation']:6d}")
        print()

    # ---- the q = 7 conditional statement -------------------------------
    q = 7
    T = 53
    fails = [f for f in range(0, T + 1) if bound(f, q) <= T]
    f0 = (min(fails) if fails else T + 1)
    q7 = {
        "target": T,
        "q2_plus_q_minus_1": q * q + q - 1,
        "f_not_excluded": fails,
        "f0_proved": f0,
        "statement": (f"if a blocking set of size {T} exists in W(3,7), then "
                      f"it has at least {f0} points outside every one of the "
                      f"11200 double planes"),
        "bound_at_f0": bound(f0, q),
        "bound_at_f0_minus_1": bound(f0 - 1, q),
        "cap_on_c_D": T - f0,
        "mean_c_D": round(T * 2968 / 11200, 4),
        "sum_c_D": T * 2968,
    }
    OUT["q7_conditional"] = q7
    print("=== q = 7, target 53 ===")
    print(json.dumps(q7, indent=1)[:2000])

    # full table of excluded / not excluded up to 53
    print("\n  f : ThmJ bound : excluded for |C|=53 ?")
    for f in range(0, 54):
        b = bound(f, q)
        print(f"  {f:2d} : {b:5d} : {'yes' if b > T else 'NO'}")

    with open("bound.json", "w", encoding="utf-8") as fh:
        json.dump(OUT, fh, indent=1)
    print("\nwrote bound.json")


if __name__ == "__main__":
    main()
