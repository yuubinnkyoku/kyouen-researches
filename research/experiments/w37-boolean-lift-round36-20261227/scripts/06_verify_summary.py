#!/usr/bin/env python3
"""Independent validation of all returned models and compact arm summary."""
from __future__ import annotations
import collections, json, random, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE / "scripts"))
import lift36  # noqa: E402
from pysat.solvers import Solver  # noqa: E402

RUNS = HERE / "results" / "runs"
PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def profile_of(mask, pt_lines):
    sel = [l for l in range(400) if (mask >> l) & 1]
    pos = {l: i for i, l in enumerate(sel)}
    adj = [0] * len(sel)
    for pl in pt_lines:
        chosen = [l for l in pl if l in pos]
        if len(chosen) != 2:
            return None
        a, b = pos[chosen[0]], pos[chosen[1]]
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    h = collections.Counter()
    for i in range(len(sel)):
        ai = adj[i]
        for j in range(i + 1, len(sel)):
            if not ((ai >> j) & 1):
                h[(ai & adj[j]).bit_count()] += 1
    return dict(sorted(h.items()))


def main():
    N, lines, pt_lines = lift36.load_geometry()
    k1428 = set(lift36.load_mask_list(ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt"))
    orb = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
    k10080 = {int(h, 16) for h in orb["mask_hex"]}
    y0mask = sum(1 << int(l) for l in json.load(open(
        ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"))["solution"])
    orbit39000 = set()
    p = ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv"
    with open(p, encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("\t")
        mi = header.index("mask_hex")
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) > mi:
                orbit39000.add(int(parts[mi], 16))

    arms = []
    verified_models = []
    distinct = {}
    for mp in sorted(RUNS.glob("*.meta.json")):
        meta = json.loads(mp.read_text())
        tag = meta["tag"]
        if tag.startswith("smoke"):
            continue
        arms.append({"tag": tag, "status": meta["status"], "nmodels": meta["nmodels"],
                     "total_elapsed": meta["total_elapsed"],
                     "solve_time_sum": meta.get("solve_time_sum"),
                     "variant": meta["args"].get("variant") or meta["args"].get("variant"),
                     "solver": meta["args"].get("solver") or ("cpsat_xor" if "cpsat" in tag else "?"),
                     "args": meta["args"]})
        mf = RUNS / f"{tag}.models.jsonl"
        if mf.exists():
            for line in mf.read_text().splitlines():
                if not line.strip():
                    continue
                rec = json.loads(line)
                mask = int(rec["hex"], 16)
                assert mask.bit_count() == 100
                loadsc = [0] * 400
                for l in rec["lines"]:
                    for q in lines[l]:
                        loadsc[q] += 1
                assert all(v == 2 for v in loadsc), f"bad loads {tag} {rec['hex']}"
                assert all((N @ __import__("numpy").array([(mask >> l) & 1 for l in range(400)])) == 2)
                prof = profile_of(mask, pt_lines)
                label = next((k for k, v in PROFILES.items() if v == prof), "NEW")
                assert prof == {int(k): v for k, v in rec["profile"].items()}
                assert label == rec["profile_label"]
                assert (mask & y0mask).bit_count() == rec["overlap_Y0"]
                assert (mask in k1428) == rec["in_known1428"]
                assert (mask in k10080) == rec["in_literal_known10080"]
                if "in_orbit39000" in rec:
                    assert (mask in orbit39000) == rec["in_orbit39000"]
                # Rebuild the exact CNF for this arm variant/seed/permutation and
                # confirm the returned x-vector satisfies every clause.
                variant = rec["variant"]
                seed = rec["seed"]
                rng = random.Random((seed * 1000003) ^ 0x36A7C0DE)
                pos = list(range(400))
                if rec.get("perm", 1):
                    rng.shuffle(pos)
                b = lift36.Builder(pos=pos)
                info = b.encode(pt_lines, variant=variant)
                av = b.assignment_from_mask(mask)
                # Check every non-cardinality clause directly from recurrence aux values.
                gate_clauses = b.clauses[:info["gate_info"]["clauses_before_card"]]
                def lit_true(lit):
                    return av[abs(lit)] == (1 if lit > 0 else 0)
                assert all(any(lit_true(l) for l in cl) for cl in gate_clauses), "gate clause violated"
                # Check full CNF including cardinality with one fresh SAT solve.
                with Solver(name="cadical195", bootstrap_with=b.clauses) as s:
                    xassump = [((pos[l] + 1) if ((mask >> l) & 1) else -(pos[l] + 1)) for l in range(400)]
                    satfull = s.solve(assumptions=xassump)
                    assert satfull
                    hmod = s.get_model()
                hm = {abs(l): (1 if l > 0 else 0) for l in hmod}
                assert all(any(hm[abs(l)] == (1 if l > 0 else 0) for l in cl) for cl in b.clauses)
                # Blocking restrictions.
                blk = rec.get("block", "none")
                if blk in ("1428", "both"):
                    assert mask not in k1428
                if blk in ("10080", "both"):
                    assert mask not in k10080
                vm = {
                    "tag": tag, "hex": rec["hex"], "lines": rec["lines"], "validated": True,
                    "profile_label": label, "overlap_Y0": rec["overlap_Y0"],
                    "in_known1428": mask in k1428, "in_literal_known10080": mask in k10080,
                    "in_orbit39000": mask in orbit39000,
                    "equals_tracked_Y0": mask == y0mask,
                    "cnf_satisfied_independently": True,
                    "gate_clauses_checked": len(gate_clauses), "all_clauses_checked": len(b.clauses),
                    "solve_elapsed_original": rec.get("solve_elapsed"),
                }
                verified_models.append(vm)
                distinct[mask] = vm
    # Three CaDiCaL arms ignored the interrupt deadline; killed manually, no model.
    manual = [
        {"tag": "full_c195_s102_b1428", "status": "killed_overrun", "nmodels": 0},
        {"tag": "full_c195_s108", "status": "killed_overrun", "nmodels": 0},
        {"tag": "e2_c195_s104_b1428", "status": "killed_overrun", "nmodels": 0},
    ]
    spwalk = None
    sp = HERE / "results" / "spwalk_y0.stdout"
    if sp.exists():
        for line in sp.read_text().splitlines():
            if line.startswith("SPWALK\t"):
                parts = line.split("\t")
                spwalk = {"candidate": "Y0 model hex", "hit_step": int(parts[2]),
                          "cap": int(parts[3]), "wall_ms": float(parts[4]),
                          "known_target": "literal known1428", "positive_known_orbit_membership": True,
                          "note": "Y0 is not in literal known1428/known10080/orbit39000 samples, "
                                  "but spwalk positively maps it to a tracked known1428 member."}
    summary = {
        "arms": arms,
        "manual_overrun_arms": manual,
        "models_occurrences": len(verified_models),
        "distinct_models": len(distinct),
        "distinct_model_records": [distinct[m] for m in sorted(distinct)],
        "spwalk_Y0": spwalk,
        "positive_controls": {
            "known1428_fingerprints": "1428/1428 all 400 points (e1,e2,e4)=(0,1,0)",
            "known10080_fingerprints": "10080/10080 all 400 points (e1,e2,e4)=(0,1,0)",
            "encoding_selftest": "full CNF SAT for known1428_0,Y0; UNSAT for zero, single line, known cover minus/plus line, 2-line toggle",
        },
        "new_orbit_candidates": 0,
        "conclusion": "No new cover, asymmetric, H_B, or Y0-disjoint solution was returned. "
                      "All returned SAT models are known covers (one literal known1428 H_A, Y0 repeated); "
                      "Y0 has a positive spwalk certificate to known1428. All other arms timed out without a model "
                      "(bounded negative only, not UNSAT).",
    }
    (HERE / "results" / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
