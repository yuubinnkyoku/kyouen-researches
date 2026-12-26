"""Sanity check: the same orbit-union model/solver must recover a known B_pseudo-invariant cover."""
from __future__ import annotations

import json
import time
from collections import Counter

import numpy as np

from common import HERE, P, SL, mm, mpow, orbit_sizes, order_linear, order_projective, perm_and_orbits
from solve_all import Y0_PATH, validate_witness


def main():
    geo = SL.Geo()
    PSEUDO = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
    B = np.array(PSEUDO, dtype=int).reshape(4, 4) % P
    print("B_pseudo=\n", B)
    assert geo.is_symplectic(B)
    assert np.array_equal(mpow(B, 2), (6 * np.eye(4, dtype=int)) % P)
    lin = order_linear(B)
    proj, scalar = order_projective(B)
    perm, pmap, orbs = perm_and_orbits(geo, B)
    print("linear order", lin, "projective order", proj, "scalar", scalar,
          "orbits", len(orbs), orbit_sizes(orbs))
    assert len(orbs) == 204 and orbit_sizes(orbs) == {1: 8, 2: 196}
    # every orbit invariant and partition exact
    flat = [x for o in orbs for x in o]
    assert sorted(flat) == list(range(400))
    for o in orbs:
        assert set(perm[x] for x in o) == set(o)
    t0 = time.time()
    res = SL.solve_orbits_cpsat(geo, orbs, time_limit=60.0, workers=8, seed=20261226,
                                mode="feasible", max_solutions=1)
    print("CP-SAT", res["status"], "elapsed", res["elapsed"], "sols", res["n_solutions_returned"],
          "conflicts", res.get("conflict_count"), "branches", res.get("branches"))
    assert res["status"] in ("OPTIMAL", "FEASIBLE") and res["n_solutions_returned"] >= 1
    Y0 = json.loads(Y0_PATH.read_text())["solution"]
    w = validate_witness(geo, res["solutions"][0], Y0)
    print("witness valid", w["valid_2cover"], "loads", w["loads_hist"], "profile_label", w["profile_label"],
          "overlapY0", w["overlapY0"], "sha", w["sha256_csv"][:16])
    assert w["valid_2cover"]
    print("SANITY OK wall", round(time.time() - t0, 2))
    (HERE / "sanity_baseline.json").write_text(json.dumps(dict(
        matrix=B.tolist(), linear_order=lin, projective_order=proj, scalar=scalar,
        n_orbits=len(orbs), orbit_sizes=orbit_sizes(orbs),
        cpsat=dict(status=res["status"], elapsed=res["elapsed"],
                   n_solutions_returned=res["n_solutions_returned"]),
        witness=dict(valid_2cover=w["valid_2cover"], loads_hist=w["loads_hist"],
                     profile_label=w["profile_label"], overlapY0=w["overlapY0"],
                     sha256_csv=w["sha256_csv"]),
    ), indent=1) + "\n")


if __name__ == "__main__":
    main()

