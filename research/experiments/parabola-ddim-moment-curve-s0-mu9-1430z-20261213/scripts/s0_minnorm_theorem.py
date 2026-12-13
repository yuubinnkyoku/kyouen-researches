#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""依存モジュール: repo yuubinnkyoku/kyouen-researches
research/experiments/parabola-ddim-moment-curve-s0-mu8-1235z-20261213/scripts/s0_minnorm_theorem.py
の verbatim 再取得コピー（candidate / norm_of / all_sets_norm_le / blocks_of）。
"""
from math import isqrt

def candidate(d, s0):
    """定理の witness T_d(s0) を返す（公式から直接構成・整合性は assert）。"""
    r = s0 % (2 * d)
    if r == d:
        num = s0 - d * (2 * d + 1)
        assert num % (2 * d) == 0, (d, s0)
        m = num // (2 * d)
        T = list(range(m + 1, m + 2 * d + 1))
    else:
        k = (d - r) % (2 * d)
        assert 1 <= k <= 2 * d - 1, (d, s0, k)
        num = s0 + k + 1 - (2 * d + 1) * (d + 1)
        assert num % (2 * d) == 0, (d, s0, k)
        m = num // (2 * d)
        T = list(range(m + 1, m + k + 1)) + list(range(m + k + 2, m + 2 * d + 2))
    assert len(T) == 2 * d and len(set(T)) == 2 * d, (d, s0, T)
    assert sum(T) == s0, (d, s0, T, sum(T))
    return tuple(sorted(T))

def norm_of(T):
    return sum(t * t for t in T)

def all_sets_norm_le(d, s0, cap):
    """sum=s0 かつ norm<=cap の 2d 相異整数集合を網羅窓で完全列挙。
    """
    B = isqrt(cap) + 1
    vals = list(range(-B, B + 1))
    n = len(vals)
    size = 2 * d
    out = []

    def minnorm(i, j):
        if j == 0:
            return 0
        pool = sorted(vals[i:], key=abs)[:j]
        return sum(t * t for t in pool)

    def minsum(i, j):
        if j == 0:
            return 0
        return sum(vals[i:i + j])

    def maxsum(i, j):
        if j == 0:
            return 0
        return sum(vals[n - j:n])

    def dfs(i, cnt, psum, pnorm, chosen):
        rem = size - cnt
        if rem == 0:
            if psum == s0:
                out.append((pnorm, tuple(chosen)))
            return
        if n - i < rem:
            return
        if pnorm + minnorm(i, rem) > cap:
            return
        rest = s0 - psum
        if rest < minsum(i, rem) or rest > maxsum(i, rem):
            return
        v = vals[i]
        chosen.append(v)
        dfs(i + 1, cnt + 1, psum + v, pnorm + v * v, chosen)
        chosen.pop()
        dfs(i + 1, cnt, psum, pnorm, chosen)

    dfs(0, 0, 0, 0, [])
    out.sort()
    return out

def blocks_of(T):
    """ソート済み集合を極大連続ブロックに分解 [(a,b), ...]。
    """
    bs = []
    a = T[0]
    prev = T[0]
    for t in T[1:]:
        if t == prev + 1:
            prev = t
        else:
            bs.append((a, prev))
            a = t
            prev = t
    bs.append((a, prev))
    return bs
