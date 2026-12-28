#!/usr/bin/env python3
"""verify_even_lines.py - UNIFIED EVEN-t LINE LAW verification for the
(m,b,1^j) family on lines c=j-t, t in {4, 6, 8, 10} (t=10 pure holdout).

LAW (empirical, raised from the c=j-8 probe + c=j-6 confirmation;
K3713 is the odd-t counterpart c=j-7). Line c=j-t, t EVEN.
Cell C(b,m,j,z) = H(m+b+2j+z-t, (m,b,1^j), z), m>=b>=1, sigma=(m+b+j)%2.

Row map (fixed b,m; j = column):
 (L) LEFT region b+m <= t:      z0 = (t-1) + ((b+m)%2),
                                 j_max = (t-1) + [b+m == t+3 (mod 4)].
 (LT) LEFT TRANSITION b+m = t+1: j=0 PURE, j_max = t-1.
 (H) DEAD HOLE m-b in [max(0,t+2-2b), t-2] (b>=2): PURE for all j.
 (R) RIGHT region m-b >= t-1:   z0 = m-b-1,
        heads h(j) = z0 - 2*floor(j/2)      for j <= t   (slow/paired),
        heads h(j) = z0 - 2j + t           for j >= t   (fast, UNIVERSAL
                                 transition j_f = t, unlike odd-t lines
                                 where K3713 found row-dependent j_f),
        j_max = floor((z0+t)/2), PURE beyond.
        Row typing (secondary): misfire P-interleaved iff z0=t-2,
        ECHO pairs iff z0=t-1, E/F alternating iff z0=t, FIT pairs iff
        z0>=t+1.
No upper band edge in m (right region unbounded; S_{t+1} oracle ALIVE
by the K3716 alternation law, t even -> t+1 odd).

VERIFIED HERE: (1) hole PURE-ness, (2) right-region head law (2 at
h(j) for j<=j_max, no 2 beyond, PURE beyond j_max), (3) z0 formulas,
(4) j_max formulas, (5) left z0/j_max, (6) unboundedness spot checks.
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


def max2z(vals):
    """max z with value 2, or None"""
    best = None
    for z, v in vals.items():
        if v == 2:
            if best is None or z > best:
                best = z
    return best


def is_pure(b, m, j, vals):
    sg = (m + b + j) % 2
    return all(v == sg for v in vals.values())


def verify_line(t, bmax=8, mmax=None, jcap=26, zmax=70):
    if mmax is None:
        mmax = bmax + 42
    BAD = 0
    CHK = 0

    def bad(msg):
        nonlocal BAD
        BAD += 1
        if BAD <= 25:
            print(f"  BAD t={t}: {msg}")

    for b in range(1, bmax + 1):
        for m in range(b, mmax + 1):
            d = m - b
            s = m + b
            hole_lo = max(0, t + 2 - 2 * b)
            hole_hi = t - 2
            # classify row region
            if hole_lo <= d <= hole_hi:
                region = "H"
            elif d >= t - 1:
                region = "R"
            elif s <= t:
                region = "L"
            elif s == t + 1:
                region = "LT"
            else:
                region = "L"  # s between t+2 and ... can't happen if hole covers
                # sanity: for b=1 hole empty, s>=t+2 -> d>=t-1 -> R. ok.
            jm_pred = None
            z0_pred = None
            if region == "H":
                jm_pred = -1  # dead
            elif region == "R":
                z0_pred = d - 1
                jm_pred = (z0_pred + t) // 2
            elif region == "L":
                z0_pred = (t - 1) + (s % 2)
                jm_pred = (t - 1) + (1 if (s - (t + 3)) % 4 == 0 else 0)
            elif region == "LT":
                z0_pred = None
                jm_pred = t - 1
            # verify columns
            jm_actual = None
            for j in range(0, jcap + 1):
                vals = rowvals(b, m, j, zmax, t)
                if not vals:
                    continue
                CHK += 1
                pure = is_pure(b, m, j, vals)
                if pure:
                    continue
                jm_actual = j
                # alive row: check head
                if region == "H":
                    bad(f"hole row (b={b},m={m}) alive at j={j}")
                    continue
                if region == "R":
                    h = (z0_pred - 2 * (j // 2)) if j <= t else (z0_pred - 2 * j + t)
                    if j > jm_pred:
                        bad(f"R (b={b},m={m}) alive at j={j} > jm_pred {jm_pred}")
                    if max2z(vals) != h:
                        bad(f"R (b={b},m={m}) j={j}: head {max2z(vals)} != h {h}")
                elif region == "L":
                    if j == 0:
                        if max2z(vals) != z0_pred:
                            bad(f"L (b={b},m={m}) j=0: z0 {max2z(vals)} != {z0_pred}")
                    if j > jm_pred:
                        bad(f"L (b={b},m={m}) alive at j={j} > jm_pred {jm_pred}")
                elif region == "LT":
                    if j == 0:
                        bad(f"LT (b={b},m={m}) j=0 not PURE")
                    if j > jm_pred:
                        bad(f"LT (b={b},m={m}) alive at j={j} > jm_pred {jm_pred}")
            # j_max check (only if we scanned past jm_pred)
            if jm_actual is not None and jm_pred is not None and jm_pred >= 0:
                if jm_actual != jm_pred and jm_actual < jcap:
                    bad(f"(b={b},m={m}) region {region}: jm_actual {jm_actual} != jm_pred {jm_pred}")
            elif jm_actual is None and jm_pred is not None and jm_pred >= 0 and jm_pred < jcap:
                bad(f"(b={b},m={m}) region {region}: dead but predicted jm={jm_pred}")
    return CHK, BAD


def unbounded_spot(t, mmax=60):
    """b=1, m up to mmax: right-region law must hold with z0=m-2.
    Misfire row (z0=t-2, m-b=t-1): PURE at even j, head at odd j."""
    BAD = 0
    for m in [max(4, t), t + 2, t + 4, mmax // 2, mmax]:
        if m < 1:
            continue
        z0 = m - 2
        jm = (z0 + t) // 2
        misfire = (z0 == t - 2)
        for j in range(0, min(jm, 40) + 1):
            vals = rowvals(1, m, j, z0 + 20, t)
            if misfire and j % 2 == 0:
                if not is_pure(1, m, j, vals):
                    BAD += 1
                    print(f"  BAD unbounded t={t} m={m} j={j}: misfire even-j not PURE")
                continue
            h = (z0 - 2 * (j // 2)) if j <= t else (z0 - 2 * j + t)
            if max2z(vals) != h:
                BAD += 1
                if BAD <= 5:
                    print(f"  BAD unbounded t={t} m={m} j={j}: head {max2z(vals)} != {h}")
        # beyond j_max: pure
        for j in range(jm + 1, min(jm + 3, 44)):
            vals = rowvals(1, m, j, z0 + 20, t)
            if not is_pure(1, m, j, vals):
                BAD += 1
                print(f"  BAD unbounded t={t} m={m}: alive at j={j} > jm {jm}")
    return BAD


if __name__ == "__main__":
    total_bad = 0
    for t in [4, 6, 8, 10]:
        chk, bad = verify_line(t)
        ub_bad = unbounded_spot(t)
        total_bad += bad + ub_bad
        print(f"t={t}: cells-checked={chk} row-map/head-law BAD={bad} unbounded BAD={ub_bad}")
    print("ALL PASS" if total_bad == 0 else f"FAILED ({total_bad} bad)")
