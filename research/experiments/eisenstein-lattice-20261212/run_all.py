"""Deterministic driver: the q = 4 safe-set game on the Eisenstein patch.

Writes output/results.json (sorted keys, exact integers only -- no
timestamps, no randomness, no floats), so two runs must agree byte for byte
as long as every search completes (all statuses here are "complete").

Sections
--------
1. checks: primary vs independent predicate recount for every 4-subset of
   n <= 4, symmetry-group order/closure, group action on forbidden quads,
   and the Grundy/winner consistency identities from grundy.analyze.
2. boards.eisenstein: full analysis for n = 1..5 (forbidden counts + orbits,
   winner, g(empty), Grundy distribution, max Grundy, K_n / s_n with counts
   and orbits, winning first moves as point orbits).
3. boards.eisenstein_n6: forbidden count only, exact K_6 by branch and
   bound, bounded search for s_6 (timeboxed; honest status on timeout).
   No Grundy at n = 6 (2^36 states -- explicitly out of scope).
4. square_baseline: same engine on the square embedding for n = 1..5
   (forbidden counts, winner, K_n, Grundy distribution).
"""

import hashlib
import json
import os
import time

import geom
import grundy

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(BASE, "output", "results.json")


def group_preserves_forbidden(n, quads):
    """Every image of a forbidden quad under the patch group is forbidden."""
    group = geom.symmetry_group(n)
    fset = set(quads)
    for q in quads:
        for gperm in group:
            image = tuple(sorted(gperm[k] for k in q))
            if image not in fset:
                return False
    return True


def check_section():
    checks = {"primary_vs_independent": {}, "symmetry_group": {}}
    # full recount with both predicates for n <= 4
    for n in range(1, 5):
        prim = set(geom.forbidden_quads(n))
        indep = set(geom.independent_quads(n))
        mism = len(prim ^ indep)
        checks["primary_vs_independent"][str(n)] = {
            "n_4subsets": _binom(n * n, 4),
            "n_forbidden_primary": len(prim),
            "n_forbidden_independent": len(indep),
            "mismatches": mism,
        }
        assert mism == 0, (n, mism)
    # symmetry group + its action on forbidden quads
    for n in range(1, 6):
        group = geom.symmetry_group(n)
        quads = geom.forbidden_quads(n)
        ok = group_preserves_forbidden(n, quads)
        assert ok, n
        checks["symmetry_group"][str(n)] = {
            "order": len(group),
            "expected_order": 1 if n == 1 else 4,
            "preserves_forbidden_quads": ok,
        }
    return checks


def _binom(n, k):
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def grundy_checks(rep):
    """Consistency identities for one analyze() report (all asserted)."""
    dist = {int(k): v for k, v in rep["grundy_distribution"].items()}
    total = sum(dist.values())
    assert total == rep["total_safe"]
    assert rep["winner"] == ("second" if rep["g_empty"] == 0 else "first")
    winning = rep["winning_first_moves"]
    assert (rep["g_empty"] == 0) == (not winning)
    # K / s sanity against the per-size tables
    by_size = {int(k): v for k, v in rep["safe_by_size"].items()}
    assert rep["K"] == max(by_size) and rep["count_K"] == by_size[rep["K"]]
    sat = {int(k): v for k, v in rep["maximal_by_size"].items()}
    assert rep["s"] == min(sat) and rep["count_s"] == sat[rep["s"]]
    return {
        "distribution_sums_to_total": True,
        "winner_matches_g_empty": True,
        "g_empty_zero_iff_no_winning_first_move": True,
        "K_and_s_match_size_tables": True,
    }


def eisenstein_section():
    boards = {}
    for n in range(1, 6):
        group = geom.symmetry_group(n)
        rep = grundy.analyze(n, group=group)
        rep["grundy_checks"] = grundy_checks(rep)
        boards[str(n)] = rep
    return boards


def eisenstein_n6_section():
    group = geom.symmetry_group(6)
    quads = geom.forbidden_quads(6)
    sec = {
        "n": 6,
        "points": 36,
        "n_4subsets": _binom(36, 4),
        "n_forbidden": len(quads),
        "n_forbidden_orbits": geom.count_orbits(
            quads, lambda q: geom.quad_orbit_key(group, q)),
        "grundy": "not attempted (2^36 states; out of scope by spec)",
        "max_safe": grundy.max_safe_bnb(6, time_limit=600.0),
        "min_maximal": grundy.min_maximal_search(6, time_limit=300.0),
    }
    assert sec["max_safe"]["K"] >= sec["min_maximal"]["s"]
    return sec


def square_section():
    boards = {}
    for n in range(1, 6):
        rep = grundy.analyze(n, kind="square")
        rep["grundy_checks"] = grundy_checks(rep)
        boards[str(n)] = rep
    return boards


def main():
    t_all = time.monotonic()
    out = {
        "experiment": "eisenstein-lattice-20261212",
        "rule": ("4-subset forbidden iff cocircular or collinear "
                 "(q=4 complete-call); normal play on safe sets"),
        "boards": {"eisenstein": eisenstein_section()},
    }
    t = time.monotonic()
    out["checks"] = check_section()
    print("checks: %.1fs" % (time.monotonic() - t))

    t = time.monotonic()
    out["boards"]["eisenstein_n6"] = eisenstein_n6_section()
    print("n=6: %.1fs" % (time.monotonic() - t))

    t = time.monotonic()
    out["square_baseline"] = square_section()
    print("square: %.1fs" % (time.monotonic() - t))

    text = json.dumps(out, indent=2, sort_keys=True) + "\n"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("wrote %s (%d bytes)" % (OUT_PATH, len(text)))
    print("sha256(output/results.json) = %s" % digest)
    print("total %.1fs" % (time.monotonic() - t_all))
    return out, digest


if __name__ == "__main__":
    main()
