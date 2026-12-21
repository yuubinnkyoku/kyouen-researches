#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Probe the unexplained census values at cap=16m: extract witness states
and identify the exchange shape (removed/added sets vs W)."""
import sys

sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_census import census_states
from d2m_deep_model import model_values
from family_coverage import family_values


def probe(m, targets):
    d, k = 2 * m, m
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    A = min(W)
    H = A + k
    B = A + 2 * d
    _, states, _, _ = census_states(m, 16 * m)
    vals, M, E = model_values(m, cap=16 * m)
    F = family_values(m, 16 * m)
    print(f"m={m}: A={A} H={H} B={B}  states={len(states)}")
    for v in targets:
        st = states.get(v)
        if st is None:
            print(f"  v={v}: NOT A CENSUS VALUE")
            continue
        rem = sorted(set(W) - set(st))
        add = sorted(set(st) - set(W))
        print(f"  v={v}: remove(rel)={sorted(t - A for t in rem)} add(rel)={sorted(t - A for t in add)}")
        print(f"        remove={rem} add={add}")
        # block structure of witness
        bs = []
        prev = None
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


if __name__ == "__main__":
    probe(64, [892, 900, 1010, 1018])
    print()
    probe(50, [696, 786, 794])
    print()
    probe(33, [466])
