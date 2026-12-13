#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merged mu-index table mu_15..mu_55 at cap 16m, stable range m >= 50.

Convention (K2274/K2281): mu_j = (j-1)-th smallest distinct positive value,
i.e. merged_sorted[j-2] (1-based). Tags: pool / model / G,G2,H / J,K families.
"""
import sys

sys.path.insert(0, ".")
from d2m_deep_model import model_values
from d2m_deep_census import census
from family_coverage import family_values
from jk_family_check import jk_values

SAMPLES = [50, 58, 64, 100]


def merged(m):
    cap = 16 * m
    W, values, cap, wit, discharged, nstates = census(m, cap)
    vals, M, E = model_values(m, cap=cap)
    F = family_values(m, cap)
    JK = jk_values(m, cap)
    return (m, sorted(v for v in values if v > 0), E, M, F, JK)


def tag_of(v, E, M, F, JK):
    if v in M and v in F:
        return "model:" + "/".join(M[v][:2]) + "=fam:" + "/".join(F[v][:2])
    if v in M:
        return "model:" + "/".join(M[v][:2])
    if v in F:
        return "fam:" + "/".join(F[v][:2])
    if v in JK:
        return "JK:" + "/".join(JK[v][:2])
    return "pool"


def main():
    data = {}
    for m in SAMPLES:
        data[m] = merged(m)
        print(f"m={m}: nvalues={len(data[m][1])}")
    n = min(len(data[m][1]) for m in SAMPLES)
    print("\nmu_j | m=50,58,64,100 | affine fit | stable | tag(m=100)")
    for j in range(15, n + 2):
        vals = [data[m][1][j - 2] for m in SAMPLES]
        a = (vals[1] - vals[0]) / (SAMPLES[1] - SAMPLES[0])
        b = vals[0] - a * SAMPLES[0]
        ok = all(abs(v - (a * m + b)) < 1e-9 for v, m in zip(vals, SAMPLES))
        if ok and abs(a - round(a)) < 1e-9 and abs(b - round(b)) < 1e-9:
            fit = f"{round(a)}m{'+' if round(b) >= 0 else ''}{round(b) if round(b) else ''}"
        else:
            fit = "NON-AFFINE"
        v100 = data[100][1][j - 2]
        tg = tag_of(v100, *data[100][2:])
        print(f"mu_{j} | {vals} | {fit} | {ok} | {tg}")


if __name__ == "__main__":
    main()
