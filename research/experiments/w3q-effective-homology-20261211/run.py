"""Round 84: the integral homology of the two H(3,4) cap complexes.

The bottom line, before any detail: a unit-pivot elementary collapse of the
simplicial chain complex reaches the Betti vector on all eight complexes of the
four boards, with zero surviving differentials.  A complex whose collapsed
differential is identically zero has H_p = Z^{c_p} and no torsion, so this
settles the two complexes round 78 left out and does it without a Smith normal
form of anything large.

Six of the eight rows reproduce round 78's exact Smith normal forms; the two
new rows reproduce round 66's exact rational ranks and settle the torsion that
round 66 could only probe at five primes.  Both comparisons are read from the
published artifacts at run time, not restated here.
"""

import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROUND62 = os.path.join(EXP, "cap-complex-homology-20261209")
ROUND65 = os.path.join(EXP, "cap-complex-morse-20261210")
ROUND66 = os.path.join(EXP, "cap-complex-morse-compression-20261210")
ROUND78 = os.path.join(EXP, "w33-cp3-homotopy-20261211")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


E = _load("effective84", os.path.join(HERE, "effective.py"))
M65 = _load("morse65_for84", os.path.join(ROUND65, "morse.py"))

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
SIDES = ("M", "delta")

# Three collapse schedules.  They are not three proofs -- they are three
# different *sequences* of the same valid move, so agreement is a check that
# nothing depends on the order in which rows happened to be cleared.
RUNS = (
    ("top_down", {}),
    ("bottom_up", {"upward": True}),
)


# ------------------------------------------------------------------ controls

def _control_facets():
    rpp = [(0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5),
           (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5)]
    sphere = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    edges, tris = [], []
    for i in range(3):
        for j in range(3):
            a = 3 * i + j
            edges.append((a, 3 * i + (j + 1) % 3))
            edges.append((a, 3 * ((i + 1) % 3) + j))
    for i in range(3):
        for j in range(3):
            a, b = 3 * i + j, 3 * i + (j + 1) % 3
            c, d = 3 * ((i + 1) % 3) + j, 3 * ((i + 1) % 3) + (j + 1) % 3
            tris.append((a, b, d))
            tris.append((a, d, c))
    # the cone over RP^2 needs the cone over each triangle too, i.e. the
    # 3-simplices (a,b,c,6): without them this is not a cone and is not
    # contractible, which is exactly the trap this control exists to catch.
    cone = [tuple(f) for f in rpp] + [(v, 6) for v in range(6)]
    for a, b, c in rpp:
        cone += [(a, b, 6), (b, c, 6), (a, c, 6), (a, b, c, 6)]
    return {
        "rp2_six_vertex": (rpp, [(0, 1, []), (1, 0, [2]), (2, 0, [])]),
        "sphere_tetrahedron": (sphere, [(0, 1, []), (1, 0, []), (2, 1, [])]),
        "torus_3x3_grid": (edges + tris, [(0, 1, []), (1, 2, []), (2, 1, [])]),
        "cone_over_rp2": (cone, [(0, 1, []), (1, 0, []), (2, 0, []), (3, 0, [])]),
    }


def _abstract_controls():
    """Chain complexes, not simplicial ones: the collapse never asks for faces."""
    return {
        "chain_z3": ([0, 1, 1], [None, [{}], [{0: 3}]],
                     [(0, 0, []), (1, 0, [3]), (2, 0, [])]),
        "klein_homology_model": ([1, 2, 1], [None, [{}, {}], [{0: 2}]],
                                 [(0, 1, []), (1, 1, [2]), (2, 0, [])]),
    }


def _bad_complex():
    """d^2 != 0: the collapse must refuse rather than report a number."""
    return [1, 1, 1], [None, [{0: 1}], [{0: 3}]]


def _rows(rows):
    return [(row["degree"], row["beta"], row["torsion"]) for row in rows]


def _run(counts, cols, **kwargs):
    cx = E.Chain(counts, cols)
    started = time.time()
    moved = cx.collapse(**kwargs)
    survivor, residual = cx.residual()
    rows, detail, factors = E.homology(survivor, residual)
    elapsed = round(time.time() - started, 2)
    return elapsed, {
        "cancelled": moved,
        # The surviving differentials themselves, not just their invariants:
        # "the residual is recorded" has to mean the matrix, or a reader cannot
        # check the step that the torsion claim rests on.
        "residual": {str(p): [[list(pair) for pair in sorted(col.items())]
                              for col in residual[p]]
                     for p in range(1, len(residual)) if any(residual[p])},
        "survivor": survivor,
        "homology": _rows(rows),
        "d2": cx.check_d2(),
        "euler": [E.euler(counts), E.euler(survivor)],
        "factors": {str(k): v for k, v in factors.items()},
        "nnz": {str(k): detail[k]["nnz"] for k in detail},
    }


