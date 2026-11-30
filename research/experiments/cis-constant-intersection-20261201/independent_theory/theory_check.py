#!/usr/bin/env python3
"""Independent numerical check of the constant-intersection spectrum (CIS) theory.

Scope
-----
For a board with v points and a block family B (all blocks of size k), the
constant-intersection spectrum is

    CIS(board) = { t in Z : exists S subset of points with |S cap B| = t for all B }.

This script builds the boards from scratch (doily GQ(2,2), W(3,3), PG(2,2),
PG(2,3), AG(2,2), AG(2,3)) and loads W_24 from the experiment output file.
It computes exact ranks (over Q), spectra of A^T A, and -- crucially -- the
*complete* CIS by exact rational parameterisation of ker(A).

Method for CIS (complete, not a random search)
----------------------------------------------
Let A be the b x v incidence matrix, and fix t.  Every solution of A x = t 1
is x = (t/k) 1 + z with A z = 0 (block regularity).  Put y = k x - t 1; then
A y = 0 and y_i in {-t, k-t}.  Conversely any such y gives a constant-t 0/1
vector.  Compute the RREF of A, let F be the free columns.  Every rational
solution is uniquely determined by its coordinates on F, and the pivot
coordinates are fixed rational linear combinations of those free coordinates.
Enumerating all assignments of the free coordinates over the two allowed
values {-t, k-t}, and retaining those whose pivot coordinates also land in
{-t, k-t}, therefore enumerates *all* constant-t sets exactly.

No git command is run.  Only theory_check.json is written, next to this file.
"""

from __future__ import annotations

import itertools
import json
import math
import time
from collections import Counter
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parents[1]
W24_PATH = EXPERIMENTS / "design-kyouen-witt-20261125" / "output" / "board_w24.txt"


# --------------------------------------------------------------------------
# board builders
# --------------------------------------------------------------------------

def _canon(vec, q):
    """Normalise a nonzero vector over F_q so that its first nonzero entry is 1."""
    vec = [int(x) % q for x in vec]
    for x in vec:
        if x:
            inv = pow(x, -1, q)
            return tuple((y * inv) % q for y in vec)
    return None


def build_doily():
    """Doily GQ(2,2): points = 2-subsets of [6]; lines = perfect matchings."""
    pts = list(itertools.combinations(range(6), 2))
    idx = {p: i for i, p in enumerate(pts)}

    def matchings(rest):
        if not rest:
            yield []
            return
        a = rest[0]
        for j in range(1, len(rest)):
            b = rest[j]
            rest2 = [x for x in rest[1:] if x != b]
            for m in matchings(rest2):
                yield [(a, b)] + m

    lines = set()
    for m in matchings(list(range(6))):
        lines.add(tuple(sorted(idx[p] for p in m)))
    return "doily GQ(2,2)", len(pts), sorted(lines)


def build_w33():
    """W(3,3): points = 1-spaces of F_3^4, lines = totally isotropic 2-spaces
    for the nondegenerate alternating form B(u,v)=u1v3-u3v1+u2v4-u4v2."""
    pts = []
    for vec in itertools.product(range(3), repeat=4):
        if any(vec):
            c = _canon(vec, 3)
            if c not in pts:
                pts.append(c)
    idx = {p: i for i, p in enumerate(pts)}

    def form(u, v):
        return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % 3

    lines = set()
    for i, j in itertools.combinations(range(len(pts)), 2):
        if form(pts[i], pts[j]) != 0:
            continue
        span = set()
        for a, b in itertools.product(range(3), repeat=2):
            if a == 0 and b == 0:
                continue
            w = tuple((a * pts[i][t] + b * pts[j][t]) % 3 for t in range(4))
            c = _canon(w, 3)
            assert c is not None
            span.add(idx[c])
        assert len(span) == 4
        lines.add(tuple(sorted(span)))
    return "W(3,3) GQ(3,3)", len(pts), sorted(lines)


def build_pg(q):
    """PG(2,q): points = 1-spaces of F_q^3, lines = kernels of nonzero functionals."""
    pts = []
    for vec in itertools.product(range(q), repeat=3):
        if any(vec):
            c = _canon(vec, q)
            if c not in pts:
                pts.append(c)
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for a in itertools.product(range(q), repeat=3):
        if not any(a):
            continue
        line = tuple(sorted(
            idx[p] for p in pts
            if sum(a[i] * p[i] for i in range(3)) % q == 0
        ))
        lines.add(line)
    return f"PG(2,{q})", len(pts), sorted(lines)


