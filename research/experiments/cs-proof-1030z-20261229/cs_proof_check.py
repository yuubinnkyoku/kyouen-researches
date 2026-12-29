#!/usr/bin/env python3
"""cs_proof_check.py - machine verification of the CS THEOREM proof core.

CS(R): H(R,X,z) depends only on (min(cs_1,R),...,min(cs_R,R), min(z,R)),
where cs_i(X) = #{piles of X with min(x,R) = i} (cs_R = #{x >= R}).

Proof (hand, induction on R; this file verifies its arithmetic core):
  - Theorem L (proved, K3769): WLOG all piles <= R.
  - Engine moves: one child per DISTINCT value v of X:
      v >= 2: reduce one v-pile to v-1 (z unchanged)
      v == 1: remove one 1-pile (z -> z+1); X=(1,) gives the empty child
    plus, if z >= 1: the z-child 1 XOR H(R-1, X, z-1).
  - Lemma D (induction step): if trunc_R(cs) = trunc_R(cs') (componentwise
    min(cs_i,R)), then
      (a) the distinct-value sets agree (v present iff min(cs_v,R) >= 1),
      (b) for every move type, the children's level-(R-1) truncated count
          vectors agree, where a child's level-(R-1) counts are
          t_u = min(cs_u(child), R-1)  for u <= R-2
          t_{R-1} = min(cs_{R-1}(child) + cs_R(child), R-1)
          (value-R piles bucket to R-1 at level R-1),
      (c) min(z_child, R-1) is determined by min(z, R) for every move type,
      (d) the empty child (X=(1,)) is determined by trunc_R(cs) for R >= 2.
    Then CS(R-1) (the IH) makes corresponding option values equal, so the
    option SETS are equal, so the mex values are equal.

Checks:
  D1: Lemma D (a),(b),(d) exhaustively for R=2..6 over all count vectors
      cs, cs' in {0..R+2}^R with equal truncation (covers the boundary).
  D4: Lemma D (c) for R=2..6, all z, z' in 0..R+2 with min(z,R)=min(z',R).
  D2: CS directly, exhaustive for R=1,2,3 over ALL count vectors in
      {0..R+1}^R (piles <= R, one count level beyond the truncation),
      z in 0..R+1, grouped by (trunc, min(z,R)).
  D3: CS directly, random pairs for R=4,5,6: two compositions with equal
      truncation but different actual counts (counts beyond the truncation
      and piles > R mixed in), z in {0, R, R+3}.
"""
import sys
import random
from itertools import product
from engine import H

random.seed(20261229)


def trunc(cs, level):
    return tuple(min(c, level) for c in cs)


def child_counts(cs, v):
    """count vector of the child after the v-move (cs: tuple 1..R -> use list)."""
    c = list(cs)
    c[v - 1] -= 1
    if v >= 2:
        c[v - 2] += 1
    return tuple(c)


def level_counts(cs_child, R):
    """level-(R-1) truncated count vector of a child with piles <= R."""
    lev = R - 1
    t = [0] * lev
    for u in range(1, lev):
        t[u - 1] = min(cs_child[u - 1], lev)
    t[lev - 1] = min(cs_child[lev - 1] + cs_child[R - 1], lev)
    return tuple(t)


def comp_from_counts(cs):
    """composition (sorted tuple) from count vector cs (piles <= len(cs))."""
    X = []
    for i, c in enumerate(cs):
        X.extend([i + 1] * c)
    return tuple(sorted(X, reverse=True))


