#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Probe: cap 20m coverage completeness with L'/R + merged mu-index extension.

Q1: at m in {33, 50, 58, 64, 100}, are ALL census extras (values beyond
    pool / model / G,G2,H) explained by J/K + L/M/N + L'/R?
    (K2283 VL4 left 2 residuals at m=58; with L'/R the coverage should
     be complete at every sample.)
Q2: merged mu-index beyond mu_48: for the stable window, list
    (index, affine form c*m+d, tag) and check 4-point affine stability
    at m in {50, 58, 64, 100} like K2283 sec4 did for mu_36..mu_48.
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_census import census_states
from d2m_deep_model import model_values
from family_coverage import family_values
from jk_family_check import jk_values
from lmn_family_check import lmn_values


def lpr_values(m, cap, pmax=16):
    vals = {}
    for p in range(1, pmax + 1):
        v = (8 * p + 2) * m + 2 * p - 2          # L'(p)
        if v <= cap:
            vals.setdefault(v, []).append(f"L'({p})")
        v = (8 * p + 12) * m + 2 * p * p - 8      # R(p)
        if v <= cap:
            vals.setdefault(v, []).append(f"R({p})")
    return vals


def stack(m, cap):
    _, states, _, _ = census_states(m, cap)
    vals, M, E = model_values(m, cap=cap)
    F = family_values(m, cap)
    JK = jk_values(m, cap, pmax=16)
    LMN = lmn_values(m, cap, pmax=16)
    LR = lpr_values(m, cap, pmax=16)
    return states, E, M, F, JK, LMN, LR


def main():
    samples = [33, 50, 58, 64, 100]
    per_m = {}
    print("== Q1: cap 20m coverage completeness (pool/model/GH/JK/LMN + L'/R)")
    for m in samples:
        cap = 20 * m
        states, E, M, F, JK, LMN, LR = stack(m, cap)
        extras = sorted(v for v in states if v not in E and v not in M and v not in F)
        unexplained = [v for v in extras
                       if v not in JK and v not in LMN and v not in LR]
        tagcount = {}
        for v in extras:
            if v in JK: tagcount.setdefault("JK", 0); tagcount["JK"] += 1
            if v in LMN: tagcount.setdefault("LMN", 0); tagcount["LMN"] += 1
            if v in LR: tagcount.setdefault("L'R", 0); tagcount["L'R"] += 1
        print(f"  m={m}: nvalues={len(states)} extras={len(extras)} "
              f"by-layer={tagcount} unexplained={unexplained}")
        per_m[m] = (states, E, M, F, JK, LMN, LR)

    print()
    print("== Q2: merged mu-index stability beyond mu_48 (m in {50,58,64,100})")
    ref = [50, 58, 64, 100]
    lists = {}
    for m in ref:
        states = per_m[m][0]
        lists[m] = sorted(v for v in states if v > 0)
    n = min(len(lists[m]) for m in ref)
    print(f"  value counts: { {m: len(lists[m]) for m in ref} } (min {n})")
    # affine stability: value_j(m) must be c*m+d with the same (c,d) across m
    # check by fitting from m=50, 58 and verifying at 64, 100
    stable_to = None
    rows = []
    for j in range(n):
        v50, v58, v64, v100 = (lists[m][j] for m in ref)
        c = (v58 - v50) / 8.0
        d = v50 - 50 * c
        ok = (c == int(c) and 58 * c + d == v58 and 64 * c + d == v64
              and 100 * c + d == v100)
        if ok:
            stable_to = j
        rows.append((j + 2, v50, v58, v64, v100, ok))
    print(f"  affine-stable (same c,d across 50/58/64/100) up to "
          f"mu_{stable_to + 2} (index j+2); first instability beyond:")
    for j, v50, v58, v64, v100, ok in rows:
        if not ok:
            print(f"    mu_{j}: 50:{v50} 58:{v58} 64:{v64} 100:{v100}")
            break
    # print the tag table for the stable window beyond mu_48
    print("  tag table (index: form@50 tag) for stable window mu_49..:")
    for j, v50, v58, v64, v100, ok in rows:
        idx = j + 2
        if idx < 49 or not ok:
            if idx >= 49 and not ok:
                break
            continue
        m = 50
        states, E, M, F, JK, LMN, LR = per_m[m]
        tags = []
        if v50 in E: tags.append("pool")
        if v50 in M: tags.append(",".join(M[v50]))
        if v50 in F: tags.extend(F[v50])
        if v50 in JK: tags.extend(JK[v50])
        if v50 in LMN: tags.extend(LMN[v50])
        if v50 in LR: tags.extend(LR[v50])
        c = (v58 - v50) / 8.0
        d = int(v50 - 50 * c)
        print(f"    mu_{idx}: {int(c)}m{d:+d}  [{','.join(tags) if tags else 'UNTAGGED'}]")
    print("MU-EXT PROBE DONE")


if __name__ == "__main__":
    main()
