#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Second-window threshold scan + tags at m=58.

K2283 conv: mu_k = vals[k-2]. Positions 47..51 (mu_49..mu_53):
  m >= 58 (3-pt verified {58,64,100}): [14m-8, 14m-4, 14m, 14m+4, 14m+8]
  m = 50: sporadic pool 688 = 2*8*43 inserts at position 47.
Scan m = 51..57: where does the second window start? Also print
tags at m=58 for positions 47..51.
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


def v_values(m, cap, bmin=-2, bmax=8, cmax=8, imax=4, jmax=4):
    vals = {}
    for b in range(bmin, bmax + 1):
        for c in range(0, cmax + 1):
            for i in range(1, imax + 1):
                for j in range(1, jmax + 1):
                    a = b + c + j - i
                    if a < 0 or a > 4 * m:
                        continue
                    if len({a, m - b, 4 * m - c}) != 3:
                        continue
                    if m - b < 0 or m - b > 4 * m or 4 * m - c < 0:
                        continue
                    v = (8 * j + 2 * b + 8 * c) * m + (i * i + j * j - a * a - b * b - c * c)
                    if v <= cap:
                        vals.setdefault(v, []).append(f"V({i},{j};{b},{c})")
    return vals


def main():
    # threshold scan
    print("== position 47..51 scan (K2283 mu_49..mu_53)")
    for m in list(range(50, 58)) + [58, 64, 100]:
        _, valstates, _, _ = census_states(m, 20 * m)
        vals = sorted(v for v in valstates if v > 0)
        win = [14 * m - 8, 14 * m - 4, 14 * m, 14 * m + 4, 14 * m + 8]
        seg = vals[47:52]
        ok = seg == win
        print(f"  m={m}: pos47..51={seg} window={'MATCH' if ok else 'SHIFT'}")
    # tags at m=58
    print("== tags at m=58, positions 46..51")
    m = 58
    cap = 20 * m
    _, valstates, _, _ = census_states(m, cap)
    vals = sorted(v for v in valstates if v > 0)
    mv, M, E = model_values(m, pmax=100, cap=cap)
    F = family_values(m, cap)
    JK = jk_values(m, cap, pmax=60)
    LMN = lmn_values(m, cap, pmax=60)
    LR = lpr_values(m, cap)
    V = v_values(m, cap)

    def tags(v):
        t = []
        if v in E: t.append("pool")
        if v in M: t.append("M")
        if v in F: t.append(",".join(F[v][:2]))
        if v in JK: t.append(",".join(JK[v][:2]))
        if v in LMN: t.append(",".join(LMN[v][:2]))
        if v in LR: t.append(",".join(LR[v][:2]))
        if v in V: t.append(",".join(V[v][:3]))
        return ";".join(t) if t else "UNTAGGED"

    for k in range(46, 52):
        print(f"  pos{k} (mu_{k+2}): {vals[k]} [{tags(vals[k])}]")
    print("WINDOW SCAN DONE")


if __name__ == "__main__":
    main()