def d1_lemma(R):
    """Lemma D (a),(b),(d) exhaustive over {0..R+2}^R pairs."""
    rng = range(0, R + 3)
    vecs = list(product(rng, repeat=R))
    by_trunc = {}
    for cs in vecs:
        by_trunc.setdefault(trunc(cs, R), []).append(cs)
    fails = 0
    checks = 0
    for cs in vecs:
        tc = trunc(cs, R)
        for cs2 in by_trunc[tc]:
            if cs2 < cs:
                continue  # ordered pairs once
            # (a) distinct-value sets
            ta = {v for v in range(1, R + 1) if cs[v - 1] >= 1}
            tb = {v for v in range(1, R + 1) if cs2[v - 1] >= 1}
            checks += 1
            if ta != tb:
                fails += 1
                continue
            # (b) children level-(R-1) truncated vectors per move type
            for v in ta:
                if level_counts(child_counts(cs, v), R) != \
                        level_counts(child_counts(cs2, v), R):
                    fails += 1
            # (d) empty-child determination (R >= 2)
            e1 = (cs[0] == 1 and all(c == 0 for c in cs[1:]))
            e2 = (cs2[0] == 1 and all(c == 0 for c in cs2[1:]))
            if tc == tuple([1] + [0] * (R - 1)) and e1 != e2:
                fails += 1
    return checks, fails


def d4_z(R):
    """Lemma D (c): min(z_child,R-1) determined by min(z,R)."""
    fails = 0
    for z in range(0, R + 3):
        for z2 in range(0, R + 3):
            if min(z, R) != min(z2, R):
                continue
            # v-reduction: z unchanged; removal: z+1; z-move: z-1 (z>=1)
            a = [min(z, R - 1), min(z + 1, R - 1),
                 min(z - 1, R - 1) if z >= 1 else None]
            b = [min(z2, R - 1), min(z2 + 1, R - 1),
                 min(z2 - 1, R - 1) if z2 >= 1 else None]
            if a != b:
                fails += 1
    return fails


def d2_exhaustive(R):
    """CS direct check over all count vectors {0..R+1}^R, z in 0..R+1."""
    vecs = list(product(range(0, R + 2), repeat=R))
    by_key = {}
    fails = 0
    groups = 0
    for cs in vecs:
        X = comp_from_counts(cs)
        for z in range(0, R + 2):
            key = (trunc(cs, R), min(z, R))
            v = H(R, X, z)
            if key in by_key:
                if by_key[key] != v:
                    fails += 1
            else:
                by_key[key] = v
    groups = len(by_key)
    return len(vecs), groups, fails


def rand_comp_from_trunc(R, tc):
    """composition whose truncation is tc, with counts varying beyond R."""
    cs = []
    for i, c in enumerate(tc):
        if c < R:
            cs.append(c)
        else:
            cs.append(random.randint(R, R + 3))
    # optionally turn some value-R piles into big piles (same bucket)
    X = []
    for i, c in enumerate(cs):
        val = i + 1
        if val == R and random.random() < 0.5:
            val = random.randint(R, R + 6)
        X.extend([val] * c)
    return tuple(sorted(X, reverse=True))


def d3_random(R, npairs):
    fails = 0
    for _ in range(npairs):
        tc = tuple(random.randint(0, R) for _ in range(R))
        if all(c == 0 for c in tc):
            continue  # both empty; trivial
        X1 = rand_comp_from_trunc(R, tc)
        X2 = rand_comp_from_trunc(R, tc)
        for z in (0, R, R + 3):
            if H(R, X1, z) != H(R, X2, z):
                fails += 1
    return fails


if __name__ == "__main__":
    total_fails = 0
    for R in range(2, 7):
        checks, fails = d1_lemma(R)
        total_fails += fails
        print(f"D1 Lemma D (a),(b),(d) R={R}: {checks} pair-checks, FAIL={fails}")
    for R in range(2, 7):
        fails = d4_z(R)
        total_fails += fails
        print(f"D4 z-determination R={R}: FAIL={fails}")
    for R in (1, 2, 3):
        n, groups, fails = d2_exhaustive(R)
        total_fails += fails
        print(f"D2 exhaustive CS R={R}: {n} comps x z, {groups} keys, FAIL={fails}")
    for R in (4, 5, 6):
        fails = d3_random(R, 500)
        total_fails += fails
        print(f"D3 random CS R={R}: 500 pairs x 3 z, FAIL={fails}")
    print("RESULT:", "ALL PASS" if total_fails == 0 else f"FAILS={total_fails}")
