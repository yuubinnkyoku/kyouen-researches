#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""依存モジュール: repo 公開済み mu4_hierarchy_check.py の
exchanges_of / layers / mus_from_layers（0845z キットと同一ロジックの再取得コピー）。
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate, norm_of, blocks_of

def exchanges_of(T):
    out = []
    bs = blocks_of(list(T))
    bottoms = sorted(set(x for x, _ in bs))
    tops = sorted(set(y for _, y in bs))
    for x in bottoms:
        for y in tops:
            if x == y or x - 1 == y + 1:
                continue
            X = tuple(sorted([t for t in T if t != x and t != y] + [x - 1, y + 1]))
            if len(set(X)) != len(T):
                continue
            out.append((X, norm_of(X) - norm_of(T)))
    return out

def layers(d, s0, depth=3):
    """P_1..P_depth を構成。戻り値: (W, [P_1, P_2, ...])（各 P は dict: set -> inc）
    """
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    known = {W}
    Ps = []
    cur = [W]
    for _ in range(depth):
        nxt = {}
        for w in cur:
            for X, inc in exchanges_of(w):
                if inc <= 0 or X in known:
                    continue
                if X not in nxt:
                    nxt[X] = norm_of(X) - mu1
        Ps.append(dict(nxt))
        known |= set(nxt)
        cur = list(nxt)
    return W, Ps

def mus_from_layers(Ps, jmax=4):
    """層から μ₂..μ_jmax を計算（μ_j = j+1 番目のスペクトル値の増分）。
    """
    vals = sorted(set(v for P in Ps[:jmax - 1] for v in P.values()))
    return vals[:jmax - 1]
