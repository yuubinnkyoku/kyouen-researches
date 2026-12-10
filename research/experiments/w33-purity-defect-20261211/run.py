"""Round 80 driver: the defect profile of every board, and the controls.

The artifact is deterministic -- no timings, no timestamps, sorted keys -- so a
second run can be compared byte for byte, which is what the reproducibility test
does.  The sha256 pinned in the knowledge item is the sha256 of this file.

Controls are not decoration.  Each one exercises the same code path on a complex
whose homology is known independently, and two of them are chosen to *break*
something:

  * `rp2_vs_skeleton` keeps the ranks happy while the integral group is Z/2, so
    it shows that the rank formula cannot be read as an integral statement --
    the cokernel identification is doing that work, and the artifact records it;
  * `two_degree_defect` is a four-vertex complex on which the single-cell
    hypothesis fails and the naive formula returns 1 while the truth is 0.
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import defect as D  # noqa: E402


RP2_FACETS = [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
              [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3]]

TETRA = [[0, 1, 2, 3]]

CONTROLS = {
    "disk_vs_circle": {
        "delta": [[0, 1, 2]],
        "m": [[0, 1], [1, 2], [0, 2]],
        "note": "one 2-cell on a circle: Delta is a disk, M is S^1; the "
                "correction term b_{k-1}(M) is what makes the answer 0 and not 1",
    },
    "two_circles_one_filled": {
        "delta": [[0, 1, 2], [3, 4], [4, 5], [3, 5]],
        "m": [[0, 1], [1, 2], [0, 2], [3, 4], [4, 5], [3, 5]],
        "note": "the second circle is left unfilled, so b_{k-1}(Delta) = 1 and the "
                "b_{k-1}(Delta) term of the formula is genuinely used, not a zero",
    },
    "ball_vs_sphere": {
        "delta": TETRA,
        "m": [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]],
        "note": "one 3-cell on S^2: the defect degree is created but killed by "
                "the class of M, so the new group is free of rank 0",
    },
    "rp2_vs_skeleton": {
        "delta": RP2_FACETS,
        "m": [[i, j] for i in range(6) for j in range(i + 1, 6)],
        "note": "the 6-vertex RP^2 against its 1-skeleton K_6.  Ranks agree with "
                "the formula, and the integral cokernel is Z/2, which no rank "
                "computation can see -- this is why (iii) is stated as a cokernel",
    },
    "two_degree_defect": {
        "delta": TETRA,
        "m": [[0, 1, 2], [0, 1, 3], [0, 2, 3]],
        "note": "Delta is a 3-ball and M a disk, but the defect sits in degrees "
                "2 and 3.  The hypothesis fails and the naive formula is wrong: "
                "this control exists to be a counterexample",
    },
}


def control_report(name, spec):
    delta_levels = D.CP3.masks_from_facets(spec["delta"])
    m_levels = D.CP3.masks_from_facets(spec["m"])
    profile = D.face_difference(delta_levels, m_levels)
    hom_delta = D.exact_homology_of_masks(spec["delta"])
    hom_m = D.exact_homology_of_masks(spec["m"])
    depth = max(len(delta_levels), len(m_levels))
    beta_delta = D.pad(D.betti(hom_delta), depth)
    beta_m = D.pad(D.betti(hom_m), depth)
    singular = D.singular_degree(profile)

    out = {
        "note": spec["note"],
        "f_delta": [len(level) for level in delta_levels],
        "f_m": [len(level) for level in m_levels],
        "profile": profile,
        "singular": list(singular) if singular else None,
        "betti_delta": beta_delta,
        "betti_m": beta_m,
        "torsion_delta": D.torsion(hom_delta),
        "torsion_m": D.torsion(hom_m),
    }
    if singular:
        k, n = singular
        D.relative_differential_is_zero(delta_levels, m_levels, k, D.defect_cells(delta_levels, m_levels))
        out["k"] = k
        out["n"] = n
        out["predicted_rank"] = D.predicted_rank(n, k, beta_m, beta_delta)
        out["observed_rank"] = beta_delta[k]
        out["agrees"] = out["predicted_rank"] == out["observed_rank"]
        if not out["agrees"]:
            D.fail("control disagrees with the exact sequence", name, out)
    else:
        # The naive reading: use the highest degree where the defect is nonzero.
        top = max(row["dim"] for row in profile if row["added"])
        n_top = [row for row in profile if row["dim"] == top][0]["added"]
        out["naive_k"] = top
        out["naive_n"] = n_top
        out["naive_predicted_rank"] = n_top - beta_m[top - 1] + beta_delta[top - 1]
        out["observed_rank"] = beta_delta[top] if top < len(beta_delta) else 0
        out["naive_agrees"] = out["naive_predicted_rank"] == out["observed_rank"]
        if out["naive_agrees"]:
            D.fail("the two-degree control was supposed to break the naive formula", name)
    return out


def board_report(name):
    return D.analyse_board(name)


def build():
    boards = {}
    for name in D.BOARDS:
        boards[name] = board_report(name)
    controls = {name: control_report(name, spec) for name, spec in sorted(CONTROLS.items())}
    applied = {b: r for b, r in boards.items() if r.get("applied")}
    return {
        "round": 80,
        "theorem": (
            "Let M be a subcomplex of the finite simplicial complex Delta with "
            "Delta_j = M_j for every j != k, and n = |Delta_k \\ M_k|.  Then "
            "C_*(Delta, M) is Z^n in degree k with zero differentials, and "
            "H_k(M) -> H_k(Delta) -> Z^n -> H_{k-1}(M) -> H_{k-1}(Delta) -> 0 "
            "is exact.  Hence H_k(Delta)/im H_k(M) is free, and if H_k(M) = 0 "
            "then rank H_k(Delta) = n - b_{k-1}(M) + b_{k-1}(Delta)."
        ),
        "boards": boards,
        "controls": controls,
        "summary": {
            "applied_on": sorted(applied),
            "row": {b: {"k": r["k"], "n": r["n"], "b_m": r["betti_m"][r["k"] - 1],
                        "b_delta": r["betti_delta"][r["k"] - 1],
                        "rank_delta_k": r["observed_rank"],
                        "defect_image_rank": r["defect_image_rank"]}
                    for b, r in applied.items()},
            "not_applied": {b: r["reason"] for b, r in boards.items() if not r.get("applied")},
        },
        "inputs": {
            "face_lists": "round 65 morse.py board_complexes (maximum caps by exhaustive enumeration)",
            "homology": "round 78 cp3.analyse: Morse compression then exact Smith normal form",
            "degree_precedent": "K1899 Theorem B covers i <= tau-3; this round is degree tau-1",
        },
    }


def serialise(payload):
    return json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def main(path=None):
    payload = build()
    text = serialise(payload)
    if path is None:
        path = os.path.join(HERE, "output", "defect.json")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote", path)
    print("sha256", digest)
    for name, row in payload["summary"]["row"].items():
        print("%-10s k=%d n=%-5d b_{k-1}(M)=%-4d b_{k-1}(delta)=%-4d rank H_k(delta)=%-4d"
              % (name, row["k"], row["n"], row["b_m"], row["b_delta"], row["rank_delta_k"]))
    for name in payload["summary"]["not_applied"]:
        print("not applied:", name, "--", payload["summary"]["not_applied"][name])
    return digest


if __name__ == "__main__":
    import sys

    main(sys.argv[1] if len(sys.argv) > 1 else None)
