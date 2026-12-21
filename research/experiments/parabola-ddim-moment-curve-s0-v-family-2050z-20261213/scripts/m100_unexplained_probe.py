#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Focused: are m=100 unexplained values [1796,1988,1992,1996] explained
by JK / LMN / L'R with larger pmax?  Also print witness states.
"""
import sys
sys.path.insert(0, ".")
from d2m_deep_census import census_states
from d2m_deep_model import model_values
from family_coverage import family_values
from jk_family_check import jk_values
from lmn_family_check import lmn_values

m = 100
cap = 20 * m
targets = [1796, 1988, 1992, 1996]

vals, M, E = model_values(m, pmax=100, cap=cap)
F = family_values(m, cap)
JK = jk_values(m, cap, pmax=60)
LMN = lmn_values(m, cap, pmax=60)

def lpr(m, cap, pmax):
    out = {}
    for p in range(1, pmax + 1):
        v = (8 * p + 2) * m + 2 * p - 2
        if v <= cap: out.setdefault(v, []).append(f"L'({p})")
        v = (8 * p + 12) * m + 2 * p * p - 8
        if v <= cap: out.setdefault(v, []).append(f"R({p})")
    return out

LR = lpr(m, cap, 60)
for t in targets:
    tags = []
    if t in E: tags.append("pool")
    if t in M: tags.append("model:" + ",".join(M[t]))
    if t in F: tags.append(",".join(F[t]))
    if t in JK: tags.append(",".join(JK[t]))
    if t in LMN: tags.append(",".join(LMN[t]))
    if t in LR: tags.append(",".join(LR[t]))
    print(f"{t}: {tags if tags else 'STILL UNEXPLAINED'}")

# witness states
W, valstates, c, n = census_states(m, cap)
for t in targets:
    st = valstates.get(t)
    print(f"witness {t}: {st}")
