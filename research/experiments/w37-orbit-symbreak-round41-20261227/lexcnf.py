"""Sound full-H lex-leader CNF builder for the round40 residual exact-cover CNF.

Canonical form: for a total variable order `order` (position -> 0-based candidate
variable), require x <=_lex row_r(x) for every r=1..143 in H, where the bits are
read in that order.  For equal-cardinality assignments this selects exactly one
canonical model per H-orbit (the lexicographically smallest indicator vector).

Encoding (per row, compressed to the positions moved by H_INV[r]):
  a_j = x[order[p_j]], b_j = x[H_INV[r,order[p_j]]]
  prefix-equality aux e_j (j=0..m-2)
  clauses:
    j=0: (-a0,b0); (a0,b0,e0); (-a0,-b0,e0)
    1<=j<=m-2: (-e_{j-1},-a_j,b_j) [violation]
               (-e_{j-1},a_j,b_j,e_j); (-e_{j-1},-a_j,-b_j,e_j) [equality->e_j]
               (-e_j,e_{j-1}) [chain]
    j=m-1: (-e_{m-2},-a_{m-1},b_{m-1}) [final violation]
This is existentially equivalent to a <=_lex b: see verify_encoding().
"""
import json, os, time
import numpy as np
from common import *

def lex_encoding_for_row(r, order, aux_start):
    """Returns (clauses, next_aux, moved_positions, aux_ids)."""
    Hinv = H_INV[r]
    moved = [j for j in range(NV) if order[j] != int(Hinv[order[j]])]
    m = len(moved)
    assert m >= 1, "nonidentity row must move some position"
    a = [order[j] + 1 for j in moved]                # 1-based original literals
    b = [int(Hinv[order[j]]) + 1 for j in moved]     # image variable literal
    assert all(x != y for x, y in zip(a, b))
    if m == 1:
        return [[-a[0], b[0]]], aux_start, moved, []
    e = list(range(aux_start, aux_start + m - 1))
    aux_start += m - 1
    clauses = []
    # j=0
    clauses.append([-a[0], b[0]])
    clauses.append([a[0], b[0], e[0]])
    clauses.append([-a[0], -b[0], e[0]])
    # middle positions
    for j in range(1, m - 1):
        ejm1 = e[j - 1]; ej = e[j]
        clauses.append([-ejm1, -a[j], b[j]])
        clauses.append([-ejm1, a[j], b[j], ej])
        clauses.append([-ejm1, -a[j], -b[j], ej])
        clauses.append([-ej, ejm1])
    # final position
    clauses.append([-e[m - 2], -a[m - 1], b[m - 1]])
    return clauses, aux_start, moved, e

def build_lex_nvorder(order):
    """Build lex-leader clauses only (aux vars starting at NV+1)."""
    aux = NV + 1
    allc = []
    rows_info = []
    for r in range(1, H_ORDER):
        c, aux, moved, e = lex_encoding_for_row(r, order, aux)
        allc.extend(c)
        Hinv = H_INV[r]
        rows_info.append({"row": r, "moved": len(moved), "aux": len(e),
                          "first_a": order[moved[0]] + 1,
                          "first_b": int(Hinv[order[moved[0]]]) + 1})
    return allc, aux - 1, rows_info

def order_maps(order):
    """Sanity: order must be permutation of 0..371."""
    assert sorted(order) == list(range(NV))

