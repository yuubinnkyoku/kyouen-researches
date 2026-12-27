#!/usr/bin/env python3
"""Modular linear-algebra certificate test: is residual load vector r=2*1-A^T P in column span of free lines mod p?"""
import sys, json
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from core import *
qpts, lines, through, meet = load_geom()
hint, ver, known = load_inputs()
sides = {"hint_P": hint["P"], "hint_N": hint["N"]}
for tr in ver:
    sides[f"T{tr['trade']}_P"] = tr["P_lines"]; sides[f"T{tr['trade']}_N"] = tr["N_lines"]

def rank_mod(M, p):
    A = np.array(M, dtype=np.int64) % p
    rows, cols = A.shape
    r = 0
    pivcols = []
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c] % p:
                piv = i; break
        if piv is None: continue
        if piv != r: A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        # eliminate all rows (for robustness) or below only
        for i in range(rows):
            if i != r and A[i, c] % p:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        pivcols.append(c); r += 1
        if r == rows: break
    return r, pivcols, A

out = {}
for name, P in sides.items():
    Pset = set(P)
    load = np.zeros(400, dtype=int)
    for l in P:
        for p in lines[l]: load[p] += 1
    r = (2 - load).astype(int)
    free = [l for l in range(400) if l not in Pset]
    # columns free lines: 400 x 375; augment r as last column
    M = np.zeros((400, len(free) + 1), dtype=np.int64)
    for j, l in enumerate(free):
        for p in lines[l]: M[p, j] = 1
    M[:, -1] = r
    rec = {}
    for p in [2, 3, 5, 7, 11, 13]:
        rk, _, _ = rank_mod(M[:, :-1], p)
        rka, _, _ = rank_mod(M, p)
        rec[str(p)] = {"rank_free": rk, "rank_augmented": rka, "inconsistent": bool(rka > rk)}
    out[name] = rec
    print(name, {p: (v["rank_free"], v["rank_augmented"], v["inconsistent"]) for p, v in rec.items()}, flush=True)
(HERE / "results/modular_span.json").write_text(json.dumps(out, indent=1))
