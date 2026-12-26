"""Outer-coset PGSp(4,7) involutions: construct representatives, verify multiplier, get line orbits."""
from __future__ import annotations

import time

import numpy as np

from common import (HERE, J, P, SL, mm, mpow, order_linear, order_projective,
                    orbit_sizes, partition_id, perm_and_orbits, write_json)


def build_outer_reps():
    reps = {}
    M1 = np.array([[2, 0, 0, 0],
                   [0, 2, 0, 0],
                   [0, 0, 5, 0],
                   [0, 0, 0, 5]], dtype=int) % P
    reps["outer2_split_diag_2255"] = dict(
        family="outer PGSp involution, split type (g^2=4I scalar square; multiplier mu=3 nonsquare)",
        matrix=M1.tolist(), expected_proj_order=2, expected_multiplier=3, expected_type="split",
        note="lead-provided diag(2,2,5,5); GSp multiplier 3; -mu=4 square",
    )
    M2 = np.array([[2, 0, 0, 0],
                   [0, 5, 0, 0],
                   [0, 0, 5, 0],
                   [0, 0, 0, 2]], dtype=int) % P
    reps["outer2_split_diag_2552"] = dict(
        family="outer PGSp involution, split type (g^2=4I scalar square; multiplier mu=3 nonsquare)",
        matrix=M2.tolist(), expected_proj_order=2, expected_multiplier=3, expected_type="split",
        note="lead-provided diag(2,5,5,2); GSp multiplier 3",
    )
    # nonsplit outer involution: A = [[1,3],[3,6]] symmetric with A^2=3I, g=diag(A,A)
    A = np.array([[1, 3], [3, 6]], dtype=int) % P
    assert np.array_equal(mpow(A, 2), (3 * np.eye(2, dtype=int)) % P)
    M3 = np.block([[A, np.zeros((2, 2), dtype=int)],
                   [np.zeros((2, 2), dtype=int), A]]) % P
    reps["outer2_nonsplit_diag_AA"] = dict(
        family="outer PGSp involution, nonsplit type (g^2=3I scalar nonsquare; multiplier mu=3 nonsquare)",
        matrix=M3.tolist(), expected_proj_order=2, expected_multiplier=3, expected_type="nonsplit",
        note="A=[[1,3],[3,6]] symmetric, A^2=3I; g=diag(A,A) in GSp(J) multiplier 3",
    )
    return reps


def gsp_multiplier(M):
    M = np.array(M, dtype=int) % P
    S = mm(mm(M.T, J), M)
    # S should equal mu*J
    for mu in range(1, P):
        if np.array_equal(S, (mu * J) % P):
            return mu
    return None


def main():
    t0 = time.time()
    geo = SL.Geo()
    reps = build_outer_reps()
    out = dict(kind="outer_PGSp_involutions", reps={})
    for name, rec in reps.items():
        M = np.array(rec["matrix"], dtype=int) % P
        mu = gsp_multiplier(M)
        assert mu == rec["expected_multiplier"], (name, mu)
        # in Sp iff multiplier 1
        assert mu != 1
        lin = order_linear(M)
        proj, scalar = order_projective(M)
        assert proj == 2
        assert np.array_equal(mpow(M, 2), (scalar * np.eye(4, dtype=int)) % P)
        # multiplier of M^2 is mu^2; multiplier of scalar*I is scalar^2
        assert mu * mu % P == scalar * scalar % P
        is_scalar_square = scalar in (1, 2, 4)
        typ = "split" if is_scalar_square else "nonsplit"
        assert typ == rec["expected_type"], (name, scalar, typ)
        perm, pmap, orbs = perm_and_orbits(geo, M)
        r = dict(rec)
        r.update(multiplier=mu, linear_order=lin, projective_order=proj,
                 proj_power_scalar=scalar,
                 scalar_square=is_scalar_square, type=typ,
                 n_orbits=len(orbs), orbit_sizes=orbit_sizes(orbs),
                 partition_id=partition_id(orbs),
                 fixed_lines=sum(1 for o in orbs if len(o) == 1),
                 fixed_points=sum(1 for i, p in enumerate(pmap) if p == i),
                 orbits=orbs)
        out["reps"][name] = r
        print(f"{name:26s} mu={mu} lin={lin} proj={proj} scalar={scalar} type={typ:8s} "
              f"orbits={len(orbs):3d} sizes={orbit_sizes(orbs)} fixedlines={r['fixed_lines']} "
              f"fixedpts={r['fixed_points']} pid={r['partition_id']}", flush=True)
    out["elapsed_s"] = round(time.time() - t0, 2)
    write_json(HERE / "outer_probe.json", out)
    print("wrote outer_probe.json elapsed", out["elapsed_s"])


if __name__ == "__main__":
    main()