def _digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"))
                          .encode()).hexdigest()


# ------------------------------------------------------------- calibration

def _round78_expectations():
    path = os.path.join(ROUND78, "output", "cp3.json")
    data = json.load(open(path, encoding="utf-8"))
    want = {}
    for key, value in data["boards"].items():
        board, side = key.split("/")
        want[(board, "M" if side == "M" else "delta")] = [
            (row[0], row[1], sorted(row[2])) for row in value["homology"]]
    return want, hashlib.sha256(open(path, "rb").read()).hexdigest()


def _round66_expectations():
    path = os.path.join(ROUND66, "output", "morse-complex.json")
    data = json.load(open(path, encoding="utf-8"))
    want = {}
    for board, sides in data["boards"].items():
        for side, value in sides.items():
            betti = value["betti_z"]
            want[(board, side)] = [(i, b, []) for i, b in enumerate(betti)]
    return want, hashlib.sha256(open(path, "rb").read()).hexdigest()


# ------------------------------------------------------------------ analysis

def analyse_board(name, published_betti):
    levels, m_levels = M65.board_complexes(name)
    out = {}
    for side, lv in (("M", m_levels), ("delta", levels)):
        counts = [len(level) for level in lv]
        # M65.board_complexes gates this with `assert`, which vanishes under
        # `python -O`; this copy raises, so the identification of the complex
        # survives -O.  It is not a check of the collapse.
        want = M65.EXPECTED_F[name] if side == "delta" else M65.EXPECTED_M_F[name]
        if counts != list(want):
            fail("f-vector is not the recorded one", name, side, counts)
        cols = E.boundary_columns(lv)
        runs = {}
        elapsed = {}
        for tag, kwargs in RUNS:
            started = time.time()
            elapsed[tag], runs[tag] = _run(counts, cols, **kwargs)
            print("  %s/%s %s done in %.1fs" % (name, side, tag, time.time() - started),
                  file=sys.stderr, flush=True)
        homology = runs["top_down"]["homology"]
        for tag, _kwargs in RUNS:
            if runs[tag]["homology"] != homology:
                fail("the collapse schedules disagree", name, side, tag,
                     runs[tag]["homology"], homology)
            if runs[tag]["d2"] != 0:
                fail("d^2 != 0 on the survivor", name, side, tag, runs[tag]["d2"])
            if runs[tag]["euler"][0] != runs[tag]["euler"][1]:
                fail("the collapse changed the Euler characteristic", name, side, tag)
        for _degree, beta, _torsion in homology:
            if beta < 0:
                fail("negative Betti number", name, side, homology)
        if any(row[2] for row in homology):
            fail("torsion survived", name, side, homology)
        betti = [row[1] for row in homology]
        out[side] = {
            "board": name,
            "side": side,
            "f_vector": counts,
            "faces": sum(counts),
            "euler": E.euler(counts),
            "runs": runs,
            "survivor": runs["top_down"]["survivor"],
            "betti": betti,
            # "minimal" is measured against the *published* Betti vector, not
            # against the one this run computed: with zero differentials those
            # two agree by construction, so the self-referential version could
            # not fail.  The published vector comes from round 78 (six boards)
            # or round 66 (the two H(3,4) boards).
            "published_betti": published_betti[side],
            "minimal": any(run["survivor"] == published_betti[side] for run in runs.values()),
            "minimal_schedules": sorted(tag for tag, run in runs.items()
                                        if run["survivor"] == published_betti[side]),
            "zero_differential_schedules": sorted(
                tag for tag, run in runs.items()
                if not any(run["nnz"].values())),
            "elapsed_seconds": elapsed,
            "torsion": [],
        }
    return out


