#!/usr/bin/env python3
"""probe_two_value.py - TWO-VALUE FAMILY T_s master-structure probe.

REFRAMING DISCOVERY (from the K3718/K3719 line classifiers): the b=1
rows of the (m,b,1^j) line c=j-t are exactly the two-value family
T_{t+1}(m, j+1, z), where
    T_s(m, j, z) = H(m + 2j + z - s, (m, 1^j), z),  m >= 1, j >= 0.
T_s is bracketed by the PROVED master theorems:
  j=0 column: single token = S_s (K3716),
  m=1 row: all-ones 1^{j+1} = A_{s+1} (K3717).
So T_s is the inductive backbone for the full line proofs.

CLAIMED EMPIRICAL LAW (s ODD), for rows m >= s-1 (the RIGHT part;
rows 2 <= m <= s-2 are the finite irregular LEFT part):
  - unbounded in m (no band edge);
  - j=0: the S_s column (K3716, proved - not re-verified here);
  - j >= 1, row typing by m:
      m >= s+2: FIT rows   (FIT(h, sg): 1^sg below h, 2 at h, sg above)
      m = s+1:  E/F alternating (odd j: ECHO(h,0), even j: FIT(h,sg))
      m = s:    ECHO-pair rows   (ECHO(h,0) at every j>=1)
      m = s-1:  misfire rows     (odd j PURE, even j ECHO(h,0))
  - UNIFORM head law (j >= 1):
      head(j) = m - 2*floor((j+1)/2)   for j <= s,
      head(j) = m - 2j + s - 1         for j >= s,
  - j_max = floor((m+s-1)/2), PURE beyond.
  MECHANISM: fast transition j_f = s coincides exactly with the A_{s+1}
  oracle death at k = s+1 (k = j+1; A_{s+1} even t: dead k >= t = s+1).

CLAIMED (s EVEN): bounded - rows m >= s+2 dead (all PURE).

EMPIRICAL PROBE ONLY. Engine pin 447f639d."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def rowvals(m, j, zmax, s):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + 2 * j + z - s
        if R < 0:
            continue
        vals[z] = H(R, tuple([m] + [1] * j), z)
    return vals


def is_pure(m, j, vals):
    sg = (m + j) % 2
    return all(v == sg for v in vals.values())


def max2z(vals):
    best = None
    for z, v in vals.items():
        if v == 2 and (best is None or z > best):
            best = z
    return best


def head_pred(m, j, s):
    if j <= s:
        return m - 2 * ((j + 1) // 2)
    return m - 2 * j + s - 1


def is_echo(vals, h, sg):
    return all(
        vals[z] == (2 if (z <= h and (z - h) % 2 == 0) else (0 if z <= h else sg))
        for z in vals)


def is_fit(vals, h, sg):
    two = [z for z, v in vals.items() if v == 2]
    return two == [h] and all(
        vals[z] == (1 ^ sg if z < h else sg) for z in vals if z != h)


def verify_odd_s(s, mmax=40, jcap=24, zmax=60):
    """s odd: verify head law, typing, j_max, unboundedness for m>=s-1."""
    BAD = 0
    CHK = 0

    def bad(msg):
        nonlocal BAD
        BAD += 1
        if BAD <= 20:
            print(f"  BAD s={s}: {msg}")

    for m in range(s - 1, mmax + 1):
        jm_pred = (m + s - 1) // 2
        for j in range(1, jcap + 1):
            vals = rowvals(m, j, zmax, s)
            if not vals:
                continue
            CHK += 1
            sg = (m + j) % 2
            pure = is_pure(m, j, vals)
            if j > jm_pred:
                if not pure:
                    bad(f"m={m} alive at j={j} > jm_pred {jm_pred}")
                continue
            if pure:
                if not (m == s - 1 and j % 2 == 1):
                    bad(f"m={m} PURE at j={j} (<= jm_pred {jm_pred})")
                continue
            h = head_pred(m, j, s)
            if max2z(vals) != h:
                bad(f"m={m} j={j}: head {max2z(vals)} != pred {h}")
                continue
            if m >= s + 2:
                if not is_fit(vals, h, sg):
                    bad(f"m={m} j={j}: not FIT({h},{sg})")
            elif m == s + 1:
                ok = is_echo(vals, h, sg) if j % 2 == 1 else is_fit(vals, h, sg)
                if not ok:
                    bad(f"m={m} j={j}: not E/F pattern")
            elif m == s:
                if not is_echo(vals, h, sg):
                    bad(f"m={s} j={j}: not ECHO({h},0)")
            elif m == s - 1:
                if j % 2 == 0 and not is_echo(vals, h, sg):
                    bad(f"m={s-1} j={j}: not ECHO({h},0)")
    return CHK, BAD


def verify_even_s(s, mmax=40, jcap=24, zmax=60):
    """s even: rows m >= s+2 dead."""
    BAD = 0
    CHK = 0

    def bad(msg):
        nonlocal BAD
        BAD += 1
        if BAD <= 20:
            print(f"  BAD s={s}: {msg}")

    for m in range(2, mmax + 1):
        for j in range(0, jcap + 1):
            vals = rowvals(m, j, zmax, s)
            if not vals:
                continue
            CHK += 1
            if m >= s + 2 and not is_pure(m, j, vals):
                bad(f"m={m} (>= s+2={s+2}) alive at j={j}")
    return CHK, BAD


if __name__ == "__main__":
    print("### s ODD: uniform head law + typing + unbounded (s-1 <= m <= 40, j>=1)")
    for s in [5, 7, 9, 11]:
        chk, bad = verify_odd_s(s)
        print(f"s={s}: cells={chk} BAD={bad}")
    print()
    print("### s EVEN: bounded (rows m >= s+2 dead)")
    for s in [6, 8, 10]:
        chk, bad = verify_even_s(s)
        print(f"s={s}: cells={chk} BAD={bad}")
