"""Driver: hexagonal Eisenstein patches R=0..3.

R<=2: full safe-set enumeration + Grundy + K/s counts and D6 orbit counts.
R=3: forbidden census (both predicates), D6 quad orbits, exact B&B capacity
and minimum-maximal search (timeboxed; status recorded honestly).
Deterministic modulo time-limited searches (recorded in the JSON).
Writes output/results.json (sort_keys).
"""

import itertools
import json
import os
import shutil
import subprocess
import tempfile
import time
from collections import Counter

import engine
import geom_hex

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def popcnt(x):
    return bin(x).count("1")


def full_analysis(R, pts, perms):
    m = len(pts)
    quads_primary = geom_hex.forbidden_quads(pts, geom_hex.primary_forbidden)
    quads_indep = geom_hex.forbidden_quads(pts, geom_hex.independent_forbidden)
    assert quads_primary == quads_indep, (R, len(quads_primary), len(quads_indep))
    blockers = engine.build_blockers(quads_primary, m)
    safe, exhausted = engine.enumerate_safe(m, blockers)
    assert exhausted, f"enumeration budget exceeded at R={R}"
    g = engine.grundy_all(safe, m)
    dist = Counter(g.values())
    saturated = [mask for mask in safe if engine.is_saturated(mask, m, blockers)]
    K = max(popcnt(x) for x in safe)
    max_sets = [x for x in safe if popcnt(x) == K]
    s = min(popcnt(x) for x in saturated)
    min_sets = [x for x in saturated if popcnt(x) == s]
    win_moves = [k for k in range(m) if g.get(1 << k, None) == 0]
    win_orbits = engine.orbit_count([1 << k for k in win_moves], perms) if win_moves else 0
    quad_orbits = engine.orbit_count(
        [sum(1 << p for p in q) for q in quads_primary], perms
    )
    entry = {
        "R": R,
        "points": m,
        "forbidden": len(quads_primary),
        "forbidden_orbits_D6": quad_orbits,
        "safe_positions": len(safe),
        "grundy_empty": g[0],
        "winner": "second" if g[0] == 0 else "first",
        "grundy_distribution": {str(k): dist[k] for k in sorted(dist)},
        "max_grundy": max(dist),
        "K": K,
        "K_count": len(max_sets),
        "K_orbits": engine.orbit_count(max_sets, perms),
        "s": s,
        "s_count": len(min_sets),
        "s_orbits": engine.orbit_count(min_sets, perms),
        "winning_first_moves": [list(pts[k]) for k in win_moves],
        "winning_first_move_orbits": win_orbits,
        "saturated_total": len(saturated),
    }
    print(
        "R=%d pts=%d forb=%d safe=%d winner=%s g0=%d K=%d s=%d winmoves=%d"
        % (R, m, len(quads_primary), len(safe), entry["winner"], g[0], K, s, len(win_moves)),
        flush=True,
    )
    return entry


