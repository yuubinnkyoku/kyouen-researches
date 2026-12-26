"""Classify outer PGSp(4,7) projective involutions; verify canonical reps and conjugacy."""
from __future__ import annotations

import json

import numpy as np

from common import (HERE, J, P, SL, mm, minv, mpow, order_linear, order_projective,
                    orbit_sizes, partition_id, perm_and_orbits, write_json)


def gsp_multiplier(M):
    S = mm(mm(np.array(M, dtype=int).T % P, J), np.array(M, dtype=int) % P)
    for mu in range(1, P):
        if np.array_equal(S, (mu * J) % P):
            return mu
    return None


def scalar_val(A):
    A = np.asarray(A, dtype=int) % P
    c = int(A[0, 0])
    if c and np.array_equal(A, (c * np.eye(4, dtype=int)) % P):
        return c
    return None


def main():
    geo = SL.Geo()
    g0 = np.diag([1, 1, 6, 6]) % P                 # involution, outer multiplier -1=6
    M1 = np.diag([2, 2, 5, 5]) % P                 # = 2*g0, scalar == 1
    M2 = np.diag([2, 5, 5, 2]) % P
    A = np.array([[1, 3], [3, 6]], dtype=int) % P
    M3 = np.block([[A, np.zeros((2, 2), dtype=int)],
                   [np.zeros((2, 2), dtype=int), A]]) % P
    h = np.array([[1, 0, 0, 0],
                  [0, 0, 0, 6],
                  [0, 0, 1, 0],
                  [0, 1, 0, 0]], dtype=int) % P
    assert SL.Geo.is_symplectic(geo, h)
    assert np.array_equal(mm(mm(h, M1), minv(h)), M2)
    assert np.array_equal(M1, (2 * g0) % P)
    out = dict(conjugacy=dict(h_symplectic=True, h_M1_hinv_eq_M2=True, M1_eq_2_g0=True),
               reps={})
    for name, M in [("split_involution_g0_1166", g0), ("split_M1_2255", M1),
                    ("split_M2_2552", M2), ("nonsplit_M3_AA", M3)]:
        mu = gsp_multiplier(M)
        assert mu is not None and mu != 1
        lin = order_linear(M)
        proj, scalar = order_projective(M)
        assert proj == 2
        sq = scalar_val(mpow(M, 2))
        assert sq == scalar
        perm, pmap, orbs = perm_and_orbits(geo, M)
        rec = dict(matrix=M.tolist(), multiplier=mu, linear_order=lin, projective_order=proj,
                   square_scalar=sq, square_scalar_is_square=(sq in (1, 2, 4)),
                   type=("split" if sq in (1, 2, 4) else "nonsplit"),
                   n_orbits=len(orbs), orbit_sizes=orbit_sizes(orbs),
                   fixed_lines=sum(1 for o in orbs if len(o) == 1),
                   fixed_points=sum(1 for i, p in enumerate(pmap) if p == i),
                   partition_id=partition_id(orbs), orbits=orbs, perm=perm)
        out["reps"][name] = rec
        print(f"{name:26s} mu={mu} lin={lin:2d} square={sq} type={rec['type']:8s} "
              f"orbits={len(orbs)} sizes={rec['orbit_sizes']} fixedL={rec['fixed_lines']} "
              f"fixedP={rec['fixed_points']} pid={rec['partition_id']}", flush=True)
    # g0 and M1 scalar multiples -> identical projective action
    assert out["reps"]["split_involution_g0_1166"]["perm"] == out["reps"]["split_M1_2255"]["perm"]
    # all scalar multiples c*g (c=1..6) of split g0: square scalar = c^2; mult = c^2*(-1)
    # all scalar multiples c*M3: square scalar = c^2*3 (c^2 in {1,2,4}) -> {3,6,5} all nonsquares
    sq_split = {}
    sq_nonsplit = {}
    for c in range(1, 7):
        gs = (c * g0) % P
        gn = (c * M3) % P
        for label, X, d in [("split", gs, sq_split), ("nonsplit", gn, sq_nonsplit)]:
            mu = gsp_multiplier(X)
            s = scalar_val(mpow(X, 2))
            assert s is not None and mu is not None and mu != 1
            proj, scalar = order_projective(X)
            assert proj == 2 and scalar == s
            perm, pmap, orbs = perm_and_orbits(geo, X)
            base = out["reps"]["split_involution_g0_1166"] if label == "split" else out["reps"]["nonsplit_M3_AA"]
            assert perm == base["perm"], (label, c)
            d[str(c)] = dict(multiplier=mu, square_scalar=s, linear_order=order_linear(X),
                             same_projective_action_as=("g0" if label == "split" else "M3"))
    out["scalar_multiples"] = dict(split_g0=sq_split, nonsplit_M3=sq_nonsplit)
    print("split scalar multiples c -> (mu, square scalar):",
          {c: (v["multiplier"], v["square_scalar"]) for c, v in sq_split.items()})
    print("nonsplit scalar multiples c -> (mu, square scalar):",
          {c: (v["multiplier"], v["square_scalar"]) for c, v in sq_nonsplit.items()})
    write_json(HERE / "outer_classification.json", out)
    print("wrote outer_classification.json")


if __name__ == "__main__":
    main()

