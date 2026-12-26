"""Construct canonical projective-order 5 and 7 reps in Sp(4,7); inspect line orbits."""
from __future__ import annotations

import json
import time

import numpy as np

from common import (HERE, J, P, SL, conjugate_to_Sp, mm, mpow, order_linear,
                    order_projective, orbit_sizes, partition_id, perm_and_orbits,
                    write_json)


def build_reps():
    reps = {}

    # --- projective order 5: companion of Phi_5 = x^4+x^3+x^2+x+1, regular irreducible torus ---
    C5 = np.array([[0, 0, 0, 6],
                   [1, 0, 0, 6],
                   [0, 1, 0, 6],
                   [0, 0, 1, 6]], dtype=int) % P
    assert np.array_equal(mpow(C5, 5), np.eye(4, dtype=int))
    assert not np.array_equal(mpow(C5, 1), np.eye(4, dtype=int))
    g5, Jp5, B5 = conjugate_to_Sp(C5)
    reps["order5_reg_irred"] = dict(
        family="semisimple projective order 5", matrix=g5.tolist(), expected_proj_order=5,
        note="companion of Phi_5 conjugated into Sp(J); eigenvalues primitive 5th roots in F_{7^4}",
        linear_order_expected=5,
    )
    # projective-equivalent lift -g5 (g5^5=-I, linear order 10), same projective action
    reps["order5_reg_irred_neg_lift"] = dict(
        family="semisimple projective order 5 (-g5, linear order 10)", matrix=((-g5) % P).tolist(),
        expected_proj_order=5, note="-g5 is projectively identical to g5; line action identical",
        linear_order_expected=10,
    )

    # --- projective order 7: unipotent classes represented by I+N block upper / regular ---
    I2 = np.eye(2, dtype=int)
    Z2 = np.zeros((2, 2), dtype=int)

    def block_u(B):
        return np.block([[I2, np.array(B, dtype=int) % P], [Z2, I2]]) % P

    reps["u7_211_transvection"] = dict(
        family="unipotent order 7, Jordan [2,1,1] (transvection)",
        matrix=block_u([[1, 0], [0, 0]]).tolist(), expected_proj_order=7,
        note="I+N, N^2=0 rank N=1; B=diag(1,0) symmetric",
        linear_order_expected=7,
    )
    reps["u7_22_square_det"] = dict(
        family="unipotent order 7, Jordan [2,2], symmetric B=I det square",
        matrix=block_u([[1, 0], [0, 1]]).tolist(), expected_proj_order=7,
        note="I+N, N^2=0 rank N=2; B=I2 symmetric det 1 square",
        linear_order_expected=7,
    )
    reps["u7_22_nonsquare_det"] = dict(
        family="unipotent order 7, Jordan [2,2], symmetric B=diag(1,3) det nonsquare",
        matrix=block_u([[1, 0], [0, 3]]).tolist(), expected_proj_order=7,
        note="I+N, N^2=0 rank N=2; B=diag(1,3) symmetric det 3 nonsquare",
        linear_order_expected=7,
    )
    # Jordan block [4]: multiplication by z=1+t on F7[t]/(t^4), conjugated into Sp(J)
    C4 = np.array([[1, 0, 0, 0],
                   [1, 1, 0, 0],
                   [0, 1, 1, 0],
                   [0, 0, 1, 1]], dtype=int) % P
    assert np.array_equal(mpow(C4, 7), np.eye(4, dtype=int))
    N4 = (C4 - np.eye(4, dtype=int)) % P
    assert np.array_equal(mpow(N4, 4), np.zeros((4, 4), dtype=int))
    assert not np.array_equal(mpow(N4, 3), np.zeros((4, 4), dtype=int))
    g4, Jp4, B4 = conjugate_to_Sp(C4)
    reps["u7_4_regular"] = dict(
        family="unipotent order 7, Jordan [4] (regular unipotent)",
        matrix=g4.tolist(), expected_proj_order=7,
        note="companion of (z-1)^4, z=1+t on F7[t]/t^4, conjugated into Sp(J)",
        linear_order_expected=7,
    )
    return reps


def main():
    t0 = time.time()
    geo = SL.Geo()
    reps = build_reps()
    out = dict(geometry=dict(points=len(geo.pts), lines=len(geo.lines),
                             build_s=round(geo.build_s, 3)),
               J=J.tolist(), reps={})
    for name, rec in reps.items():
        M = np.array(rec["matrix"], dtype=int) % P
        assert geo.is_symplectic(M), name
        lin = order_linear(M)
        proj, scalar = order_projective(M)
        assert lin == rec["linear_order_expected"], (name, lin, rec["linear_order_expected"])
        assert proj == rec["expected_proj_order"], (name, proj)
        assert np.array_equal(mpow(M, proj), (scalar * np.eye(4, dtype=int)) % P)
        # verify scalar-normalized M^proj
        perm, pmap, orbs = perm_and_orbits(geo, M)
        assert len(orbs) > 0
        r = dict(rec)
        r.update(linear_order=lin, projective_order=proj, proj_power_scalar=scalar,
                 n_orbits=len(orbs), orbit_sizes=orbit_sizes(orbs),
                 partition_id=partition_id(orbs),
                 fixed_lines=sum(1 for o in orbs if len(o) == 1),
                 fixed_points=sum(1 for i, p in enumerate(pmap) if p == i),
                 orbits=orbs)
        out["reps"][name] = r
        print(f"{name:28s} lin={lin:2d} proj={proj:2d} scalar={scalar} orbits={len(orbs):3d} "
              f"sizes={orbit_sizes(orbs)} fixedlines={r['fixed_lines']} fixedpts={r['fixed_points']} "
              f"pid={r['partition_id']}", flush=True)
    out["elapsed_s"] = round(time.time() - t0, 2)
    write_json(HERE / "classes_probe.json", out)
    print("wrote classes_probe.json elapsed", out["elapsed_s"])


if __name__ == "__main__":
    main()
