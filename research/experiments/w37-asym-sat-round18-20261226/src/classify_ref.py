#!/usr/bin/env python3
"""Independently validate and classify every SAT model outside explicit1621.

Validation uses tracked wplane geometry, not worker fields.  Classification:
  * exact100 distinct lines, every point load2
  * skew common-neighbour profile (H_A/H_B/Y0_type or new)
  * direct membership in explicit1621 / fixed1428
  * random symplectic-transvection walk to reconstructed known1428 via compiled
    tracked spwalk.c, budget 20M steps/model; hit => member of known orbit.
  * walk-resistant => candidate NEW orbit; recorded for exact Aut.
Outputs results.jsonl (append-only per distinct mask) and prints NEWMODEL lines.
"""
from __future__ import annotations
import gzip, json, subprocess, sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402
POOLS = ROOT / "research/experiments/w37-m2-hybrids-round13-20261226/among186/pools.json.gz"
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
ROOT13_HEX = "310486054182018449408416042065022822820928810c03080d4502104340821431014c01140a4600ac0188b043820c450"
PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def build_geom():
    lines = [tuple(sorted(L)) for L in wplane.build(7)["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    assert all(len(v) == 8 for v in pt_lines)
    return lines, pt_lines


def profile_of(H, pt_lines):
    pos = {l: i for i, l in enumerate(H)}
    adj = [0] * len(H)
    for pl in pt_lines:
        sel = [l for l in pl if l in pos]
        # for a valid m2 cover each point has exactly 2 selected lines
        if len(sel) != 2:
            return None
        a, b = pos[sel[0]], pos[sel[1]]
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    h = Counter()
    for i in range(len(H)):
        ai = adj[i]
        for j in range(i + 1, len(H)):
            if not ((ai >> j) & 1):
                h[(ai & adj[j]).bit_count()] += 1
    return dict(sorted(h.items()))


def main():
    lines, pt_lines = build_geom()
    with gzip.open(POOLS, "rt", encoding="utf-8") as f:
        d = json.load(f)
    Ahex = [r["hex"].lower().removeprefix("0x") for r in d["A"]]
    Bhex = [r["hex"].lower().removeprefix("0x") for r in d["B"]]
    Ehex = [r["hex"].lower().removeprefix("0x") for r in d["E"]]
    Aset, Bset, Eset = set(Ahex), set(Bhex), set(Ehex)
    y0mask = sum(1 << int(l) for l in json.loads(Y0_PATH.read_text())["solution"])
    assert y0mask.bit_count() == 100 and format(y0mask, "0100x") in Eset
    # gather model records
    bymask = {}
    for f in sorted((HERE / "models").glob("*.models.jsonl")):
        for ln, line in enumerate(f.read_text(encoding="utf-8").splitlines()):
            if not line.strip():
                continue
            r = json.loads(line)
            m = int(r["hex"], 16)
            rec = bymask.setdefault(m, {"hex": format(m, "0100x"), "sources": []})
            rec["sources"].append({"tag": r["tag"], "solver": r["solver"], "seed": r["seed"], "perm": r["perm"], "rndphase": r["rndphase"], "shuffle": r["shuffle"], "idx": r["idx"], "solve_elapsed": r["solve_elapsed"], "total_elapsed": r["total_elapsed"], "time": r["time"], "worker_lines": r.get("lines")})
    done = set()
    results_path = HERE / "results.jsonl"
    if results_path.exists():
        for line in results_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                done.add(json.loads(line)["hex"])
    pending = [(m, rec) for m, rec in bymask.items() if rec["hex"] not in done]
    if not pending:
        print(f"no pending models; total unique={len(bymask)} classified={len(done)}", flush=True)
        return
    # run spwalk for all pending masks in one batch
    phex = HERE / "pending_hex.txt"
    phex.write_text("\n".join(rec["hex"] for _, rec in pending) + "\n", encoding="ascii")
    t0 = time.time()
    cp = subprocess.run([str(HERE / "spwalk.exe"), str(HERE / "transvections.bin"), str(HERE / "known1428_hex.txt"), str(phex), "20000000", "2026122699", "6"], capture_output=True, text=True, cwd=str(HERE))
    assert cp.returncode == 0, (cp.returncode, cp.stderr[-500:])
    walk = {}
    for line in cp.stdout.splitlines():
        if not line.startswith("SPWALK\t"):
            continue
        parts = line.split("\t")
        idx = int(parts[1]); hit = int(parts[2]); steps = int(parts[3]); ms = float(parts[4]); curvars = [int(x) for x in parts[5].split()]
        walk[idx] = {"hit_step": hit, "budget": steps, "elapsed_ms": ms, "terminal_lines": sorted(curvars)}
    assert len(walk) == len(pending), (len(walk), len(pending))
    for idx, (m, rec) in enumerate(pending):
        H = sorted(l for l in range(400) if (m >> l) & 1)
        src = rec["sources"][0]
        valid = len(H) == 100 and len(set(H)) == 100
        loads = [0] * 400
        for l in H:
            for p in lines[l]:
                loads[p] += 1
        valid = valid and loads == [2] * 400
        # independent check worker reported the same lines
        lines_consistent = all(sorted(s["worker_lines"]) == H for s in rec["sources"] if s.get("worker_lines"))
        prof = profile_of(H, pt_lines) if valid else None
        label = next((k for k, v in PROFILES.items() if prof == v), None)
        w = walk[idx]
        termmask = sum(1 << l for l in w["terminal_lines"])
        term_in_B = format(termmask, "0100x") in Bset
        # verify terminal is valid2cover too
        tl = [0] * 400
        for l in w["terminal_lines"]:
            for p in lines[l]:
                tl[p] += 1
        term_valid = len(w["terminal_lines"]) == 100 and len(set(w["terminal_lines"])) == 100 and tl == [2] * 400
        candidate = w["hit_step"] == 0
        out = {
            "hex": rec["hex"], "lines": H, "valid": valid, "worker_lines_consistent": lines_consistent,
            "loads_hist": dict(Counter(loads)), "profile": prof, "profile_label": label,
            "explicit_member_A": rec["hex"] in Aset, "explicit_member_B": rec["hex"] in Bset, "explicit_member_E": rec["hex"] in Eset,
            "equals_round13_root_model0": rec["hex"] == ROOT13_HEX,
            "overlap_Y0": (m & y0mask).bit_count(),
            "walk": {"seed": 2026122699, "budget": w["budget"], "hit_step": w["hit_step"], "elapsed_ms": w["elapsed_ms"], "terminal_in_known1428": term_in_B, "terminal_valid2cover": bool(term_valid)},
            "existing_known_orbit_evidence": ("literal_B" if rec["hex"] in Bset else ("literal_E" if rec["hex"] in Eset else ("walk_hit_known1428" if w["hit_step"] > 0 and term_in_B and term_valid else None))),
            "candidate_new_orbit": bool(candidate),
            "sources": rec["sources"], "classified_at": time.time(),
        }
        with open(results_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(out, separators=(",", ":")) + "\n")
        print(f"NEWMODEL idx={idx} tag={src['tag']} solver={src['solver']} seed={src['seed']} solve={src['solve_elapsed']} total={src['total_elapsed']} valid={valid} lines_consistent={lines_consistent} profile={label} hit={w['hit_step']} walk_ms={w['elapsed_ms']} terminal_in_B={term_in_B} candidate={candidate} hex=0x{rec['hex']}", flush=True)
    print(f"classified {len(pending)} new masks in {time.time()-t0:.2f}s; total={len(done)+len(pending)}", flush=True)


if __name__ == "__main__":
    main()
