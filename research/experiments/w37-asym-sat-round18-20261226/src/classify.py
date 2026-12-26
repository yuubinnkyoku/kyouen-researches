#!/usr/bin/env python3
"""Independently validate/profile/classify every distinct model found under
scratch/asym-sat-round18/models/*.models.jsonl. Uses tracked geometry, exact C
Aut (ir_aut_m2.exe), and random Sp-transvection walk membership evidence.
Outputs results.jsonl, summary.json. Reads/writes scratch only.
"""
from __future__ import annotations
import json, struct, subprocess, sys, time
from collections import Counter
from pathlib import Path
from common import HERE, load_geometry, load_pools, validate_mask, profile_of, profile_label


def run_spwalk(hexes, lines):
    cache_path = HERE / "out" / "walk_cache.json"
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    pending = [h for h in hexes if h not in cache]
    if pending:
        pfile = HERE / "out" / "pending_walk_hex.txt"
        pfile.write_text("\n".join(pending) + "\n", encoding="ascii")
        cp = subprocess.run([str(HERE / "bin" / "spwalk.exe"), str(HERE / "data" / "transvections.bin"),
                             str(HERE / "data" / "known1428_hex.txt"), str(pfile), "20000000", "2026122699", "6"],
                            capture_output=True, text=True, cwd=str(HERE))
        if cp.returncode != 0:
            raise RuntimeError((cp.returncode, cp.stderr[-500:]))
        known1428 = set(Path(HERE / "data" / "known1428_hex.txt").read_text().split())
        for line in cp.stdout.splitlines():
            if not line.startswith("SPWALK\t"):
                continue
            parts = line.split("\t")
            ii = int(parts[1]); hit = int(parts[2]); steps = int(parts[3]); ms = float(parts[4])
            curvars = [int(x) for x in parts[5].split()]
            term = sum(1 << l for l in curvars)
            termhex = format(term, "0100x")
            H = sorted(l for l in range(400) if (term >> l) & 1)
            loads = [0] * 400
            for l in H:
                for p in lines[l]:
                    loads[p] += 1
            cache[pending[ii]] = {"budget": steps, "hit_step": hit, "elapsed_ms": ms,
                                  "terminal_hex": termhex, "terminal_in_known1428": termhex in known1428,
                                  "terminal_valid2cover": len(H) == 100 and all(v == 2 for v in loads)}
        cache_path.write_text(json.dumps(cache))
    return cache


def run_aut(records):
    geom = HERE / "out" / "geometry.txt"
    if not geom.exists():
        lines, _ = load_geometry()
        with open(geom, "w", encoding="ascii") as f:
            f.write("400 400\n")
            for L in lines:
                f.write(" ".join(map(str, L)) + "\n")
    hexes = [r["hex"] for r in records]
    taskfile = HERE / "out" / "tasks_aut.bin"
    with open(taskfile, "wb") as f:
        f.write(struct.pack("<I", len(hexes)))
        for h in hexes:
            m = int(h, 16)
            ls = [l for l in range(400) if (m >> l) & 1]
            assert len(ls) == 100
            f.write(struct.pack("<100H", *ls))
    outfile = HERE / "out" / "aut_results.jsonl"
    if outfile.exists():
        outfile.unlink()
    cp = subprocess.run([str(HERE / "bin" / "ir_aut_m2.exe"), str(geom), str(taskfile), str(outfile), "4", "4096"],
                        capture_output=True, text=True, cwd=str(HERE))
    if cp.returncode != 0:
        raise RuntimeError((cp.returncode, cp.stderr[-500:]))
    aut = {}
    for line in outfile.read_text().splitlines():
        r = json.loads(line)
        aut[hexes[r["idx"]]] = {"line": r["line"], "bip": r["bip"], "cpu_elapsed": r.get("cpu_elapsed")}
    assert len(aut) == len(hexes), (len(aut), len(hexes))
    return aut