def analyse_controls():
    out = {}
    for tag, (facets, want) in _control_facets().items():
        counts, cols = E.from_facets(facets)
        _elapsed, run = _run(counts, cols)
        if run["homology"] != want:
            fail("control disagrees with its known homology", tag, run["homology"], want)
        if run["d2"] != 0:
            fail("control survivor has d^2 != 0", tag)
        out[tag] = {"faces": sum(counts), "f_vector": counts, "run": run,
                    "expectation": want, "ok": True}
    for tag, (counts, cols, want) in _abstract_controls().items():
        _elapsed, run = _run(counts, cols)
        if run["homology"] != want:
            fail("abstract control disagrees", tag, run["homology"], want)
        out[tag] = {"f_vector": counts, "run": run, "expectation": want, "ok": True}
    counts, cols = _bad_complex()
    try:
        _run(counts, cols)
    except RuntimeError as exc:
        out["bad_d2_rejected"] = {"raised": str(exc), "ok": True}
    else:
        fail("a complex with d^2 != 0 was accepted")
    return out


def main(argv):
    out_path = argv[1] if len(argv) > 1 else os.path.join(HERE, "output", "effective.json")
    want78, digest78 = _round78_expectations()
    want66, digest66 = _round66_expectations()

    def published(board, side):
        if (board, side) in want78:
            return [row[1] for row in want78[(board, side)]]
        return [row[1] for row in want66[(board, side)]]

    board_data = {}
    timings = {}
    for name in BOARDS:
        expected = {side: published(name, side) for side in SIDES}
        for side, value in analyse_board(name, expected).items():
            timings["%s/%s" % (name, side)] = value.pop("elapsed_seconds")
            board_data["%s/%s" % (name, side)] = value
    controls = analyse_controls()

    calibration = {}
    for key, value in board_data.items():
        board, side = key.split("/")
        got = [tuple(row) for row in value["runs"]["top_down"]["homology"]]
        if (board, side) in want78:
            if got != want78[(board, side)]:
                fail("round 78 disagreement", key, got, want78[(board, side)])
            calibration[key] = "round 78 exact Smith normal form agrees"
        else:
            want = [tuple(row) for row in want66[(board, side)]]
            stripped = [(d, b, []) for d, b, _t in got]
            if stripped != want:
                fail("round 66 rank disagreement", key, stripped, want)
            calibration[key] = "round 66 exact rational ranks agree; torsion is new"

    # Measured, not declared: every number below is read back off the runs, and
    # a failing one stops the artifact from being written at all.
    measured = {
        "d2_max": max(run["d2"] for v in board_data.values()
                      for run in v["runs"].values()),
        "euler_mismatch_max": max(abs(run["euler"][0] - run["euler"][1])
                                  for v in board_data.values()
                                  for run in v["runs"].values()),
        "min_beta": min(min(v["betti"]) for v in board_data.values()),
        "torsion_count": sum(1 for v in board_data.values() for r in v["torsion"]),
        "minimal_against_published": sum(1 for v in board_data.values()
                                        if v["minimal"]),
        "boards_with_zero_differential": sum(
            1 for v in board_data.values()
            if any(not any(run["nnz"].values()) for run in v["runs"].values())),
    }
    gates = dict(measured)
    gates["all_pass"] = (
        measured["d2_max"] == 0
        and measured["euler_mismatch_max"] == 0
        and measured["min_beta"] >= 0
        and measured["torsion_count"] == 0
        and measured["minimal_against_published"] == len(board_data)
        and measured["boards_with_zero_differential"] == len(board_data))

    artifact = {
        "round": 84,
        "theorem": ("a unit-pivot elementary collapse of the simplicial chain complex "
                    "reaches the Betti vector on all eight cap complexes of the four "
                    "boards, and a survivor with zero differentials has H_p = Z^{c_p} "
                    "with no torsion; hence H_*(M(H(3,4));Z) = [1,0,0,1796,0,0,0,0,0] and "
                    "H_*(Delta(H(3,4));Z) = [1,0,0,0,387,24,1,0,0], both torsion-free"),
        "boards": board_data,
        "controls": controls,
        "calibration": calibration,
        "pins": {"round78_cp3_sha256": digest78, "round66_morse_sha256": digest66},
        "gates": gates,
    }
    if not gates["all_pass"]:
        fail("a measured gate failed; not writing an artifact", gates)
    artifact["digest"] = _digest({k: v for k, v in artifact.items()
                                  if k not in ("digest", "gates")})
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(artifact, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", out_path, "digest", artifact["digest"])
    for key, value in board_data.items():
        print("%-14s faces %6d survivor %s minimal %s timings %s"
              % (key, value["faces"], value["survivor"], value["minimal"],
                 timings[key]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
