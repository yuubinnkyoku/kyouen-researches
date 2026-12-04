# Core library: coverage_set (integer sparse-row columns hit by circles
# through 3 stones, Fraction-exact) and family_windows (survival window of a
# translation family). Used by cascade.py / cascade_stats.py / gen_compact.py.
from fractions import Fraction
import math
from check_pattern import circle_through

def stones_of(rows):
    return [(c, r) for r, cols in enumerate(rows) for c in cols]

def sparse_row(rows):
    sizes = [len(r) for r in rows]
    return sizes.index(min(sizes))

def coverage_set(rows):
    stones = stones_of(rows)
    sr = sparse_row(rows)
    C = set()
    n = len(stones)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                p1, p2, p3 = stones[i], stones[j], stones[k]
                if (p2[0]-p1[0])*(p3[1]-p1[1]) == (p3[0]-p1[0])*(p2[1]-p1[1]):
                    continue
                circ = circle_through(p1, p2, p3)
                if circ is None: continue
                Dc, Ec, Fc = circ
                b = Fraction(sr*sr) + Ec*sr + Fc
                disc = Dc*Dc - 4*b
                if disc < 0: continue
                s = isqrt_frac(disc)
                if s is None: continue
                for r in ((-Dc + s)/2, (-Dc - s)/2):
                    if r.denominator == 1: C.add(int(r))
    return C

def isqrt_frac(disc):
    num, den = disc.numerator, disc.denominator
    s1 = math.isqrt(num)
    if s1*s1 != num: return None
    s2 = math.isqrt(den)
    if s2*s2 != den: return None
    return Fraction(s1, s2)

def family_windows(shape, max_m=30):
    """shape: canonical rows with min column 0. Returns {m: [a...]} where
    translate-by-a is maximal on 3xm (safety assumed verified separately
    for reps; translation-invariant)."""
    rows = [list(r) for r in shape]
    sr = sparse_row(rows)
    C = coverage_set(rows)
    Cs = C | set(rows[sr])
    lo, hi = 0, max(max(r) for r in rows)
    win = {}
    for m in range(3, max_m + 1):
        for a in range(0, m - hi):
            if all((c - a) in Cs for c in range(0, m)):
                win.setdefault(m, []).append(a)
    return win
