"""Round 117 driver -- measure the incidence matrix on every board and gate the claims.

Deterministic: no randomness, no wall-clock input.  Writes ``output/incidence.json``.
``--check`` re-runs and compares against the file byte for byte.
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import incidence as INC  # noqa: E402

OUT = os.path.join(HERE, "output")
# The four corpus boards whose cap complex earlier rounds measured.  ``chi(Delta)`` is a
# gate on the *other* complex: it is here to show that the Smith group is blind to what
# the cap complex sees, so the numbers must reproduce the published ones.
PUBLISHED_CHI_DELTA = {"doily": 11, "GQ(2,4)": 27, "W(3,3)": -86, "H(3,4)": 365}
# Fano plane point-line incidence: nonsingular, and 24 = 2^3 * 3 is its determinant.
FANO_EXPECTED_DET = 24


def only(row, keys):
    return {k: row[k] for k in keys if k in row}


def main():
    t0 = time.time()
    record = {"round": 117, "object": "point-line incidence matrix",
              "primes": list(INC.PRIMES), "max_snf_width": INC.MAX_SNF_WIDTH,
              "snf_budget": INC.SNF_BUDGET, "boards": {}, "duals": {},
              "controls": {}, "family": {}, "fragility": {}, "gates": []}
    midline = ("name", "v", "b", "s", "t", "predicted_v", "predicted_b",
               "predicted_nullity", "measured_nullity", "rank_q", "rank_expected",
               "p_ranks")

    # -- the four boards, with their duals -------------------------------------
    primal, duals = [], []
    for name in INC.BOARDS:
        structure = INC.board(name)
        row, drow = INC.analyse_pair(structure)
        record["boards"][name] = only(row, midline + ("snf", "point_gram_ok", "srg_ok"))
        record["duals"][name] = only(drow, midline + ("snf", "point_gram_ok", "is_transpose"))
        primal.append(row)
        duals.append(drow)
        mark = "torsion-free" if row["snf"]["torsion_free"] else "TORSION %s" % row["snf"]["nontrivial"]
        print("%-9s s=%d t=%d  %2dx%-3d rank=%2d nullity=%2d(%2d)  %s" %
              (name, row["s"], row["t"], row["v"], row["b"], row["rank_q"],
               row["measured_nullity"], row["predicted_nullity"], mark))

    # -- controls: linear spaces that are not quadrangles ----------------------
    controls = []
    for maker, q in ((INC.projective_plane, 2), (INC.projective_plane, 3),
                     (INC.projective_plane, 5), (INC.affine_plane, 2),
                     (INC.affine_plane, 3), (INC.affine_plane, 5)):
        structure = maker(q)
        row = INC.analyse_control(structure)
        mat = INC.incidence(structure)
        row["square"] = row["v"] == row["b"]
        if row["square"]:
            row["det"] = abs(INC.SP.det_bareiss(mat))
            row["det_matches"] = row["det"] == abs(_prod(row["snf"]["factors"]))
        else:
            row["det"] = None
            row["det_matches"] = None
        record["controls"][structure["name"]] = row
        controls.append(row)
        print("%-9s %2dx%-3d rank=%2d  square=%-5s nontrivial=%s" %
              (row["name"], row["v"], row["b"], row["rank_q"], row["square"],
               row["snf"]["nontrivial"]))

    # -- family: W(3,q) for the primes the corpus can build --------------------
    family = []
    builders = [("W(3,2)", INC.symplectic, 2), ("W(3,3)", INC.symplectic, 3),
                ("W(3,5)", INC.symplectic, 5), ("W(3,7)", INC.symplectic, 7)]
    for _tag, _build, _arg in builders:
        structure = _build(_arg)
        row = INC.analyse(structure)
        entry = only(row, midline + ("snf", "point_gram_ok", "srg_ok"))
        entry["built_independently"] = True
        record["family"][structure["name"]] = entry
        family.append(row)
        rank = row["rank_q"] if row["rank_q"] is not None else row["rank_expected"]
        print("%-9s v=%d b=%d  rank=%s  p-ranks=%s" %
              (row["name"], row["v"], row["b"], rank, sorted(set(row["p_ranks"].values()))))

    # -- the criterion: only these primes can appear, and none of them does ----
    proof = []
    for structure in [INC.board(n) for n in INC.BOARDS] + [INC.symplectic(q) for q in (5, 7)]:
        row = INC.proof_row(structure)
        record.setdefault("proof", {})[row["name"]] = row
        proof.append(row)
        print("%-9s alpha=%2d beta=%2d alpha-beta=%2d  primes=%-12s certificate=%-5s closed=%s" %
              (row["name"], row["alpha"], row["beta"], row["alpha_minus_beta"],
               row["critical_primes"], row["certificate"] if row["certificate"] is not None else "theory",
               row["closed"]))

    # -- shelling: does freeness survive losing a point? ----------------------
    fragile = []
    for name in ("doily", "GQ(2,4)"):
        structure = INC.board(name)
        mat = INC.punctured(structure, 0)
        info = INC.smith_info(mat)
        row = {"name": "%s minus one point" % name, "v": len(mat),
               "b": len(mat[0]), "snf": info, "rank_q": info["rank"],
               "rank_expected": info["rank"],
               "p_ranks": INC.p_rank_scan(mat)}
        record["fragility"][row["name"]] = row
        fragile.append(row)
        print("%-22s %2dx%-3d rank=%2d nontrivial=%s" %
              (row["name"], row["v"], row["b"], row["rank_q"], info["nontrivial"]))

    # -- the decisive control: same parameters, no quadrangle ------------------
    scrambles = []
    for name in ("doily", "GQ(2,4)"):
        row = INC.scramble_switches(INC.board(name), trials=40)
        record.setdefault("scramble", {})[name] = row
        scrambles.append(row)
        print("%-9s scrambles: %d reached, %d torsion-free, %d torsioned  e.g. %s" %
              (name, row["reached"], row["free"], row["torsioned"],
               row["examples"][0]["nontrivial"] if row["examples"] else None))

    # -- gates -----------------------------------------------------------------
    gate_rows = INC.gates(primal, duals, controls, family, [])
    gates = [{"name": n, "ok": ok, "measured": m, "predicted": p} for n, ok, m, p in gate_rows]

    # The criterion.  ``alpha beta (alpha-beta) = (s+1)(t+1)(s+t)(st+1)`` is the identity
    # that lets the critical primes be read off the order alone.
    for row in proof:
        gates.append({
            "name": "criterion %s: alpha beta (alpha-beta) = (s+1)(t+1)(s+t)(st+1)" % row["name"],
            "ok": row["identity_ok"],
            "measured": row["alpha"] * row["beta"] * row["alpha_minus_beta"],
            "predicted": row["critical_product"]})
        if row["certificate"] is not None:
            gates.append({
                "name": "certificate %s: (A A^T)(A A^T - alpha)(A A^T - beta) = 0 exactly" % row["name"],
                "ok": row["certificate"] is True, "measured": row["certificate"], "predicted": True})
        gates.append({
            "name": "closure %s: rank_p = rank_Q at every critical prime" % row["name"],
            "ok": row["closed"], "measured": row["ranks_at_critical"], "predicted": row["rank_q"]})

    # Shelling preserved freeness, so the earlier fragility hypothesis is refuted; the
    # claim recorded is the measured one.
    for row in fragile:
        gates.append({"name": "shelling: %s stays torsion-free" % row["name"],
                      "ok": row["snf"]["torsion_free"], "measured": row["snf"]["nontrivial"], "predicted": []})
    # The decisive control: if any parameter-matched partial linear space has torsion, then
    # freeness is geometric rather than a consequence of v, b, k, r and lambda <= 1.
    for row in scrambles:
        gates.append({"name": "scramble: a parameter-matched non-quadrangle from %s has torsion" %
                              row["source"], "ok": row["torsioned"] > 0,
                      "measured": row["torsioned"], "predicted": ">0"})
        gates.append({"name": "scramble: the parameters of %s do not force freeness" % row["source"],
                      "ok": row["free"] < row["reached"],
                      "measured": "%d/%d free" % (row["free"], row["reached"]), "predicted": "not all"})

    # Hand calibration, independent of every computation above: the Fano plane's
    # incidence determinant is 24, and its Smith factors must multiply to it.
    fano = record["controls"]["PG(2,2)"]
    gates.append({"name": "calibration: Fano |det| = 24", "ok": fano["det"] == FANO_EXPECTED_DET,
                  "measured": fano["det"], "predicted": FANO_EXPECTED_DET})
    for row in controls:
        # Only square controls have a determinant; skipping the wide ones is deliberate
        # rather than vacuous, and the count of such gates is reported below.
        if row["det_matches"] is None:
            continue
        gates.append({"name": "calibration: %s snf product = |det|" % row["name"],
                      "ok": row["det_matches"], "measured": row["det"],
                      "predicted": abs(_prod(row["snf"]["factors"]))})

    # Not a gate: the cap complex's Euler characteristic (K1900, recomputed by no code
    # here) next to the incidence Smith group, so the blindness claim has a fixed
    # reference in the artifact rather than in prose.
    record["reference"] = {
        "chi_delta_published": PUBLISHED_CHI_DELTA,
        "incidence_smith_rank": {name: record["boards"][name]["rank_q"]
                                 for name in PUBLISHED_CHI_DELTA},
        "note": "chi(Delta) differs across the dual pair GQ(2,4)/H(3,4); the incidence "
                "Smith group cannot, because it is transpose-invariant.",
    }
    record["gates"] = gates
    failed = [g for g in gates if not g["ok"]]
    # Wall-clock time stays out of the artifact: it is the one thing that cannot be
    # reproduced, and the byte-identical rerun check is the reason this file is stable.
    record["summary"] = {"gates": len(gates), "failed": len(failed)}
    os.makedirs(OUT, exist_ok=True)
    text = json.dumps(record, indent=1, sort_keys=True) + "\n"
    with open(os.path.join(OUT, "incidence.json"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("\n%d gates, %d failed, %.1fs" % (len(gates), len(failed), time.time() - t0))
    for gate in failed:
        print("  FAIL %s  measured=%r predicted=%r" % (gate["name"], gate["measured"], gate["predicted"]))
    return 1 if failed else 0


def _prod(factors):
    value = 1
    for d in factors:
        value *= d
    return value


def check():
    path = os.path.join(OUT, "incidence.json")
    before = open(path, encoding="utf-8", newline="").read()
    if main() != 0:
        return 2
    after = open(path, encoding="utf-8", newline="").read()
    print("byte-identical rerun:", before == after)
    return 0 if before == after else 3


if __name__ == "__main__":
    sys.exit(check() if "--check" in sys.argv else main())
