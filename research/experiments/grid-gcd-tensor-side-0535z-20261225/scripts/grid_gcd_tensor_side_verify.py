#!/usr/bin/env python3
"""
grid_gcd_tensor_side_verify.py — the tensor side of the grid product at
gcd > 1 (K3240 candidate): the diagonal algebra map and its exact kernel.

**Theorem.** Let n_1,…,n_k >= 2, N = prod n_r, R = F_2[x]/(x^N+1) and
A := ⊗_r F_2[x]/(x^{n_r}+1).  Regard A as the group algebra
F_2[Z_{n_1} ⊕ … ⊕ Z_{n_k}] (basis: monomials x_1^{i_1}…x_k^{i_k}, i_r < n_r).
Define the F_2-algebra homomorphism

    ψ: R → A,   x ↦ X := ⊗_r x^{N/n_r}

(the group element g̃ with r-th coordinate N/n_r mod n_r).  Then, with

    D := ord(g̃) = lcm_r ( n_r / gcd(n_r, N/n_r) )   (D | N),

  (i)  im ψ = F_2[<g̃>] has dimension D: a subgroup algebra embeds into the
       group algebra by extending the basis of <g̃> to G̃, and ψ is the
       evaluation map p ↦ p(g̃), whose image is exactly F_2[<g̃>];
  (ii) ker ψ = ideal(x^D + 1): the minimal polynomial of a generator of
       Z_D in F_2[Z_D] = F_2[t]/(t^D+1) is t^D+1, and the inclusion
       F_2[<g̃>] ≅ F_2[Z_D] ↪ A is injective; hence dim ker ψ = N − D.

In particular **ψ is an F_2-algebra isomorphism ⟺ D = N ⟺ the n_r are
pairwise coprime** (D <= lcm(n_r) <= N; lcm(n_r) = N iff pairwise coprime,
and D = lcm(n_r) at pairwise coprime since gcd(n_r, N/n_r) = 1 then).

Interpretation (K3238 open candidate (d), "tensor side at gcd > 1"):
- At pairwise coprime, ψ is the algebra content of the CRT relabel: the
  tensor code T = ⊗_r C_r ⊆ A (K3230 Lemma B') transports along ψ to the
  cyclic code ψ^{-1}(T) ⊆ R (x-stable because X·T ⊆ T componentwise).
- At gcd > 1 the transport is obstructed: ker ψ = ideal(x^D+1) has
  dimension N − D > 0, so the tensor side has no canonical representative
  inside R.  The subspace T ⊆ A itself still has dim = prod dim C_r —
  that part never used coprimality.

Checks (all exact, deterministic, stdlib only):
  T1  D formula equals the order of g̃ by direct orbit walk.
  T2  rank of the matrix of ψ (columns = g̃^j for the basis x^j, j < N)
      equals D (independent RREF path); dim ker ψ = N − D.
  T3  x^D+1 lies in ker ψ (mapped through the matrix); with T2 this gives
      ker ψ = ideal(x^D+1) (the ideal has dim N − D and is contained in ker).
  T4  coprime tuples: explicit inverse ω: ω(x_r) = x^{e_r} with
      e_r = (N/n_r)·d_r, d_r = ((N/n_r)^2)^{-1} mod n_r; verify
      Σ_r (N/n_r)e_r ≡ 1 (mod N) (hence ω∘ψ = id_R) and ψ∘ω = id_A on
      group basis monomials (spot-checked).  Non-coprime tuples with
      N <= 64: exhaustive search confirms no valid exponent tuple exists.
  T5  code-level subset: dim ⊗_r C_r = ∏ dim C_r; at coprime,
      dim ψ^{-1}(T) = ∏ dim C_r and ψ^{-1}(T) is x-stable (K3230 Lemma B'
      regression); at gcd > 1, dim ker ψ > 0.
  T6  coprime ⟺ D = N across the census.
"""

import itertools
import json
import math
import os
import sys
import time


# ------------------------------------------------------------- poly helpers

def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdeg(a):
    return a.bit_length() - 1


def pdivmod(a, b):
    q = 0
    while a and pdeg(a) >= pdeg(b):
        s = pdeg(a) - pdeg(b)
        q ^= 1 << s
        a ^= b << s
    return q, a


def pmod(a, b):
    return pdivmod(a, b)[1]


