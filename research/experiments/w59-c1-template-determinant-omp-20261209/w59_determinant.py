#!/usr/bin/env python3
"""W59: identify D(k) and prove the restricted C1 template condition.

Model.  p odd prime, h=(p-1)//2, A=(p+1)//4 (p == 3 mod 4), point t has
y=t^2 mod p, and q(t) = (t^2 - y)/p = floor(t^2/p).  Write u = t-h-1 for a
"high" literal (s=+1) and u = -1-w for a "low" literal (s=-1), so that
t = h+1+u.  Then

    t^2 = (h+1)^2 + 2(h+1)u + u^2 = (p+1)A + 2(h+1)u + u^2,

and because t^2 - y = q(t) p,

    y = u^2 + u - A + p*(A + u - q(t))   =>   eps(u) = q(t)-A-u in {0,1},
    eps(u) = 1  <=>  u^2+u >= p-A  (for |u| small).

No-carry regime: eps(u)=0 for every offset in the window, i.e.
u^2+u < p-A.  The maximum |u| that a clause of the template can use is
max(W, k).  Increasing u^2+u, the binding worst case at the top is u=k>W,
so the regime holds iff k^2+k < p-A, i.e. (2k+1)^2 < 3p.

In that regime y = u^2+u-A exactly (an integer, no reduction), so the four
points (t_i, y_i) lie on the parabola y = u^2+u-A with t_i = h+1+u_i.
Four points on a parabola are concyclic iff their y-values lie on a common
quadratic in t, i.e. iff the signed sum of their *x-coordinates-as-roots*
vanishes: sum_i s_i (2u_i+1) = 0  <=>  sum_i s_i t_i = 0 (mod p, actually
exactly, since |sum s_i t_i| < p).  This is exactly the template predicate
`window_model`.  Hence on any window with (2k+1)^2 < 3p, the actual edge
clause set equals the template clause set.

Conversely, when a carry appears (eps(u)=1 for some u), the point is lifted
by p in y and the exact determinant need not vanish even though the integer
signed sum does; the template then has strictly more clauses than the
actual CNF (only_model>0, only_actual=0 as measured by W57).
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
W57 = HERE.parent / "w57-c1-c2-attack-omp-20261206"
sys.path.insert(0, str(W57))
from lib import h_of, mstar, mus, window_model  # noqa: E402


def eps(p: int, u: int) -> int:
    A = (p + 1) // 4
    return 1 if u * u + u >= p - A else 0


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def exact_det(ts, p):
    """Integer 4x4 concyclicity determinant of points (t, t^2 mod p)."""
    pts = [(t, (t * t) % p) for t in ts]
    x0, y0 = pts[0]
    rows = [(x - x0, y - y0, (x * x + y * y) - (x0 * x0 + y0 * y0)) for x, y in pts[1:]]
    (a, b, c), (d, e, f), (g, hh, i) = rows
    return a * (e * i - f * hh) - b * (d * i - f * g) + c * (d * hh - e * g)


def core_span(k, W):
    """Max |u| used by any clause of one deletion-minimal UNSAT core of F(k,W)."""
    C = mus(window_model(k, W))
    span = 0
    for cl in C:
        for lit in cl:
            w = abs(lit) - 1
            # high literal sign>0 -> u=w ; low literal -> u=-1-w
            span = max(span, w if lit < 0 else w + 1)
    return C, span


def s_of_k(k):
    """s(k) = max offset magnitude (high side) needed by the core."""
    m = mstar(k)
    W = m["W"]
    C, span = core_span(k, W)
    # high literal -(w+1) means u=w (sign +1); low +(w+1) means u=-1-w
    hi = max([abs(l) - 1 for cl in C for l in cl if l < 0] + [0])
    lo = max([abs(l) for cl in C for l in cl if l > 0] + [0])  # |-1-w| = w+1
    return W, len(C), hi, lo, span


def p0_of_k(k, s=None):
    """Smallest p with the no-carry regime holding for all used heights.

    Every used height w (high offset u=w, low offset u=-1-w) has the same
    binding value u^2+u = w^2+w.  A carry appears at height w iff
    w^2+w >= p - (p+1)//4.  The largest used height is s = max(k, W).
    Return the smallest p for which s^2+s < p-(p+1)//4.
    """
    if s is None:
        s = max(k, mstar(k)["W"])
    p = 1
    while not (s * s + s < p - (p + 1) // 4):
        p += 1
    return p


def main():
    D = []
    print("k  W  |core|  hi  lo  span  p0=(2k+1)^2/3  p0(s)  margin")
    for k in range(4, 41):
        W, ncl, hi, lo, span = s_of_k(k)
        s = max(k, hi, lo + 1) if lo else max(k, hi)
        p0 = p0_of_k(k, max(W + 1, s))
        rec = {"k": k, "W": W, "core_clauses": ncl,
               "hi_offset": hi, "lo_offset": lo, "span": span,
               "s": s, "p0": p0, "p0_over_k2": round(p0 / (k * k), 4)}
        D.append(rec)
        print(f"{k:2d} {W:2d} {ncl:5d} {hi:3d} {lo:3d} {span:4d} "
              f"{((2*k+1)**2+2)//3:14d} {p0:7d} "
              f"{(2*s+1)**2/(3.0*k*k):6.4f}")

    # Direct determinant check of the template predicate for the smallest
    # boundary prime in the regime, k=4..40, on the actual core clause set.
    det_ok = 0
    det_bad = 0
    det_skip = 0
    for k in range(4, 41):
        W = next(r["W"] for r in D if r["k"] == k)
        C = mus(window_model(k, W))
        s = max(k, W)
        # smallest prime p==3 mod 4 in the no-carry regime (real prime)
        p = p0_of_k(k, s)
        while not (p % 4 == 3 and is_prime(p) and s * s + s < p - (p + 1) // 4):
            p += 1
        h = h_of(p)
        for cl in C:
            H = list(range(0, W + 1))
            if k > W:
                H.append(k)
            realized = None
            for quad in itertools.combinations(H, 4):
                mags = [2 * w + 1 for w in quad]
                for signs in itertools.product((1, -1), repeat=4):
                    if sum(a * b for a, b in zip(signs, mags)) != 0:
                        continue
                    lits = tuple(sorted(-(w + 1) if sg > 0 else (w + 1)
                                        for w, sg in zip(quad, signs) if w != k))
                    if lits == cl:
                        realized = (quad, signs)
                        break
                if realized:
                    break
            if realized is None:
                det_skip += 1
                continue
            quad, signs = realized
            us = [w if sg > 0 else -1 - w for w, sg in zip(quad, signs)]
            ts = [h + 1 + u for u in us]
            det = exact_det(ts, p)
            if det == 0:
                det_ok += 1
            else:
                det_bad += 1
                if det_bad < 5:
                    print("  DET BAD", k, p, cl, us, det, p)
    print(f"\ndeterminant check: det==0 on {det_ok} core clauses, "
          f"failures {det_bad}, skipped {det_skip}")

    OUT.mkdir(exist_ok=True)
    (OUT / "D_table.json").write_text(json.dumps(D, indent=1) + "\n")
    print("wrote", OUT / "D_table.json")


if __name__ == "__main__":
    main()