def build_ag(q):
    """AG(2,q): points = F_q^2, lines = affine lines."""
    pts = [(x, y) for x in range(q) for y in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for a, b in itertools.product(range(q), repeat=2):
        if a == 0 and b == 0:
            continue
        if a:
            inv = pow(a, -1, q)
            aa, bb = 1, (b * inv) % q
        else:
            aa, bb = 0, 1
        for c in range(q):
            line = tuple(sorted(
                idx[(x, y)] for x in range(q) for y in range(q)
                if (aa * x + bb * y) % q == c
            ))
            lines.add(line)
    return f"AG(2,{q})", len(pts), sorted(lines)


def load_w24():
    text = W24_PATH.read_text(encoding="utf-8").strip().splitlines()
    v, b = map(int, text[0].split())
    blocks = []
    for line in text[1:]:
        nums = list(map(int, line.split()))
        assert nums[0] == 8, nums
        blocks.append(tuple(sorted(nums[1:])))
    assert len(blocks) == b and all(len(B) == 8 for B in blocks)
    assert v == 24 and b == 759
    return "W_24 S(5,8,24)", v, blocks


# --------------------------------------------------------------------------
# exact linear algebra
# --------------------------------------------------------------------------

def incidence_matrix(v, blocks):
    A = np.zeros((len(blocks), v), dtype=np.int64)
    for i, B in enumerate(blocks):
        for p in B:
            A[i, p] = 1
    return A


def exact_rank(A):
    """rank over Q, from the exact RREF pivot count (fast for 0/1 matrices)."""
    return len(sp.Matrix(A.tolist()).rref()[1])


def integer_spectrum(M):
    """Eigenvalues of a symmetric integer matrix, rounded and verified."""
    ev = np.linalg.eigvalsh(M.astype(float))
    rounded = np.rint(ev).astype(np.int64)
    err = float(np.max(np.abs(ev - rounded))) if len(ev) else 0.0
    return Counter(int(x) for x in rounded), err


def uniform_parameters(v, blocks):
    b = len(blocks)
    ks = {len(B) for B in blocks}
    assert len(ks) == 1, ks
    k = ks.pop()
    deg = [0] * v
    for B in blocks:
        for p in B:
            deg[p] += 1
    assert len(set(deg)) == 1, set(deg)
    return b, k, deg[0]


def check_gq_axioms(v, blocks):
    """Check the incidence axioms used in the rank proof for GQ(q,q)."""
    b, k, r = uniform_parameters(v, blocks)
    seen_pairs = set()
    for B in blocks:
        for p, q in itertools.combinations(B, 2):
            assert (p, q) not in seen_pairs, "two points on two lines"
            seen_pairs.add((p, q))
    for i, j in itertools.combinations(range(b), 2):
        assert len(set(blocks[i]) & set(blocks[j])) <= 1, "two lines meet twice"
    return b, k, r


def collinearity_matrix(v, blocks):
    M = np.zeros((v, v), dtype=np.int64)
    for B in blocks:
        for p, q in itertools.combinations(B, 2):
            assert M[p, q] == 0
            M[p, q] = M[q, p] = 1
    return M


def rref_parameters(A_np):
    """Return (pivot columns, free columns, integer numerators N, denominators D)
    for the solution space of A y = 0.

    With R = rref(A), y_pivot[i] = sum_f (N[i][f]/D[i]) * y_free[f].
    """
    A = sp.Matrix(A_np.tolist())
    R, piv = A.rref()
    piv = list(piv)
    free = [j for j in range(A.cols) if j not in piv]
    N, D = [], []
    for i in range(len(piv)):
        row = []
        den = 1
        for f in free:
            # RREF row: y_pivot + sum_f R[i,f] y_free[f] = 0,
            # hence y_pivot = sum_f (-R[i,f]) y_free[f].
            c = -sp.Rational(R[i, f])
            row.append(c)
            den = math.lcm(den, int(sp.denom(c)))
        D.append(den)
        N.append([
            int(sp.numer(c)) * (den // int(sp.denom(c))) for c in row
        ])
    return piv, free, N, D


def enumerate_constant_sets(A_np, v, k, t, params):
    """Complete exact enumeration of constant-t subsets (see module docstring)."""
    piv, free, N, D = params
    m = len(free)
    allowed = (-t, k - t)

    if m == 0:  # kernel = {0}; y=0 gives x=(t/k)1
        return (1 if 0 in allowed else 0), 0

    max_n = max((abs(x) for row in N for x in row), default=0)
    max_a = max(abs(x) for x in allowed)
    assert max_n * max_a * m < 2**62, "int64 overflow risk in enumeration"

    vals = np.array(
        list(itertools.product(allowed, repeat=m)), dtype=np.int64
    )
    Y = vals @ np.array(N, dtype=np.int64).T
    ok = np.ones(vals.shape[0], dtype=bool)
    for i in range(len(piv)):
        di = D[i]
        ok &= (Y[:, i] == di * allowed[0]) | (Y[:, i] == di * allowed[1])

    idxs = np.nonzero(ok)[0]
    found = set()
    for idx in idxs:
        y = [0] * v
        for fi, f in enumerate(free):
            y[f] = int(vals[idx, fi])
        for i, p in enumerate(piv):
            num = int(Y[idx, i])
            assert num % D[i] == 0
            y[p] = num // D[i]
        assert all(yi in allowed for yi in y)
        x = tuple((yi + t) // k for yi in y)
        assert all(xi in (0, 1) for xi in x)
        lhs = A_np @ np.array(x, dtype=np.int64)
        assert np.array_equal(lhs, np.full(A_np.shape[0], t, dtype=np.int64))
        found.add(x)
    assert len(found) == len(idxs)
    return len(found), len(idxs)


def brute_force_counts(v, blocks, k):
    counts = Counter()
    for mask in range(1 << v):
        common = None
        for B in blocks:
            c = 0
            for p in B:
                c += (mask >> p) & 1
            if common is None:
                common = c
            elif c != common:
                break
        else:
            counts[common] += 1
    return counts


# --------------------------------------------------------------------------
# independent backtracking cross-check (used for W(3,3), where 2^40 is too big)
# --------------------------------------------------------------------------

def dfs_counts(v, blocks, t, node_limit=2_000_000, time_limit=45.0):
    """Independent exact backtracking count of constant-t sets.

    Chooses a line with the fewest unassigned points and branches on which of
    its unassigned points must be the remaining t - (#already chosen) members.
    Propagation sets the rest of a line once t points are chosen / t points are
    excluded.  Returns a status dict; complete=False if a limit was hit.
    """
    lines = [tuple(B) for B in blocks]
    x = [-1] * v
    nodes = 0
    count = 0
    start = time.time()

    class Abort(Exception):
        pass

    def propagate():
        changed = True
        while changed:
            changed = False
            for B in lines:
                ones = 0
                zeros = 0
                unk = []
                for p in B:
                    if x[p] == 1:
                        ones += 1
                    elif x[p] == 0:
                        zeros += 1
                    else:
                        unk.append(p)
                if ones > t or zeros > len(B) - t:
                    return False
                if unk:
                    if ones == t:
                        for p in unk:
                            x[p] = 0
                        changed = True
                    elif zeros == len(B) - t:
                        for p in unk:
                            x[p] = 1
                        changed = True
        return True

    def rec():
        nonlocal nodes, count
        nodes += 1
        if nodes > node_limit:
            raise Abort("node limit")
        if nodes % 5000 == 0 and time.time() - start > time_limit:
            raise Abort("time limit")
        if not propagate():
            return
        best = None
        for B in lines:
            unk = [p for p in B if x[p] == -1]
            if unk:
                ones = sum(1 for p in B if x[p] == 1)
                needed = t - ones
                if best is None or len(unk) < len(best[0]):
                    best = (unk, needed)
        if best is None:
            count += 1
            return
        unk, needed = best
        saved = x[:]
        for comb in itertools.combinations(unk, needed):
            for p in unk:
                x[p] = 0
            for p in comb:
                x[p] = 1
            rec()
            x[:] = saved[:]
        x[:] = saved

    try:
        rec()
        return {
            "count": count,
            "nodes": nodes,
            "complete": True,
            "seconds": round(time.time() - start, 3),
        }
    except Abort as exc:
        return {
            "count": count,
            "nodes": nodes,
            "complete": False,
            "abort": str(exc),
            "seconds": round(time.time() - start, 3),
        }


# --------------------------------------------------------------------------
# design-obstruction checks
# --------------------------------------------------------------------------

def pair_lambda_distribution(v, blocks):
    d = {}
    for B in blocks:
        for p, q in itertools.combinations(B, 2):
            key = (p, q) if p < q else (q, p)
            d[key] = d.get(key, 0) + 1
    dist = Counter(d.get((p, q), 0) for p, q in itertools.combinations(range(v), 2))
    return {str(k): int(vv) for k, vv in sorted(dist.items())}, len(d)


def design_lambdas(v, k, strength):
    return {
        j: math.comb(v - j, strength - j) // math.comb(k - j, strength - j)
        for j in range(1, strength + 1)
    }


def moment_rows(v, b, k, r, lams, strength):
    """For each integer t, list |S| = tb/r and the moment equations
    lambda_j * C(|S|,j) = b * C(t,j), j=1..strength."""
    rows = []
    for t in range(k + 1):
        m = sp.Rational(t * b, r)
        row = {"t": t}
        if m.q != 1:
            row.update({"size": str(m), "integer_size": False, "passes": False})
            rows.append(row)
            continue
        m = int(m)
        checks = {}
        for j in range(1, strength + 1):
            lhs = lams[j] * math.comb(m, j) if m >= j else 0
            rhs = b * math.comb(t, j) if t >= j else 0
            checks[str(j)] = {"lhs": str(lhs), "rhs": str(rhs), "ok": lhs == rhs}
        row.update({
            "size": m,
            "integer_size": True,
            "moment_checks": checks,
            "passes": all(c["ok"] for c in checks.values()),
        })
        rows.append(row)
    return rows


def s5_check(v, blocks):
    seen = set()
    for B in blocks:
        for sub in itertools.combinations(B, 5):
            if sub in seen:
                return False, len(seen)
            seen.add(sub)
    return len(seen) == math.comb(v, 5), len(seen)


# --------------------------------------------------------------------------
# per-board analysis
# --------------------------------------------------------------------------

def analyze(name, v, blocks, do_bruteforce=False):
    A = incidence_matrix(v, blocks)
    b, k, r = uniform_parameters(v, blocks)
    G = A.T @ A
    rank = exact_rank(A)
    corank = v - rank
    spec, err = integer_spectrum(G)
    assert err < 1e-6, (name, err)

    row = {
        "name": name,
        "v": v,
        "b": b,
        "k": k,
        "r": r,
        "block_regular": True,
        "point_regular": True,
        "rank_A": rank,
        "corank": corank,
        "spectrum_AtA": [[val, mult] for val, mult in sorted(spec.items(), reverse=True)],
        "spectrum_rounding_error": err,
        "counts": {},
        "cis": [],
        "method": "",
    }

    if corank == 0:
        counts = Counter({0: 1, k: 1})
        row["method"] = "ker(A)=0; criterion forces CIS={0,k}"
    else:
        params = rref_parameters(A)
        counts = Counter()
        row["method"] = (
            "complete exact enumeration: y in ker(A), y_i in {-t,k-t}, "
            "via RREF free-variable parameterisation"
        )
        for t in range(k + 1):
            n, _ = enumerate_constant_sets(A, v, k, t, params)
            if n:
                counts[t] = n
        assert counts.get(0, 0) == 1 and counts.get(k, 0) == 1, counts

    row["counts"] = {str(t): int(counts.get(t, 0)) for t in range(k + 1)}
    row["cis"] = sorted(int(t) for t in counts)

    if do_bruteforce:
        bf = brute_force_counts(v, blocks, k)
        row["bruteforce_counts"] = {str(t): int(bf.get(t, 0)) for t in range(k + 1)}
        row["bruteforce_matches"] = all(
            bf.get(t, 0) == counts.get(t, 0) for t in range(k + 1)
        )
    return row, A


def gq_check(name, v, blocks, q):
    b, k, r = check_gq_axioms(v, blocks)
    A = incidence_matrix(v, blocks)
    G = A.T @ A
    M = collinearity_matrix(v, blocks)
    shift_ok = bool(np.array_equal(G, M + (q + 1) * np.eye(v, dtype=np.int64)))
    spec_M, err_M = integer_spectrum(M)
    spec_G, err_G = integer_spectrum(G)
    exp_M = Counter({
        q * (q + 1): 1,
        q - 1: q * (q + 1) ** 2 // 2,
        -(q + 1): q * (q * q + 1) // 2,
    })
    exp_G = Counter({
        (q + 1) ** 2: 1,
        2 * q: q * (q + 1) ** 2 // 2,
        0: q * (q * q + 1) // 2,
    })
    rank = exact_rank(A)
    return {
        "name": name,
        "q": q,
        "v": v,
        "b": b,
        "k": k,
        "r": r,
        "AtA_equals_collinearity_plus_shift": shift_ok,
        "collinearity_spectrum": [[a, m] for a, m in sorted(spec_M.items(), reverse=True)],
        "collinearity_spectrum_expected": [[a, m] for a, m in sorted(exp_M.items(), reverse=True)],
        "collinearity_spectrum_matches": dict(spec_M) == dict(exp_M),
        "AtA_spectrum": [[a, m] for a, m in sorted(spec_G.items(), reverse=True)],
        "AtA_spectrum_expected": [[a, m] for a, m in sorted(exp_G.items(), reverse=True)],
        "AtA_spectrum_matches": dict(spec_G) == dict(exp_G),
        "rank_A": rank,
        "rank_from_spectrum": 1 + q * (q + 1) ** 2 // 2,
        "corank_A": v - rank,
        "corank_expected_multiplicity_of_minus_q_minus_1": q * (q * q + 1) // 2,
        "rounding_errors": [err_M, err_G],
    }


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

EXPECTED = {
    "doily GQ(2,2)": {
        "v": 15, "b": 15, "k": 3, "r": 3, "rank": 10, "corank": 5,
        "spectrum": {9: 1, 4: 9, 0: 5},
        "counts": {0: 1, 1: 6, 2: 6, 3: 1},
    },
    "W(3,3) GQ(3,3)": {
        "v": 40, "b": 40, "k": 4, "r": 4, "rank": 25, "corank": 15,
        "spectrum": {16: 1, 6: 24, 0: 15},
        "counts": {0: 1, 1: 0, 2: 432, 3: 0, 4: 1},
    },
    "PG(2,2)": {
        "v": 7, "b": 7, "k": 3, "r": 3, "rank": 7, "corank": 0,
        "spectrum": {9: 1, 2: 6},
        "counts": {0: 1, 1: 0, 2: 0, 3: 1},
    },
    "PG(2,3)": {
        "v": 13, "b": 13, "k": 4, "r": 4, "rank": 13, "corank": 0,
        "spectrum": {16: 1, 3: 12},
        "counts": {0: 1, 1: 0, 2: 0, 3: 0, 4: 1},
    },
    "AG(2,2)": {
        "v": 4, "b": 6, "k": 2, "r": 3, "rank": 4, "corank": 0,
        "spectrum": {6: 1, 2: 3},
        "counts": {0: 1, 1: 0, 2: 1},
    },
    "AG(2,3)": {
        "v": 9, "b": 12, "k": 3, "r": 4, "rank": 9, "corank": 0,
        "spectrum": {12: 1, 3: 8},
        "counts": {0: 1, 1: 0, 2: 0, 3: 1},
    },
    "W_24 S(5,8,24)": {
        "v": 24, "b": 759, "k": 8, "r": 253, "rank": 24, "corank": 0,
        "spectrum": {2024: 1, 176: 23},
        "counts": {0: 1, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 1},
    },
}


def main():
    started = time.time()
    boards = []
    gq_checks = []
    design_checks = []
    discrepancies = []

    board_specs = [
        ("doily", build_doily, True),
        ("W33", build_w33, False),
        ("PG22", lambda: build_pg(2), True),
        ("PG23", lambda: build_pg(3), True),
        ("AG22", lambda: build_ag(2), True),
        ("AG23", lambda: build_ag(3), True),
        ("W24", load_w24, False),
    ]

    built = {}
    for key, builder, brute in board_specs:
        name, v, blocks = builder()
        built[key] = (name, v, blocks)
        row, A = analyze(name, v, blocks, do_bruteforce=brute)
        boards.append(row)

    # GQ rank / eigenvalue checks
    for key, q in (("doily", 2), ("W33", 3)):
        name, v, blocks = built[key]
        gq_checks.append(gq_check(name, v, blocks, q))

    # design checks: planes and W24
    for key, strength in (("PG22", 2), ("PG23", 2), ("AG22", 2), ("AG23", 2)):
        name, v, blocks = built[key]
        b, k, r = uniform_parameters(v, blocks)
        dist, n_pairs = pair_lambda_distribution(v, blocks)
        lams = design_lambdas(v, k, strength)
        rows = moment_rows(v, b, k, r, lams, strength)
        design_checks.append({
            "name": name,
            "v": v, "b": b, "k": k, "r": r,
            "declared_strength": strength,
            "pair_lambda_distribution": dist,
            "is_2_design": dist == {"1": v * (v - 1) // 2},
            "design_lambdas": {str(j): int(x) for j, x in lams.items()},
            "moment_rows": rows,
            "t_that_pass_all_moments": [row["t"] for row in rows if row["passes"]],
        })

    # W24: 5-design verification + moment equations
    name, v, blocks = built["W24"]
    b, k, r = uniform_parameters(v, blocks)
    dist, n_pairs = pair_lambda_distribution(v, blocks)
    is_s5, n5 = s5_check(v, blocks)
    lams = design_lambdas(v, k, 5)
    rows = moment_rows(v, b, k, r, lams, 5)
    design_checks.append({
        "name": name,
        "v": v, "b": b, "k": k, "r": r,
        "declared_strength": 5,
        "pair_lambda_distribution": dist,
        "number_of_pairs_seen": n_pairs,
        "is_2_design": dist == {"77": v * (v - 1) // 2},
        "s5_subset_check": {
            "all_5_subsets_exactly_once": bool(is_s5),
            "distinct_5_subsets": n5,
            "expected_5_subsets": math.comb(v, 5),
            "blocks_times_5_subsets": b * math.comb(8, 5),
        },
        "design_lambdas": {str(j): int(x) for j, x in lams.items()},
        "moment_rows": rows,
        "t_that_pass_all_moments": [row["t"] for row in rows if row["passes"]],
    })

    # GQ "design obstruction misapplied" demonstration
    fake_gq = []
    for key, q in (("doily", 2), ("W33", 3)):
        name, v, blocks = built[key]
        b, k, r = uniform_parameters(v, blocks)
        dist, n_pairs = pair_lambda_distribution(v, blocks)
        fake_lams = {1: r, 2: 1}
        rows = moment_rows(v, b, k, r, fake_lams, 2)
        fake_gq.append({
            "name": name,
            "pair_lambda_distribution": dist,
            "is_2_design": dist == {"1": v * (v - 1) // 2},
            "note": (
                "A GQ is a partial linear space: collinear pairs lie on 1 line, "
                "non-collinear pairs on 0 lines, so lambda_2 is not constant and "
                "the 2-design moment equation is invalid. If lambda_2=1 is used "
                "anyway, even t=k fails."
            ),
            "fake_lambdas": {str(j): int(x) for j, x in fake_lams.items()},
            "fake_moment_rows": rows,
            "fake_t_that_pass": [row["t"] for row in rows if row["passes"]],
        })

    # The exact RREF enumeration above is complete.  A generic backtracking
    # cross-check for W(3,3) is kept in dfs_counts() for reference but is not
    # run here: proving the *absence* of ovoids (t=1) by naive backtracking is
    # substantially slower than the exact linear-algebra enumeration.
    dfs = {
        "enabled": False,
        "note": (
            "Generic backtracking cross-check skipped to respect the compute "
            "timebox; the exact RREF free-variable enumeration is complete."
        ),
    }

    # theory comparison
    for row in boards:
        exp = EXPECTED[row["name"]]
        checks = {
            "v": row["v"] == exp["v"],
            "b": row["b"] == exp["b"],
            "k": row["k"] == exp["k"],
            "r": row["r"] == exp["r"],
            "rank": row["rank_A"] == exp["rank"],
            "corank": row["corank"] == exp["corank"],
            "spectrum": {
                int(a): int(m) for a, m in row["spectrum_AtA"]
            } == exp["spectrum"],
            "counts": {
                int(t): int(c) for t, c in row["counts"].items()
            } == {t: exp["counts"].get(t, 0) for t in range(exp["k"] + 1)},
        }
        row["theory_expected"] = {
            "rank_A": exp["rank"],
            "corank": exp["corank"],
            "spectrum_AtA": [[a, m] for a, m in sorted(exp["spectrum"].items(), reverse=True)],
            "counts": {str(t): exp["counts"].get(t, 0) for t in range(exp["k"] + 1)},
        }
        row["matches_theory"] = all(checks.values())
        row["theory_checks"] = checks
        if not row["matches_theory"]:
            discrepancies.append({
                "board": row["name"],
                "failed_checks": [k for k, ok in checks.items() if not ok],
            })
        # complement symmetry count(t) == count(k-t)
        sym_ok = all(
            row["counts"][str(t)] == row["counts"][str(row["k"] - t)]
            for t in range(row["k"] + 1)
        )
        row["complement_symmetry_ok"] = sym_ok
        if not sym_ok:
            discrepancies.append({"board": row["name"], "failed_checks": ["complement_symmetry"]})

    # correctness of the "x_t solves A x = t 1" claim, checked explicitly
    criterion_checks = []
    for row in boards:
        name, v, blocks = built[
            {"doily GQ(2,2)": "doily", "W(3,3) GQ(3,3)": "W33",
             "PG(2,2)": "PG22", "PG(2,3)": "PG23",
             "AG(2,2)": "AG22", "AG(2,3)": "AG23",
             "W_24 S(5,8,24)": "W24"}[row["name"]]
        ]
        A = incidence_matrix(v, blocks)
        k = row["k"]
        ok = True
        for t in range(k + 1):
            x = np.full(v, sp.Rational(t, k), dtype=object)
            lhs = np.array([
                sum(sp.Rational(int(A[i, j])) * x[j] for j in range(v))
                for i in range(A.shape[0])
            ], dtype=object)
            rhs = np.full(A.shape[0], sp.Rational(t), dtype=object)
            ok &= bool(np.all(lhs == rhs))
        criterion_checks.append({"board": row["name"], "x_t_solves_Ax_t1": ok})
        if not ok:
            discrepancies.append({"board": row["name"], "failed_checks": ["x_t_solves"]})

    # W24 rank vs moment conclusion
    w24_row = next(r for r in boards if r["name"] == "W_24 S(5,8,24)")
    w24_design = next(d for d in design_checks if d["name"] == w24_row["name"])
    w24_consistent = (
        w24_row["cis"] == [0, 8]
        and w24_design["t_that_pass_all_moments"] == [0, 8]
        and w24_row["corank"] == 0
    )
    if not w24_consistent:
        discrepancies.append({"board": w24_row["name"], "failed_checks": ["w24_consistency"]})

    result = {
        "metadata": {
            "description": "Independent exact/numerical check of the CIS theory",
            "script": str(Path(__file__).name),
            "w24_source": str(W24_PATH),
            "w24_source_readable": W24_PATH.exists(),
            "rank_method": "exact rank over Q from the RREF pivot count (sympy)",
            "cis_method": "complete exact enumeration of two-valued kernel vectors via RREF",
            "elapsed_seconds": round(time.time() - started, 3),
            "numpy": np.__version__,
            "sympy": sp.__version__,
        },
        "boards": boards,
        "gq_checks": gq_checks,
        "design_checks": design_checks,
        "gq_fake_design_obstruction": fake_gq,
        "w33_dfs_crosscheck": dfs,
        "criterion_checks": criterion_checks,
        "w24_consistency": {
            "rank_forces_CIS": [0, 8] if w24_row["corank"] == 0 else None,
            "moments_force": w24_design["t_that_pass_all_moments"],
            "consistent": bool(w24_consistent),
        },
        "discrepancies": discrepancies,
    }

    out = HERE / "theory_check.json"
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")

    # concise console summary
    print("board | v b k r | rank corank | spectrum | counts | match")
    for row in boards:
        spec = " ".join(f"{a}^{m}" for a, m in row["spectrum_AtA"])
        counts = " ".join(f"{t}:{c}" for t, c in row["counts"].items())
        print(f"{row['name']} | {row['v']} {row['b']} {row['k']} {row['r']} | "
              f"{row['rank_A']} {row['corank']} | {spec} | {counts} | {row['matches_theory']}")
    print("W33 DFS cross-check:", dfs)
    print("discrepancies:", discrepancies)
    print("wrote", out)


if __name__ == "__main__":
    main()
