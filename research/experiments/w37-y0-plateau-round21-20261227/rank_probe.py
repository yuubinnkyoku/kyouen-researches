#!/usr/bin/env python3
"""Rank / kernel probe of the incidence matrices (full 400x400 and free 400x300).

If the full binary incidence matrix has rank 398 (kernel exactly
{0, all-ones, Y0, complement-Y0}) or the rational matrix rank 399 with the
only 0/1 solution of A x = 2*1 being Y0, then E=0 is impossible outright.
"""
import json
import random
from pathlib import Path
from geom import Geom, HERE

g = Geom()
# full matrix columns original line id 0..399, rows points
cols_full = [set(L) for L in g.orig_lines]
cols_free = [set(L) for L in g.lines]


def gf2_rank_basis(cols):
    """Return (rank, pivot basis dict) for set-bit columns over GF(2)."""
    basis = {}
    for ci, col in enumerate(cols):
        v = 0
        for p in col:
            v |= 1 << p
        while v:
            piv = v.bit_length() - 1
            if piv in basis:
                v ^= basis[piv][0]
            else:
                basis[piv] = (v, ci)
                break
    return len(basis), basis


def gf2_nullspace(cols):
    """Return list of GF(2) kernel vectors as int bitmasks over columns."""
    basis = {}
    deps = []
    for ci, col in enumerate(cols):
        v = 0
        for p in col:
            v |= 1 << p
        comb = 1 << ci
        while v:
            piv = v.bit_length() - 1
            if piv in basis:
                bv, bc = basis[piv]
                v ^= bv
                comb ^= bc
            else:
                basis[piv] = (v, comb)
                break
        else:
            deps.append(comb)
    return len(basis), deps


print("== GF(2) ranks ==")
r_full, deps_full = gf2_nullspace(cols_full)
r_free, deps_free = gf2_nullspace(cols_free)
print("full 400x400 rank over GF(2):", r_full, "kernel dim:", 400 - r_full, "deps:", len(deps_full))
print("free 400x300 rank over GF(2):", r_free, "kernel dim:", 300 - r_free, "deps:", len(deps_free))
# examine full kernel: include known vectors all-ones and Y0 and complement
y0mask = 0
for li in g.y0:
    y0mask |= 1 << li
allmask = (1 << 400) - 1
print("Y0 weight", y0mask.bit_count(), "complement weight", (allmask ^ y0mask).bit_count())
known = {0, allmask, y0mask, allmask ^ y0mask}
print("kernel dim 2 and equals known span:", (400 - r_full) == 2 and set(deps_full) | {0} == known)
# list weights of all full-kernel vectors if small dimension
if 400 - r_full <= 8:
    basis_vecs = deps_full[:]
    dim = len(basis_vecs)
    weights = {}
    free_supported = []
    for comb in range(1, 1 << dim):
        v = 0
        for j in range(dim):
            if (comb >> j) & 1:
                v ^= basis_vecs[j]
        w = v.bit_count()
        weights[w] = weights.get(w, 0) + 1
        if w == 100 and v != y0mask and v != allmask ^ y0mask:
            free_supported.append(format(v, "0100x"))
    print("full kernel vector weight histogram:", dict(sorted(weights.items())))
    print("unexpected weight-100 kernel vectors:", len(free_supported))
    if free_supported:
        print("examples:", free_supported[:5])

print("== rational ranks mod primes ==")
primes = [2147483647, 1000000007, 998244353, 1000000009, 1000003, 10007]
rank_mod = {}
for mod in primes:
    # build rows (points) x cols(lines) as list of lists of ints
    # gaussian elimination on columns directly: columns as sparse vectors
    piv = {}  # row -> (normalized vector list, col)
    for ci, col in enumerate(cols_full):
        vec = {p: 1 for p in col}
        while vec:
            lead = min(vec)
            if lead in piv:
                pv, pc = piv[lead]
                factor = vec[lead] * pow(pv[lead], mod - 2, mod) % mod
                for r, val in pv.items():
                    nv = (vec.get(r, 0) - factor * val) % mod
                    if nv:
                        vec[r] = nv
                    elif r in vec:
                        del vec[r]
            else:
                inv = pow(vec[lead], mod - 2, mod)
                vec = {r: (v * inv) % mod for r, v in vec.items() if (v * inv) % mod}
                piv[lead] = (vec, ci)
                break
    rank_mod[mod] = len(piv)
print("full rank mod primes:", rank_mod)
# same for free columns
rank_free_mod = {}
for mod in primes:
    piv = {}
    for ci, col in enumerate(cols_free):
        vec = {p: 1 for p in col}
        while vec:
            lead = min(vec)
            if lead in piv:
                pv, pc = piv[lead]
                factor = vec[lead] * pow(pv[lead], mod - 2, mod) % mod
                for r, val in pv.items():
                    nv = (vec.get(r, 0) - factor * val) % mod
                    if nv:
                        vec[r] = nv
                    elif r in vec:
                        del vec[r]
            else:
                inv = pow(vec[lead], mod - 2, mod)
                vec = {r: (v * inv) % mod for r, v in vec.items() if (v * inv) % mod}
                piv[lead] = (vec, ci)
                break
    rank_free_mod[mod] = len(piv)
print("free rank mod primes:", rank_free_mod)
out = {
    "gf2_full_rank": r_full, "gf2_full_kernel_dim": 400 - r_full,
    "gf2_free_rank": r_free, "gf2_free_kernel_dim": 300 - r_free,
    "full_rank_mod_primes": rank_mod, "free_rank_mod_primes": rank_free_mod,
    "y0_weight": y0mask.bit_count(),
    "kernel_equals_known_span": (400 - r_full) == 2 and set(deps_full) | {0} == known,
}
(HERE / "rank_probe.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