def verify_encoding():
    """Exhaustive small-m truth-table check + random large-m check.

    For arbitrary bit vectors a,b of length m, checks that the encoding (with
    aux) is satisfiable iff a <=_lex b.  Does not depend on H.
    """
    from itertools import product
    from pysat.solvers import Minisat22

    def encode(a, b, aux0):
        m = len(a)
        if m == 1:
            return [[-a[0], b[0]]], []
        e = list(range(aux0, aux0 + m - 1))
        cl = []
        cl.append([-a[0], b[0]])
        cl.append([a[0], b[0], e[0]])
        cl.append([-a[0], -b[0], e[0]])
        for j in range(1, m - 1):
            ejm1 = e[j - 1]; ej = e[j]
            cl.append([-ejm1, -a[j], b[j]])
            cl.append([-ejm1, a[j], b[j], ej])
            cl.append([-ejm1, -a[j], -b[j], ej])
            cl.append([-ej, ejm1])
        cl.append([-e[m - 2], -a[m - 1], b[m - 1]])
        return cl, e

    tested = 0
    # exhaustive all pairs for m=1..6 using truth-table / aux brute force independently
    for m in range(1, 7):
        nbits = m
        for pattern in range(1 << (2 * m)):
            # a bits = low m? define a_i,b_i arbitrary
            av = [1 if (pattern >> i) & 1 else 0 for i in range(m)]
            bv = [1 if (pattern >> (m + i)) & 1 else 0 for i in range(m)]
            lexok = av <= bv
            # brute force e assignments
            if m == 1:
                aux_vars = []
            else:
                aux_vars = list(range(m, m + m - 1))
            sat = False
            for ebits in range(1 << len(aux_vars)):
                e = {v: 1 if (ebits >> idx) & 1 else 0 for idx, v in enumerate(aux_vars)}
                val = lambda lit: (e[abs(lit)] if abs(lit) in e and lit < 0 else (e[abs(lit)] if abs(lit) in e else av[abs(lit)-1] if abs(lit) <= m else None))
                # easier: map var ids: a vars = 1..m? but a_i,b_i may equal same var? here independent, assign distinct ids:
                pass
            # instead encode with distinct variable ids: a_i -> i+1, b_i -> m+i+1, aux -> 2m+...
            a_ids = list(range(1, m + 1)); b_ids = list(range(m + 1, 2 * m + 1))
            cl, e = encode(a_ids, b_ids, 2 * m + 1)
            # add unit clauses for a,b
            for i in range(m):
                cl.append([a_ids[i]] if av[i] else [-a_ids[i]])
                cl.append([b_ids[i]] if bv[i] else [-b_ids[i]])
            s = Minisat22(bootstrap_with=cl)
            got = s.solve()
            s.delete()
            assert got == lexok, ("encoding mismatch", m, av, bv, got, lexok)
            tested += 1
        print("exhaustive m=%d pairs=%d OK" % (m, 1 << (2 * m)), flush=True)

    # random large-m checks against an independent direct predicate
    rng = np.random.default_rng(20261228)
    for m in [20, 100, 200, 372]:
        for trial in range(40):
            mode = trial % 4
            if mode == 0:
                a_bits = rng.integers(0, 2, m); b_bits = rng.integers(0, 2, m)
            elif mode == 1:
                a_bits = rng.integers(0, 2, m); b_bits = a_bits.copy()
                k = int(rng.integers(0, m)); b_bits[k] = 1 - b_bits[k]
            elif mode == 2:
                a_bits = rng.integers(0, 2, m); b_bits = a_bits.copy()
                k = int(rng.integers(0, m)); b_bits[k] = 1 - b_bits[k]
                # ensure b<a or a<b by setting diff
                if k == 0: pass
            else:
                k = int(rng.integers(0, m)); a_bits = np.zeros(m, dtype=int); b_bits = np.zeros(m, dtype=int)
                a_bits[:k] = rng.integers(0, 2, k); b_bits[:k] = a_bits[:k]
                a_bits[k] = 1; b_bits[k] = 0  # invalid at first diff
                if k + 1 < m:
                    a_bits[k+1:] = rng.integers(0, 2, m - k - 1); b_bits[k+1:] = rng.integers(0, 2, m - k - 1)
            lexok = bool(list(a_bits) <= list(b_bits))
            a_ids = list(range(1, m + 1)); b_ids = list(range(m + 1, 2 * m + 1))
            cl, e = encode(a_ids, b_ids, 2 * m + 1)
            for i in range(m):
                cl.append([a_ids[i]] if a_bits[i] else [-a_ids[i]])
                cl.append([b_ids[i]] if b_bits[i] else [-b_ids[i]])
            s = Minisat22(bootstrap_with=cl)
            got = s.solve(); s.delete()
            assert got == lexok, ("random mismatch", m, trial, got, lexok)
            tested += 1
    print("verify_encoding tested=%d all OK" % tested, flush=True)
    return tested

def canonical_e_for_row(r, selected, order, aux_start):
    """Compute the canonical aux e assignment (prefix equality) for row r and
    verify the encoding clauses are satisfied. Returns (clauses_satisfied, next_aux)."""
    # generic evaluator: build clauses with assigned aux values
    Hinv = H_INV[r]
    moved = [j for j in range(NV) if order[j] != int(Hinv[order[j]])]
    m = len(moved)
    a = [1 if order[j] in selected else 0 for j in moved]
    b = [1 if int(Hinv[order[j]]) in selected else 0 for j in moved]
    vals = {}
    for j in moved:
        vals[order[j] + 1] = 1 if order[j] in selected else 0
        vals[int(Hinv[order[j]]) + 1] = 1 if int(Hinv[order[j]]) in selected else 0
    if m == 1:
        clauses, nxt, _, _ = lex_encoding_for_row(r, order, aux_start)
        aux_vals = {}
        ok = all(any(vals.get(abs(l), 0) == (1 if l > 0 else 0) for l in c) for c in clauses)
        return ok, aux_start, aux_vals
    e = list(range(aux_start, aux_start + m - 1))
    # prefix equal through j -> e_j true
    prefix_eq = True
    aux_vals = {}
    for j in range(m - 1):
        prefix_eq = prefix_eq and (a[j] == b[j])
        aux_vals[e[j]] = 1 if prefix_eq else 0
    clauses, nxt, _, _ = lex_encoding_for_row(r, order, aux_start)
    ok = True
    for c in clauses:
        sat = False
        for l in c:
            v = aux_vals.get(abs(l), vals.get(abs(l), 0))
            if (l > 0 and v == 1) or (l < 0 and v == 0):
                sat = True; break
        if not sat:
            ok = False; break
    return ok, nxt, aux_vals

if __name__ == "__main__":
    t0 = time.time()
    n = verify_encoding()
    out = {"verify_encoding_tested": n}
    json.dump(out, open(os.path.join(HERE, "verify_encoding.json"), "w"), indent=1)
    print("done %.2fs" % (time.time() - t0))
