#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract the 25 no-V 4-block census chains with full member states.

Replicates master_walk.py part_e() F-scan logic (byte-exact published
verifier, MASTER_WALK_OK reproduced in this environment) and dumps the
chains that have NO V member, with concrete block states at every m.
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from fractions import Fraction
import master_walk as MW

M0 = MW.m0_of

def solve_V(st, m):
    # verbatim copy of master_walk.py part_e() solve_V
    (b1lo, b1hi), (b2lo, b2hi), (b3lo, b3hi), (c1, c2) = st
    if c2 != 4 * m:
        return None
    p = -b1lo - 1
    if p < 2:
        return None
    k = b1hi + p + 2
    if k < 1:
        return None
    a = k - 1 - b2lo
    if not 1 <= a <= p - 1:
        return None
    l = b2hi - k + 1 + a
    if l < 0:
        return None
    if b3lo != k + l:
        return None
    h_d = b3hi - k - l
    if h_d < 0:
        return None
    S = (k - 1) * (p + 1) + a
    if c1 != m - 2 - p - S - l * (a + 1) - h_d:
        return None
    if m != 2 * h_d + M0(p, k, a, l):
        return None
    return (p, k, a, l, h_d)

dch = json.load(open("oneoff-structure.json"))["chains"]

def chain_states(c):
    ep = [(Fraction(x[0]), Fraction(x[1])) for x in c["endpoint_forms"]]
    out = {}
    for m in c["ms"]:
        st = tuple(tuple(int(e[0] * m + e[1]) for e in
                         ep[2 * bidx:2 * bidx + 2])
                   for bidx in range(c["blocks"]))
        out[m] = st
    return out

nonv = []
partial = []
for c in dch:
    if c["blocks"] != 4:
        continue
    n_fail = 0
    n_solve = 0
    for m in c["ms"]:
        ep = [(Fraction(x[0]), Fraction(x[1])) for x in c["endpoint_forms"]]
        st = tuple(tuple(int(e[0] * m + e[1]) for e in
                         ep[2 * bidx:2 * bidx + 2])
                   for bidx in range(4))
        v = solve_V(st, m)
        if v is None:
            n_fail += 1
        else:
            n_solve += 1
    if n_solve == 0:
        nonv.append(c)
    elif n_fail > 0:
        partial.append((c, n_solve))

print(f"no-V 4-block chains: {len(nonv)}  (partial: {len(partial)})")
sig_groups = {}
for i, c in enumerate(nonv):
    sig = tuple(sorted(Fraction(x[0]) for x in c["endpoint_forms"]))
    sig_groups.setdefault(tuple(str(x) for x in sig), []).append(i)
for sig, idxs in sorted(sig_groups.items(), key=lambda kv: -len(kv[1])):
    print(f"  sig {sig}: {len(idxs)} chains")

dump = []
for i, c in enumerate(nonv):
    states = chain_states(c)
    dump.append({
        "idx": i,
        "ms": c["ms"],
        "endpoint_forms": c["endpoint_forms"],
        "states": {str(m): [list(b) for b in states[m]] for m in c["ms"]},
        "inc_form": c.get("inc_form"),
        "inc_kind": c.get("inc_kind"),
    })
with open("nov-chains.json", "w") as f:
    json.dump(dump, f, indent=1)
print("wrote nov-chains.json")

# also dump the 9 crossing chains' non-V members
cross = []
for c, n_solve in partial:
    states = chain_states(c)
    mem = []
    for m in c["ms"]:
        ep = [(Fraction(x[0]), Fraction(x[1])) for x in c["endpoint_forms"]]
        st = tuple(tuple(int(e[0] * m + e[1]) for e in
                         ep[2 * bidx:2 * bidx + 2])
                   for bidx in range(4))
        v = solve_V(st, m)
        mem.append({"m": m, "state": [list(b) for b in st],
                    "v": list(v) if v else None})
    cross.append({"ms": c["ms"], "members": mem})
with open("crossing-chains.json", "w") as f:
    json.dump(cross, f, indent=1)
print("wrote crossing-chains.json")