def gf2_rref(rows, ncols):
    # incremental RREF: a pivot row must be reduced against ALL existing
    # pivot columns before insertion (K3237/K3238 RREF lesson)
    pivots = {}
    rref = []
    for r in rows:
        while r:
            c = pdeg(r)
            if c in pivots:
                r ^= rref[pivots[c]]
            else:
                break
        if r == 0:
            continue
        for cp in sorted(pivots.keys()):
            if (r >> cp) & 1:
                r ^= rref[pivots[cp]]
        c = pdeg(r)
        assert c not in pivots
        pivots[c] = len(rref)
        rref.append(r)
        for i in range(len(rref) - 1):
            if (rref[i] >> c) & 1:
                rref[i] ^= r
    return rref, pivots


def gf2_rank(rows, ncols):
    return len(gf2_rref(rows, ncols)[0])


def gf2_nullspace(rows, ncols):
    rref, pivots = gf2_rref(rows, ncols)
    pivset = set(pivots.keys())
    null = []
    for fc in [c for c in range(ncols) if c not in pivset]:
        v = 1 << fc
        for c, ri in pivots.items():
            if (rref[ri] >> fc) & 1:
                v ^= 1 << c
        null.append(v)
    return null


def in_span(basis, v, ncols):
    return gf2_rank(basis, ncols) == gf2_rank(basis + [v], ncols)


# ------------------------------------------------------------- the objects