def r3_analysis(pts, perms):
    m = len(pts)
    t0 = time.time()
    quads_primary = geom_hex.forbidden_quads(pts, geom_hex.primary_forbidden)
    print("R=3 primary quads:", len(quads_primary), "%.1fs" % (time.time() - t0), flush=True)
    quads_indep = geom_hex.forbidden_quads(pts, geom_hex.independent_forbidden)
    assert quads_primary == quads_indep
    print("R=3 independent agrees; total %.1fs" % (time.time() - t0), flush=True)
    blockers = engine.build_blockers(quads_primary, m)
    degrees = [len(b) for b in blockers]
    quad_orbits = engine.orbit_count(
        [sum(1 << p for p in q) for q in quads_primary], perms
    )

    # greedy lower bounds from several deterministic orders
    orders = {
        "degree_desc": sorted(range(m), key=lambda p: -degrees[p]),
        "lex": list(range(m)),
        "degree_asc": sorted(range(m), key=lambda p: degrees[p]),
        "center_first": sorted(range(m), key=lambda p: (max(abs(pts[p][0]), abs(pts[p][1]), abs(pts[p][0] + pts[p][1])), p)),
    }
    greedy_best = 0
    greedy_witness = None
    for name, order in orders.items():
        mask = engine.greedy(m, blockers, order)
        if popcnt(mask) > greedy_best:
            greedy_best = popcnt(mask)
            greedy_witness = mask
    print("R=3 greedy K lower bound:", greedy_best, flush=True)

    bnb = engine.max_safe_bnb(m, blockers, degrees, time_limit=600.0, node_limit=3_000_000)
    print(
        "R=3 B&B K=%d exhausted=%s nodes=%d (%.1fs)"
        % (bnb["size"], bnb["exhausted"], bnb["nodes"], time.time() - t0),
        flush=True,
    )
    # witness safety check against every forbidden quadruple
    wmask = bnb["witness"]
    for q in quads_primary:
        qm = sum(1 << p for p in q)
        assert wmask & qm != qm, "witness not safe"

    # Go branch-and-bound cross-check (exact; same instance, degree order).
    go_result = None
    go_exe = shutil.which("go")
    if go_exe:
        solver_dir = os.path.join(HERE, "solver")
        inst_path = os.path.join(solver_dir, "instance_r3.json")
        with open(inst_path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(
                {"points": [list(p) for p in pts], "quads": [list(q) for q in quads_primary]},
                fh,
            )
        exe_path = os.path.join(tempfile.gettempdir(), "hexbnb.exe")
        subprocess.run([go_exe, "build", "-o", exe_path, "."], cwd=solver_dir, check=True)
        out = subprocess.run(
            [exe_path, inst_path, "300000000"], capture_output=True, text=True, check=True
        )
        go_result = json.loads(out.stdout.strip().splitlines()[-1])
        gw = go_result["witness_idx"]
        assert len(gw) == go_result["size"]
        # safety of the Go witness under the Python predicates
        wset = set(gw)
        for q in quads_primary:
            assert not set(q) <= wset
        go_result["witness"] = [list(pts[p]) for p in gw]
        del go_result["witness_idx"]
        print(
            "R=3 Go B&B K=%d exhausted=%s nodes=%d"
            % (go_result["size"], go_result["exhausted"], go_result["nodes"]),
            flush=True,
        )

    # minimum maximal search increasing k
    s_entry = {"status": "not_found_in_budget", "searches": []}
    for k in range(3, 13):
        mask, exhausted, nodes = engine.find_saturated_of_size(
            m, blockers, k, time_limit=180.0, node_limit=2_000_000
        )
        rec = {"k": k, "exhausted": exhausted, "nodes": nodes, "found": mask is not None}
        if mask is not None:
            rec["witness"] = [list(pts[p]) for p in range(m) if (mask >> p) & 1]
            assert engine.is_saturated(mask, m, blockers)
            s_entry = {"status": "found_exact" if exhausted else "found_upper_bound", "s": k, "searches": s_entry["searches"] + [rec]}
            break
        s_entry["searches"].append(rec)
        print("R=3 saturated size %d: exhausted=%s found=False" % (k, exhausted), flush=True)
        if not exhausted:
            # cannot certify minimality beyond this k; soften status
            s_entry["status"] = "inconclusive_at_k%d" % k
            break

    return {
        "R": 3,
        "points": m,
        "forbidden": len(quads_primary),
        "forbidden_orbits_D6": quad_orbits,
        "K_lower_bound_greedy": greedy_best,
        "K_bnb": {
            "size": bnb["size"],
            "exhausted": bnb["exhausted"],
            "nodes": bnb["nodes"],
            "witness": [list(pts[p]) for p in range(m) if (wmask >> p) & 1],
        },
        "K_go_bnb": go_result,
        "s_search": s_entry,
    }


def main():
    results = {"boards": {}}
    for R in (0, 1, 2):
        pts = geom_hex.hex_points(R)
        perms = geom_hex.symmetric_closure(
            [geom_hex.perm_of(pts, geom_hex.rot60), geom_hex.perm_of(pts, geom_hex.swap)],
            len(pts),
        )
        assert len(perms) == (1 if R == 0 else 12), (R, len(perms))
        results["boards"][f"R{R}"] = full_analysis(R, pts, perms)

    pts3 = geom_hex.hex_points(3)
    perms3 = geom_hex.symmetric_closure(
        [geom_hex.perm_of(pts3, geom_hex.rot60), geom_hex.perm_of(pts3, geom_hex.swap)],
        len(pts3),
    )
    assert len(perms3) == 12
    results["boards"]["R3"] = r3_analysis(pts3, perms3)

    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "results.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
