#!/usr/bin/env python3
"""verify_even_rows.py - FULL EVEN-ROW LAW of T_s (s odd), K3721 candidate.

LAW (fixed on s=9..17 probes; s=19,21 are PURE HOLDOUT and pass):

For s odd, even m with 2 <= m <= s+1, let
  cls = 'EF'   if m % 4 == (s+1) % 4   (top row m_top = s+1)
  cls = 'MI'   if m % 4 == (s-1) % 4   (top row m_top = s-1)
and exception columns
  Exc(m) = { (s-3-m)/2, (s-3-m)/2 - 2, ... } intersect [1, inf).

Then row T_s(m, j, .) equals:
  - at j in Exc(m):  ECHO(s - 1 - j + [j odd], 0)  (m-independent!)
  - otherwise the class-top pattern:
      EF top:  j <= s: odd j ECHO((s-1)-2*floor((j-1)/2), 0),
                      even j FIT((s-1)-2*floor((j-1)/2), 0),
               j > s:  PURE (m+j)%2   (j_max = s)
      MI top:  j <= s-1: odd j PURE 1,
                      even j ECHO((s-1)-2*floor((j+1)/2), 0),
               j > s-1: PURE (m+j)%2  (j_max = s-1)

EMPIRICAL VERIFICATION ONLY (engine pin 447f639d)."""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def rowvals(m, j, zmax, s):
    return {z: H(m + 2 * j + z - s, tuple([m] + [1] * j), z)
            for z in range(max(0, s - m - 2 * j), zmax + 1)}


def is_echo(vals, h, sg):
    return all(vals[z] == (2 if z <= h and (z - h) % 2 == 0
                            else (0 if z <= h else sg)) for z in vals)


def is_fit(vals, h, sg):
    two = [z for z, v in vals.items() if v == 2]
    return two == [h] and all(vals[z] == (1 ^ sg if z < h else sg)
                              for z in vals if z != h)


def is_pure(vals, sg):
    return all(v == sg for v in vals.values())


def exc_set(m, s):
    out = set()
    j = (s - 3 - m) // 2
    while j >= 1:
        out.add(j)
        j -= 2
    return out


def verify_even_row_law(s, zmax=40):
    BAD = 0
    CHK = 0

    def bad(msg):
        nonlocal BAD
        BAD += 1
        if BAD <= 15:
            print(f"  BAD s={s}: {msg}")

    for m in range(2, s + 2, 2):
        ef = (m % 4 == (s + 1) % 4)
        exc = exc_set(m, s)
        for j in range(1, s + 3):
            vals = rowvals(m, j, zmax, s)
            if not vals:
                continue
            CHK += 1
            sg = (m + j) % 2
            if j in exc:
                h = s - 1 - j + (1 if j % 2 == 1 else 0)
                if not is_echo(vals, h, sg):
                    bad(f"m={m} j={j} (exc): not ECHO({h},0); {sorted(vals.items())[:8]}")
                continue
            if ef:
                if j > s:
                    if not is_pure(vals, sg):
                        bad(f"m={m} j={j}: not PURE({sg}) beyond j_max=s")
                    continue
                h = (s - 1) - 2 * ((j - 1) // 2)
                if j % 2 == 1:
                    if not is_echo(vals, h, sg):
                        bad(f"m={m} j={j}: not ECHO({h},0)")
                else:
                    if not is_fit(vals, h, sg):
                        bad(f"m={m} j={j}: not FIT({h},{sg})")
            else:
                if j > s - 1:
                    if not is_pure(vals, sg):
                        bad(f"m={m} j={j}: not PURE({sg}) beyond j_max=s-1")
                    continue
                if j % 2 == 1:
                    if not is_pure(vals, 1):
                        bad(f"m={m} j={j}: not PURE(1)")
                else:
                    h = (s - 1) - 2 * ((j + 1) // 2)
                    if not is_echo(vals, h, sg):
                        bad(f"m={m} j={j}: not ECHO({h},0)")
    return CHK, BAD


def main():
    print("### FULL EVEN-ROW LAW (s odd): class tops + waterfall exceptions")
    print("### s=9..17 in-sample (law fixed there), s=19,21 PURE HOLDOUT")
    tot = 0
    for s in [9, 11, 13, 15, 17, 19, 21]:
        chk, bad = verify_even_row_law(s)
        tot += bad
        print(f"s={s}: cells={chk} BAD={bad}")
    print("ALL PASS" if tot == 0 else "FAILURES")


if __name__ == "__main__":
    main()