def main():
    lines, pt_lines = load_geometry()
    pools = load_pools()
    sets = {k: set(v) for k, v in pools.items()}
    y0 = int((HERE / "data" / "y0_hex.txt").read_text().strip(), 16)
    bymask = {}
    for f in sorted((HERE / "models").glob("*.models.jsonl")):
        for ln, line in enumerate(f.read_text(encoding="utf-8").splitlines()):
            if not line.strip():
                continue
            r = json.loads(line)
            m = int(r["hex"], 16)
            rec = bymask.setdefault(m, {"hex": format(m, "0100x"), "sources": []})
            src = {k: r.get(k) for k in ("tag", "solver", "seed", "perm", "rndphase", "shuffle", "pool", "xor", "idx", "solve_elapsed", "total_elapsed", "time", "attempt", "mode", "worker_lines")}
            if "lines" in r:
                src["worker_lines"] = r["lines"]
            rec["sources"].append(src)
    records = []
    t0 = time.time()
    for m, rec in sorted(bymask.items(), key=lambda kv: kv[1]["hex"]):
        h = rec["hex"]
        H, ok = validate_mask(m, lines)
        prof = profile_of(H, lines, pt_lines) if ok else None
        worker_consistent = all(sorted(s["worker_lines"]) == H for s in rec["sources"] if s.get("worker_lines"))
        records.append({"hex": h, "lines": H, "valid": bool(ok),
                         "n_sources": len(rec["sources"]),
                         "worker_lines_consistent": worker_consistent,
                         "profile": prof, "profile_label": profile_label(prof) if prof else None,
                         "in_A186": h in sets["A"], "in_old1428": h in sets["B"], "in_E7": h in sets["E"],
                         "in_known1621": h in sets["1621"], "in_known1428": h in sets["1428"], "in_known10080": h in sets["10080"],
                         "overlap_Y0": (m & y0).bit_count(),
                         "sources": rec["sources"]})
    valid_records = [r for r in records if r["valid"]]
    walk = run_spwalk([r["hex"] for r in valid_records], lines)
    aut = run_aut(valid_records)
    for r in valid_records:
        w = walk[r["hex"]]
        a = aut[r["hex"]]
        r["walk_known1428"] = w
        r["aut"] = a
        r["aut_line"] = a["line"]["count"]; r["aut_bip"] = a["bip"]["count"]
        r["aut_complete"] = bool(a["line"]["complete"] and a["bip"]["complete"])
        r["asymmetric_trivial_aut"] = bool(r["aut_complete"] and r["aut_line"] == 1 and r["aut_bip"] == 1)
        r["existing_known_orbit_evidence"] = (
            "literal_known1621" if r["in_known1621"] else
            "literal_known10080" if r["in_known10080"] else
            "walk_hit_known1428" if w["hit_step"] > 0 and w["terminal_in_known1428"] and w["terminal_valid2cover"] else None)
        r["candidate_outside_known_orbit"] = (r["existing_known_orbit_evidence"] is None)
    (HERE / "results.jsonl").write_text("".join(json.dumps(r, separators=(",", ":")) + "\n" for r in records))
    summary = {
        "generated_at": time.time(), "n_distinct": len(records), "n_valid": len(valid_records),
        "profiles": dict(Counter(r["profile_label"] for r in valid_records)),
        "aut_order_line": dict(Counter(str(r["aut_line"]) for r in valid_records)),
        "aut_order_bip": dict(Counter(str(r["aut_bip"]) for r in valid_records)),
        "aut_all_complete": all(r["aut_complete"] for r in valid_records),
        "asymmetric_trivial_aut": [r["hex"] for r in valid_records if r["asymmetric_trivial_aut"]],
        "candidate_outside_known_orbit": [r["hex"] for r in valid_records if r["candidate_outside_known_orbit"]],
        "membership": {k: sum(1 for r in valid_records if r[k]) for k in ("in_A186", "in_old1428", "in_E7", "in_known1621", "in_known1428", "in_known10080")},
        "walk_hits": sum(1 for r in valid_records if r["walk_known1428"]["hit_step"] > 0),
        "walk_hit_steps": sorted(r["walk_known1428"]["hit_step"] for r in valid_records if r["walk_known1428"]["hit_step"] > 0),
        "overlapY0_range": [min(r["overlap_Y0"] for r in valid_records), max(r["overlap_Y0"] for r in valid_records)] if valid_records else None,
        "invalid_hexes": [r["hex"] for r in records if not r["valid"]],
        "worker_consistency_all": all(r["worker_lines_consistent"] for r in valid_records),
        "classified_elapsed_s": round(time.time() - t0, 2),
        "records": [{"hex": r["hex"], "profile_label": r["profile_label"], "aut_line": r["aut_line"], "aut_bip": r["aut_bip"],
                     "aut_complete": r["aut_complete"], "in_known1621": r["in_known1621"], "in_known10080": r["in_known10080"],
                     "overlap_Y0": r["overlap_Y0"], "walk_hit_step": r["walk_known1428"]["hit_step"],
                     "terminal_in_known1428": r["walk_known1428"]["terminal_in_known1428"],
                     "existing_known_orbit_evidence": r["existing_known_orbit_evidence"],
                     "candidate_outside_known_orbit": r["candidate_outside_known_orbit"],
                     "asymmetric_trivial_aut": r["asymmetric_trivial_aut"],
                     "sources": [f"{s.get('tag')}:{s.get('idx')}" for s in r["sources"]]} for r in valid_records],
    }
    (HERE / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if k != "records"}, indent=1))
    for r in valid_records:
        print(f"MODEL {r['hex'][:14]} ok={r['valid']} prof={r['profile_label']} A={r['aut_line']}/{r['aut_bip']} complete={r['aut_complete']} in1621={r['in_known1621']} in10080={r['in_known10080']} walkHit={r['walk_known1428']['hit_step']} existing={r['existing_known_orbit_evidence']} asym={r['asymmetric_trivial_aut']} ovY0={r['overlap_Y0']} sources={[s.get('tag') for s in r['sources']]}")


if __name__ == "__main__":
    main()
