#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reproduce the cap-20m census residuals (K2283 section 3) from scratch.

For each m in samples: full census BFS at cap 20m, extras beyond
pool(E) + model(M) + G/G2/H(F) + J/K + L/M/N, and for each extra the
witness state is dumped (remove/add vs W, relative coords, blocks).
Also checks the two recorded m=58 shapes for sum preservation.
"""
import sys

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values
from d2m_deep_census import census_states
from family_coverage import family_values
from jk_family_check import jk_values
from lmn_family_check import lmn_values


def probe(m, cap_mult=20):
    cap = cap_mult * m
    d, k = 2 * m, m
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    A = min(W)
    H = A + k
    B = A + 2 * d
    _, states, _, nstates = census_states(m, cap)
    vals, M, E = model_values(m, cap=cap)
    F = family_values(m, cap)
    JK = jk_values(m, cap, pmax=16)
    LMN = lmn_values(m, cap, pmax=16)
    known = dict(JK)
    for v, tags in LMN.items():
        known.setdefault(v, []).extend(tags)
    extras = sorted(v for v in states if v not in E and v not in M and v not in F)
    unexplained = [v for v in extras if v not in known]
    print(f"m={m}: cap={cap} nstates={nstates} values={len(states)} "
          f"extras={len(extras)} unexplained={unexplained}")
    for v in unexplained:
        st = states[v]
        rem = sorted(t - A for t in set(W) - set(st))
        add = sorted(t - A for t in set(st) - set(W))
        # sum preservation check on the recorded shape
        print(f"  v={v}: remove(rel)={rem} add(rel)={add}")
        print(f"        remove_sum={sum(rem)} add_sum={sum(add)} preserved={sum(rem)==sum(add)}")
        bs = []
        a = st[0]
        prev = st[0]
        for t in st[1:]:
            if t == prev + 1:
                prev = t
            else:
                bs.append((a - A, prev - A))
                a = t
                prev = t
        bs.append((a - A, prev - A))
        print(f"        blocks(rel)={bs}")
    return states, unexplained


if __name__ == "__main__":
    samples = [int(x) for x in sys.argv[1:]] or [58]
    for m in samples:
        probe(m)
        print()