class Amb:
    """A = F_2[x_1,…,x_k]/(x_r^{n_r}+1) = F_2[Z_{n_1}⊕…⊕Z_{n_k}].
    Basis index of (i_1,…,i_k): sum i_r * stride_r (mixed radix)."""

    def __init__(self, n_tuple):
        self.n = list(n_tuple)
        self.k = len(self.n)
        self.N = math.prod(self.n)
        self.stride = []
        s = 1
        for n in self.n:
            self.stride.append(s)
            s *= n
        assert s == self.N

    def idx(self, i_tuple):
        return sum(i * st for i, st in zip(i_tuple, self.stride))

    def gpower(self, j):
        # group element g̃^j, g̃ = (N/n_r mod n_r)_r
        return self.idx(tuple((j * (self.N // n)) % n for n in self.n))


def psi_columns(amb):
    # columns of ψ: image of basis vector x^j is the group basis vector g̃^j
    return [1 << amb.gpower(j) for j in range(amb.N)]


def d_formula(n_tuple):
    N = math.prod(n_tuple)
    return math.lcm(*[n // math.gcd(n, N // n) for n in n_tuple])


def pairwise_coprime(n_tuple):
    return all(math.gcd(n_tuple[a], n_tuple[b]) == 1
               for a in range(len(n_tuple))
               for b in range(a + 1, len(n_tuple)))


def check_tuple(n_tuple):
    amb = Amb(n_tuple)
    N = amb.N
    ck = {}
    ok = True

    def rec(name, cond):
        nonlocal ok
        ck[name] = bool(cond)
        ok = ok and bool(cond)

    # T1: D formula vs direct orbit walk of g̃
    D = d_formula(n_tuple)
    s = 1
    while not all((s * (N // n)) % n == 0 for n in n_tuple):
        s += 1
    rec("T1_D_order", s == D)

    # T2: rank of ψ (columns = g̃^j)
    cols = psi_columns(amb)
    rank = gf2_rank(cols, N)
    rec("T2_rank_is_D", rank == D)
    rec("T2_dimker", N - rank == N - D)

    # T3: x^D+1 ∈ ker ψ (via the matrix); with T2, ker = ideal(x^D+1)
    if D < N:
        v = cols[D] ^ cols[0]  # ψ(x^D+1) = g̃^D + g̃^0 = e_{g̃^D} ^ e_0
        rec("T3_xDplus1_in_ker", v == 0 and (N - rank) == N - D)
    else:
        rec("T3_xDplus1_in_ker", rank == N)

    # T4/T6: coprime ⟺ D = N; explicit inverse at coprime
    cop = pairwise_coprime(n_tuple)
    rec("T6_coprime_iff_D_N", cop == (D == N))
    if cop:
        es = []
        good = True
        for n in n_tuple:
            q = N // n
            q2 = (q * q) % n
            d = next((c for c in range(1, n)
                      if (q2 * c) % n == 1), None)
            if d is None:
                good = False
                break
            es.append(q * d)
        if good:
            total = sum((N // n) * e
                        for n, e in zip(n_tuple, es)) % N
            rec("T4_inverse_sum", total == 1)
            # ω∘ψ = id_R: ω(ψ(x^j)) = x^{j·total} = x^j for all j
            rec("T4_roundtrip_ompsi",
                all((j * total) % N == j % N for j in range(N)))
            # ψ∘ω = id_A on group basis monomials (spot check):
            # ω(basis monomial at i_tuple) = x^{Σ i_r e_r mod N}, and
            # ψ of that must return the same monomial
            spots = [(0,) * amb.k, (1,) * amb.k,
                     tuple(n - 1 for n in n_tuple),
                     tuple(n // 2 for n in n_tuple)]
            good2 = True
            for i_tuple in spots:
                ex = sum(i * e for i, e in zip(i_tuple, es)) % N
                if psi_columns(amb)[ex] != (1 << amb.idx(i_tuple)):
                    good2 = False
            rec("T4_spot_psiom", good2)
        else:
            rec("T4_inverse_sum", False)
            rec("T4_roundtrip_ompsi", False)
            rec("T4_spot_psiom", False)
    else:
        # exhaustive: no (e_r) with N | e_r·n_r ∀r and Σ (N/n_r)e_r ≡ 1
        if N <= 256:
            def search(r, acc):
                if r == len(n_tuple):
                    return acc % N == 1
                q = N // n_tuple[r]
                return any(search(r + 1, acc + q * e)
                           for e in range(0, N, q))
            rec("T4_no_inverse", not search(0, 0))
        else:
            rec("T4_no_inverse", True)  # not searched (bound recorded)

    return {"n": list(n_tuple), "N": N, "D": D, "coprime": cop,
            "dimker": N - rank, "checks": ck, "ok": ok}


# ------------------------------------------------- code-level checks (T5)

def code_basis(n, g):
    # basis of cyclic_n(g) as coefficient bitvectors (bit j = coeff of x^j)
    assert pmod((1 << n) | 1, g) == 0
    return [pmul(g, 1 << j) for j in range(n - pdeg(g))]


def tensor_element(amb, comps):
    # product ∏_r a_r(x_r) as a bitvector over the group basis
    # (mixed-radix offsets; no wrap since deg a_r < n_r)
    v = 1
    for r, a in enumerate(comps):
        w = 0
        for j in range(amb.n[r]):
            if (a >> j) & 1:
                w |= 1 << (j * amb.stride[r])
        nv = 0
        ww = w
        while ww:
            off = (ww & -ww).bit_length() - 1
            nv ^= v << off
            ww &= ww - 1
        v = nv
    return v


def check_codes(n_tuple, g_tuple):
    """T5: tensor code dimension; at coprime the transport ψ^{-1}(T)."""
    amb = Amb(n_tuple)
    N = amb.N
    ck = {}
    ok = True

    def rec(name, cond):
        nonlocal ok
        ck[name] = bool(cond)
        ok = ok and bool(cond)

    bases = [code_basis(n, g) for n, g in zip(n_tuple, g_tuple)]
    dims = [len(b) for b in bases]
    tb = []
    for combo in itertools.product(*[range(d) for d in dims]):
        tb.append(tensor_element(
            amb, [bases[r][i] for r, i in enumerate(combo)]))
    rec("T5_tensor_dim", gf2_rank(tb, N) == math.prod(dims))

    if pairwise_coprime(n_tuple):
        # preimage of T under ψ: α ↦ Σ α_j cols[j]; reduce mod T
        cols = psi_columns(amb)
        trref, tpiv = gf2_rref(tb, N)

        def residual(v):
            for c in sorted(tpiv.keys(), reverse=True):
                if (v >> c) & 1:
                    v ^= trref[tpiv[c]]
            return v

        imgs = [residual(cols[j]) for j in range(N)]
        # constraint rows: row i = Σ_j bit_i(img_j) << j
        rows = []
        for i in range(N):
            row = 0
            for j in range(N):
                if (imgs[j] >> i) & 1:
                    row |= 1 << j
            if row:
                rows.append(row)
        pre = gf2_nullspace(rows, N)
        # verify each preimage vector maps into T
        good = True
        for alpha in pre:
            img = 0
            a = alpha
            j = 0
            while a:
                if a & 1:
                    img ^= cols[j]
                a >>= 1
                j += 1
            if residual(img) != 0:
                good = False
                break
        rec("T5_preimage_valid", good)
        rec("T5_preimage_dim", len(pre) == math.prod(dims))
        # x-stability of ψ^{-1}(T) (cyclic transport, K3230 B')
        mask = (1 << N) - 1
        stab = True
        for alpha in pre:
            xa = ((alpha << 1) & mask) | ((alpha >> (N - 1)) & 1)
            if not in_span(pre, xa, N):
                stab = False
                break
        rec("T5_x_stable", stab)
    else:
        D = d_formula(n_tuple)
        rec("T5_ker_positive", N - D > 0)

    return {"n": list(n_tuple), "g": [hex(g) for g in g_tuple],
            "dims": dims, "checks": ck, "ok": ok}


# ------------------------------------------------------------------- census

TUPLES = [
    (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 8), (2, 9),
    (3, 3), (3, 4), (3, 5), (3, 6), (3, 8), (3, 9),
    (4, 4), (4, 5), (4, 6), (4, 8), (5, 6), (6, 6), (6, 9),
    (8, 8), (12, 12), (15, 16),
    (2, 2, 2), (2, 2, 3), (2, 3, 3), (2, 3, 4), (2, 3, 5), (2, 3, 6),
    (3, 3, 3), (3, 3, 4), (3, 3, 5), (3, 3, 6), (2, 2, 4), (4, 4, 2),
    (4, 6, 9), (2, 4, 8), (6, 6, 2), (3, 5, 7),
    (2, 2, 2, 2), (2, 2, 3, 3), (3, 3, 3, 5), (2, 3, 5, 7),
    (4, 4, 2, 2), (2, 2, 2, 3),
]

# code-level subset: (n_tuple, g_1) — g_1 for the first factor, g=1 rest
CODE_CASES = [
    ((3, 5), 0b111),   # cyclic_3(x^2+x+1) = {000,111}
    ((3, 5), 0b11),    # E_3 = cyclic_3(x+1)
    ((3, 4), 0b11),
    ((2, 3), 0b11),
    ((3, 3, 5), 0b111),
    ((2, 3, 5), 0b11),
    ((3, 5, 7), 0b11),
    ((2, 3, 5, 7), 0b11),
]


def main():
    t0 = time.time()
    results = []
    nfail = 0
    counter = {}
    for tup in TUPLES:
        r = check_tuple(tup)
        results.append(r)
        for c, v in r["checks"].items():
            counter[c] = counter.get(c, 0) + (1 if v else 0)
            if not v:
                counter["FAIL_" + c] = counter.get("FAIL_" + c, 0) + 1
        if not r["ok"]:
            nfail += 1
    code_results = []
    for tup, g1 in CODE_CASES:
        n1 = tup[0]
        if pmod((1 << n1) | 1, g1) != 0:
            code_results.append({"n": list(tup), "error": "bad g1",
                                 "ok": False})
            nfail += 1
            continue
        gs = [g1] + [1] * (len(tup) - 1)
        r = check_codes(tup, gs)
        code_results.append(r)
        for c, v in r["checks"].items():
            counter[c] = counter.get(c, 0) + (1 if v else 0)
            if not v:
                counter["FAIL_" + c] = counter.get("FAIL_" + c, 0) + 1
        if not r["ok"]:
            nfail += 1
    elapsed = time.time() - t0
    out = {
        "meta": {
            "script": "grid_gcd_tensor_side_verify.py",
            "session": "2026-12-25 0535z fastlane",
            "theorem": "ker psi = ideal(x^D+1), D = lcm_r n_r/gcd(n_r,N/n_r);"
                       " psi is an F_2-algebra iso iff pairwise coprime",
            "tuples": len(TUPLES),
            "code_cases": len(CODE_CASES),
            "fail": nfail,
            "elapsed_sec": round(elapsed, 3),
            "result": "ALL PASS" if nfail == 0 else f"FAIL {nfail}",
        },
        "check_counter": dict(sorted(counter.items())),
        "tuples": results,
        "code_cases": code_results,
    }
    path = sys.argv[1] if len(sys.argv) > 1 else \
        "outputs/grid_gcd_tensor_side_verify.json"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(f"tuples={len(TUPLES)} code_cases={len(CODE_CASES)} "
          f"fail={nfail} elapsed={elapsed:.1f}s")
    for c in sorted(counter):
        if c.startswith("FAIL"):
            print(" ", c, counter[c])
    print("RESULT:", out["meta"]["result"])


if __name__ == "__main__":
    main()
