#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""True merged deep-window spectrum at large m: BFS values union pool,
with per-value tags and stable closed forms v = c*m + b.

For each m in MS: window = (mu14, cap]; values = BFS valstates union pool E;
tags: family (G/G2/H), model (F/GA/GC/GB), pool (T/A). Closed forms are
extracted by grouping (c, b) hypotheses present at every m.
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values
from d2m_deep_census import census_states
from family_coverage import family_values


def window_at(m):
    vals, M, E = model_values(m, cap=18 * m)
    cap = min(vals[28], 18 * m - 1) if len(vals) > 28 else 18 * m
    W, valstates, cap2, nstates = census_states(m, cap)
    fv = family_values(m, cap)
    mu14 = 10 * m - 40
    out = {}
    for v in list(valstates.keys()) + list(E):
        if not (mu14 < v <= cap):
            continue
        tags = []
        if v in fv:
            tags.append(fv[v][0])
        if v in M:
            tags.append(f"model:{M[v]}")
        if v in E:
            tags.append("pool")
        if v in valstates:
            tags.append("bfs")
        out[v] = tags
    return cap, out


def main():
    MS = [int(x) for x in sys.argv[1:]] or [150, 200, 250, 300]
    data = {}
    for m in MS:
        cap, win = window_at(m)
        data[m] = win
        print(f"== m={m} cap={cap}: true window (mu14={10*m-40}, cap]: {len(win)} values")
    # closed-form grouping: for each observed (m, v), try c in 2..40 even
    obs = [(m, v) for m in MS for v in data[m]]
    groups = {}
    for m, v in obs:
        for c in range(2, 41):
            b = v - c * m
            if abs(b) <= 400:
                groups.setdefault((c, b), set()).add(m)
    stable = {k: v for k, v in groups.items() if len(v) == len(MS)}
    # build per-m ordered list annotated with closed form when unique
    print("\n== ordered true window with stable closed forms:")
    for m in MS:
        mu14 = 10 * m - 40
        print(f"-- m={m}")
        idx = 15
        for v in sorted(data[m]):
            cands = [(c, b) for (c, b) in stable if c * m + b == v]
            form = f"{cands[0][0]}m{cands[0][1]:+d}" if cands else "?"
            print(f"   mu_{idx} = {v}  [{form}]  {data[m][v]}")
            idx += 1
            if idx > 40:
                print("   ...")
                break


if __name__ == "__main__":
    main()
