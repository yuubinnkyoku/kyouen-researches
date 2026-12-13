#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fresh-sample coverage probe: with V-family added, is the cap 20m census
fully explained at fresh m (not used to derive any family)?
"""
import sys
sys.path.insert(0, ".")
from d2m_deep_census import census_states
from d2m_deep_model import model_values
from family_coverage import family_values
from jk_family_check import jk_values
from lmn_family_check import lmn_values


def lpr_values(m, cap, pmax=60):
    vals = {}
    for p in range(1, pmax + 1):
        v = (8 * p + 2) * m + 2 * p - 2
        if v <= cap:
            vals.setdefault(v, []).append(f"L'({p})")
        v = (8 * p + 12) * m + 2 * p * p - 8
        if v <= cap:
            vals.setdefault(v, []).append(f"R({p})")
    return vals


def v_values(m, cap, bmax=8, cmax=8, imax=4, jmax=4):
    vals = {}
    for b in range(0, bmax + 1):
        for c in range(0, cmax + 1):
            for i in range(1, imax + 1):
                for j in range(1, jmax + 1):
                    a = b + c + j - i
                    if a < 0 or a > 4 * m:
                        continue
                    if len({a, m - b, 4 * m - c}) != 3:
                        continue
                    if m - b < 0 or 4 * m - c < 0:
                        continue
                    v = (8 * j + 2 * b + 8 * c) * m + (i * i + j * j - a * a - b * b - c * c)
                    if v <= cap:
                        vals.setdefault(v, []).append(f"V({i},{j};{b},{c})")
    return vals


def main():
    samples = [40, 45, 70, 85, 125]
    for m in samples:
        cap = 20 * m
        _, valstates, _, _ = census_states(m, cap)
        vals, M, E = model_values(m, pmax=100, cap=cap)
        F = family_values(m, cap)
        JK = jk_values(m, cap, pmax=60)
        LMN = lmn_values(m, cap, pmax=60)
        LR = lpr_values(m, cap)
        V = v_values(m, cap)
        unexplained = sorted(
            v for v in valstates
            if v not in E and v not in M and v not in F
            and v not in JK and v not in LMN and v not in LR and v not in V)
        print(f"m={m}: nvalues={len(valstates)} unexplained={unexplained}")
    print("FRESH COVERAGE DONE")


if __name__ == "__main__":
    main()
