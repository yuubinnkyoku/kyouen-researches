#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Probe the fifth-layer unexplained values at cap 20m (m=67, 100).

Targets: values of the form 18m-4, 20m-12, 20m-8, 20m-4 that are not in
pool U model U G/G2/H U J/K U L/M/N U L'/Q.
"""
import sys

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values
from d2m_deep_census import census_states
from family_coverage import family_values
from jk_family_check import jk_values
from lmn_family_check import lmn_values
from lpq_family_check import lpq_values


def probe(m, cap_mult=20):
    cap = cap_mult * m
    d, k = 2 * m, m
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    A = min(W)
    _, states, _, nstates = census_states(m, cap)
    vals, M, E = model_values(m, cap=cap)
    F = family_values(m, cap)
    JK = jk_values(m, cap, pmax=16)
    LMN = lmn_values(m, cap, pmax=16)
    LPQ = lpq_values(m, cap, pmax=16)
    known = dict(JK)
    for src in (LMN, LPQ):
        for v, tags in src.items():
            known.setdefault(v, []).extend(tags)
    extras = sorted(v for v in states if v not in E and v not in M and v not in F)
    unexplained = [v for v in extras if v not in known]
    print(f"m={m}: unexplained={unexplained}")
    for v in unexplained:
        st = states[v]
        rem = sorted(t - A for t in set(W) - set(st))
        add = sorted(t - A for t in set(st) - set(W))
        print(f"  v={v} ({v - 20 * m:+d} vs 20m; {v - 18 * m:+d} vs 18m):")
        print(f"    remove(rel)={rem} add(rel)={add} preserved={sum(rem) == sum(add)}")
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
        print(f"    blocks(rel)={bs}")


if __name__ == "__main__":
    for m in [int(x) for x in sys.argv[1:]] or [67, 100]:
        probe(m)
        print()
