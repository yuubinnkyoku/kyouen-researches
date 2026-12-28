#!/usr/bin/env python3
"""verify_odd_lines.py - ODD-t line classifier verification for lines
c=j-t, t in {5, 7, 9} (t=7 re-verifies K3713's holdout-fitted formulas;
t=5 and t=9 are the generalization test).

GENERALIZED ODD-t CLASSIFIER (from K3713, t=7):
- BAND: m in [max(b,2), b+t+1]; outside: PURE for all j (dead).
- z0 = (b+t) - |m-t| if that is >= t-1, else (t-1) + ((b+m)%2).
- j_max:
  * (b,m)=(1,2): t=3(4) -> (t-1)/2  [A_{t+2} = 1(4): dead k>=(t+3)/2];
    t=1(4) -> ALIVE FOREVER within caps [A_{t+2} = 3(4): alive half-line,
    K3717]. (t=7: 3; t=5, t=9: alive.)
  * m < t and z0 = t-1 (left floor rows): (t+1)/2.
  * m <= t: floor(z0/2)+2;  m >= t+1: floor(z0/2)+3.
MECHANISM (hypothesis): odd t -> S_{t+1} even -> DEAD oracle (K3716
alternation law) -> bounded band; even t -> alive oracle -> unbounded
right region (verify_even_lines.py).

EMPIRICAL VERIFICATION, NOT A PROOF. Engine pin 447f639d."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def rowvals(b, m, j, zmax, t):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + b + 2 * j + z - t
        if R < 0:
            continue
        vals[z] = H(R, tuple(sorted((m, b) + (1,) * j, reverse=True)), z)
    return vals


def is_pure(b, m, j, vals):
    sg = (m + b + j) % 2
    return all(v == sg for v in vals.values())


def max2z(vals):
    best = None
    for z, v in vals.items():
        if v == 2 and (best is None or z > best):
            best = z
    return best


def verify_line(t, bmax=6, mmax=40, jcap=18, zmax=50):
    BAD = 0
    CHK = 0

    def bad(msg):
        nonlocal BAD
        BAD += 1
        if BAD <= 25:
            print(f"  BAD t={t}: {msg}")

    for b in range(1, bmax + 1):
        for m in range(2, mmax + 1):
            if m < b:
                continue
            in_band = (m >= max(b, 2)) and (m <= b + t + 1)
            cand = (b + t) - abs(m - t)
            if cand >= t - 1:
                z0_pred = cand
            else:
                z0_pred = (t - 1) + ((b + m) % 2)
            if (b, m) == (1, 2):
                if t % 4 == 3:
                    jm_pred = (t - 1) // 2
                else:
                    jm_pred = None  # alive forever (no death predicted)
            elif m < t and z0_pred == t - 1:
                jm_pred = (t + 1) // 2
            elif m <= t:
                jm_pred = z0_pred // 2 + 2
            else:
                jm_pred = z0_pred // 2 + 3
            jm_actual = None
            for j in range(0, jcap + 1):
                vals = rowvals(b, m, j, zmax, t)
                if not vals:
                    continue
                CHK += 1
                if is_pure(b, m, j, vals):
                    continue
                jm_actual = j
                if not in_band:
                    bad(f"outside-band row (b={b},m={m}) alive at j={j}")
                    continue
                if j == 0 and max2z(vals) != z0_pred:
                    bad(f"(b={b},m={m}) j=0: z0 {max2z(vals)} != pred {z0_pred}")
            if not in_band:
                continue
            if jm_pred is None:
                if jm_actual is None:
                    bad(f"(b={b},m={m}) predicted alive-forever but dead")
                continue
            if jm_actual is None:
                if jm_pred < jcap:
                    bad(f"(b={b},m={m}) dead but predicted jm={jm_pred} (z0={z0_pred})")
            elif jm_actual != jm_pred and jm_actual < jcap and jm_pred < jcap:
                bad(f"(b={b},m={m}) jm_actual {jm_actual} != jm_pred {jm_pred} (z0={z0_pred})")
    return CHK, BAD


if __name__ == "__main__":
    import subprocess
    for t in [5, 7, 9]:
        chk, bad = verify_line(t)
        print(f"t={t}: cells={chk} BAD={bad}")
