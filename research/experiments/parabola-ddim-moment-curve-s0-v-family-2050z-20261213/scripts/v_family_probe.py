#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""V-family probe: window-extension family V(i,j;b,c).

State (A-relative coords, A=0, H=m, B=4m):
  X = [0, 4m] \\ {a, m-b, 4m-c} u {-i, 4m+j},   a = b + c + j - i
inc = (8j + 2b + 8c) m + (i^2 + j^2 - a^2 - b^2 - c^2)

Q1: at each sample m, which V values are <= cap 20m, and are they
    in the census / explained by known layers?
Q2: does the V enumeration at m=100 reproduce exactly the 4
    unexplained values [1796, 1988, 1992, 1996]?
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


def v_family(m, cap, bmax=8, cmax=8, imax=4, jmax=4):
    """Enumerate V(i,j;b,c) values <= cap. Returns dict v -> list of names."""
    vals = {}
    for b in range(0, bmax + 1):
        for c in range(0, cmax + 1):
            for i in range(1, imax + 1):
                for j in range(1, jmax + 1):
                    a = b + c + j - i
                    holes = (a, m - b, 4 * m - c)
                    if a < 0 or a > 4 * m:
                        continue
                    if len(set(holes)) != 3:
                        continue
                    if m - b < 0 or m - b > 4 * m or 4 * m - c < 0:
                        continue
                    v = (8 * j + 2 * b + 8 * c) * m + (i * i + j * j - a * a - b * b - c * c)
                    if v <= cap:
                        vals.setdefault(v, []).append(f"V({i},{j};{b},{c})")
    return vals


def main():
    samples = [33, 50, 58, 64, 100]
    for m in samples:
        cap = 20 * m
        _, valstates, _, _ = census_states(m, cap)
        vals, M, E = model_values(m, pmax=100, cap=cap)
        F = family_values(m, cap)
        JK = jk_values(m, cap, pmax=60)
        LMN = lmn_values(m, cap, pmax=60)
        LR = lpr_values(m, cap)
        V = v_family(m, cap)
        print(f"== m={m} cap={cap}: V-values <= cap: {len(V)}")
        for v in sorted(V):
            tags = []
            if v in E: tags.append("pool")
            if v in M: tags.append("M")
            if v in F: tags.append("F")
            if v in JK: tags.append("JK")
            if v in LMN: tags.append("LMN")
            if v in LR: tags.append("L'R")
            incensus = v in valstates
            flag = ""
            if incensus and not tags:
                flag = "  *** IN CENSUS, UNEXPLAINED"
            if not incensus:
                flag = "  (not in census)"
            print(f"  {v}: V={V[v]} census={incensus} other={[t for t in tags] or '-'}{flag}")
    print("V PROBE DONE")


if __name__ == "__main__":
    main()
