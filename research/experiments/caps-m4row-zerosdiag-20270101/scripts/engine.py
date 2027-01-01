#!/usr/bin/env python3
"""Direct gold-standard engine for the caps m=4 row t=0 column.

Copied verbatim (semantics) from the published kit
caps-m4row-frontier-arith-20270101/scripts/probe_arith.py so that
fastfront.py can be cross-validated against the published method.

NumL_a(a, t, v) is the row polynomial; diff(k, 0, a, v) is the k-th
finite difference at t=0, i.e. d_k(0)|(a, v) in the K8439/K8440
notation. Exact integer arithmetic, deterministic."""

from math import comb


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))


def d_direct(k, j_off, v):
    """d_k(0)|(a,v) on the diagonal a = k + j_off."""
    return diff(k, 0, k + j_off, v)
