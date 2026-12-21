#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Definitive merged mu-index table, K2283 convention (mu_k = vals[k], 0-based).

K2283 sec4: mu_36..mu_48 = [14m-60 .. 14m-14] stable m>=50 (conjectured),
K2284 proved mu_2..mu_48 universal m>=50.
Here: extend the table beyond mu_48, K2283 convention, m in {50,58,64,100},
and locate the first non-universal index.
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
    ref = [50, 58, 64, 100]
    lists = {}
    for m in ref:
        _, valstates, _, _ = census_states(m, 20 * m)
        lists[m] = sorted(v for v in valstates if v > 0)
    n = min(len(lists[m]) for m in ref)
    print(f"value counts: { {m: len(lists[m]) for m in ref} }")

    # tags at m=50 for the table range
    m0 = 50
    cap0 = 20 * m0
    vals, M, E = model_values(m0, pmax=100, cap=cap0)
    F = family_values(m0, cap0)
    JK = jk_values(m0, cap0, pmax=60)
    LMN = lmn_values(m0, cap0, pmax=60)
    LR = lpr_values(m0, cap0)
    V = v_values(m0, cap0)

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

    print("mu_k (K2283 conv) | @50 @58 @64 @100 | affine | stable? | tags@50")
    first_unstable = None
    for k in range(36, min(n, 60)):
        vs = [lists[m][k] for m in ref]
        c = (vs[1] - vs[0]) / 8.0
        d = vs[0] - 50 * c
        ok = (c == int(c) and all(abs((c * m + d) - v) < 1e-9 for m, v in zip(ref, vs)))
        if not ok and first_unstable is None:
            first_unstable = k
        form = f"{int(c)}m{int(d):+d}" if ok else f"{vs[0]} {vs[1]} {vs[2]} {vs[3]}"
        print(f"mu_{k}: {form} {'STABLE' if ok else 'UNSTABLE'} [{tags(vs[0])}]")
    print(f"first unstable index: mu_{first_unstable}")
    # crossing detail
    k = first_unstable
    print(f"values at mu_{k}: " + " ".join(f"{m}:{lists[m][k]}" for m in ref))
    for m in ref:
        print(f"  m={m}: 14m-12={'IN' if 14*m-12 in set(lists[m]) else 'OUT'} "
              f"14m-8={'IN' if 14*m-8 in set(lists[m]) else 'OUT'} "
              f"14m-16={'IN' if 14*m-16 in set(lists[m]) else 'OUT'} "
              f"14m-14={'IN' if 14*m-14 in set(lists[m]) else 'OUT'}")
    print("MU TABLE DONE")


if __name__ == "__main__":
    main()
