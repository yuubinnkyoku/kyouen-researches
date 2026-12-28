#!/usr/bin/env python3
"""tamper_gen.py - generate tampered engines (semantic mutations) for value-level detection.
t4_nodedup is intentionally absent: dedup is semantically inert (identical tokens yield
identical child multisets -> identical values -> set semantics unchanged)."""
import os

TAMPERS = {
    "t1_cxor2":  ("opts.add(1 ^ H(R - 1, X, z - 1))", "opts.add(2 ^ H(R - 1, X, z - 1))"),
    "t2_bz":     ("opts.add(H(R - 1, Y, z + 1))", "opts.add(H(R - 1, Y, z))"),
    "t3_adrop":  ("Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))",
                  "Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))"),
    "t5_mex1":   ("    g = 0\n    while g in opts:", "    g = 1\n    while g in opts:"),
    "t6_noc":    ("    if z >= 1:\n        opts.add(1 ^ H(R - 1, X, z - 1))", "    pass"),
}
base = open('engine.py').read()
for name, (old, new) in TAMPERS.items():
    assert old in base, name
    open(f'tamper/engine_{name}.py', 'w').write(base.replace(old, new, 1))
print("generated", sorted(TAMPERS))
