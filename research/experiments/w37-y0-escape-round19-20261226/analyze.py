#!/usr/bin/env python3
"""Independent audit + basin analysis for scratch/y0-escape-round19 outputs.

Geometry is rebuilt from the tracked frame_data.txt (read-only); every TASK
best mask and every HIT mask and every distinct VISIT mask is re-expanded to
original line ids and its loads/energy recomputed.  Writes results.json.
"""
import glob
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FRAME = ROOT / "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt"
D = {14, 85, 140, 188, 236, 284, 332, 380, 16, 86, 143, 200, 208, 265, 322, 372}


class Geom:
    def __init__(self):
        raw = FRAME.read_text().splitlines()
        assert list(map(int, raw[0].split())) == [400, 400, 100]
        self.lines = [tuple(map(int, raw[401 + i].split())) for i in range(400)]
        self.y0 = set(map(int, raw[801].split()))
        assert len(self.y0) == 100
        self.free = [i for i in range(400) if i not in self.y0]
        assert len(self.free) == 300
        scratch_free = list(map(int, (HERE / "free_to_orig.txt").read_text().split()))
        assert scratch_free == self.free
        self.f2o = self.free
        self.o2f = {o: i for i, o in enumerate(self.free)}
        self.cache = {}

    def eval_hex(self, h):
        if h in self.cache:
            return self.cache[h]
        assert len(h) == 100, ("hex len", len(h))
        v = int(h, 16)
        assert 0 <= v < (1 << 400)
        chosen = [i for i in range(400) if (v >> i) & 1]
        assert len(chosen) == 100, ("not 100 lines", len(chosen))
        y0hit = [i for i in chosen if i in self.y0]
        assert not y0hit, ("Y0 bit set", y0hit[:3])
        ld = [0] * 400
        for li in chosen:
            for p in self.lines[li]:
                ld[p] += 1
        E = sum((x - 2) ** 2 for x in ld)
        rec = {
            "E": E,
            "hist": dict(sorted(Counter(ld).items())),
            "low": [p for p in range(400) if ld[p] == 1],
            "high": [p for p in range(400) if ld[p] == 3],
            "other": [p for p in range(400) if ld[p] not in (1, 2, 3)],
            "chosen": chosen,
        }
        self.cache[h] = rec
        return rec


def parse_visits(geom, fn):
    out = []
    for ln in Path(fn).read_text(encoding="utf-8", errors="replace").splitlines():
        if not ln.startswith("VISIT\t"):
            continue
        f = ln.split("\t")
        tag, task, it, E, h = f[1], int(f[2]), f[3], int(f[4]), f[5]
        rec = geom.eval_hex(h)
        if rec["E"] != E:
            raise AssertionError(f"VISIT energy mismatch {fn} {ln[:80]} real={rec['E']}")
        out.append({"file": Path(fn).name, "tag": tag, "task": task, "it": it, "E": E, "hex": h, "extra": f[6:]})
    return out


def parse_results(geom):
    runs = {}
    all_hits = []
    all_taskbest = []
    all_visits = []
    skip = {"seeds_all.tsv", "seeds_low.tsv", "seeds_gls24.tsv", "seeds_gls_main.tsv",
            "seeds_plateau24_shuf.tsv", "seeds_children.tsv", "kopt2_gls24.tsv"}
    for fn in sorted(glob.glob(str(HERE / "*.tsv"))):
        name = Path(fn).name
        if name.startswith("seeds_") or name in skip:
            continue
        lines = Path(fn).read_text(encoding="utf-8", errors="replace").splitlines()
        tasks = [l.split("\t") for l in lines if l.startswith("TASK\t")]
        hits = [l.split("\t") for l in lines if l.startswith("HIT\t")]
        if not tasks and not hits:
            continue
        mode = tasks[0][1] if tasks else hits[0][1]
        run = {"mode": mode, "tasks": len(tasks), "hits": len(hits), "bestE_hist": Counter(),
               "minE": None, "total_steps": 0, "total_task_ms": 0.0, "validated_tasks": 0,
               "distinct_best_masks": set()}
        for hrow in hits:
            E = int(hrow[5]); hx = hrow[6]
            rec = geom.eval_hex(hx)
            assert E == 0 and rec["E"] == 0 and rec["hist"] == {2: 400}, ("bad HIT", hrow[:8], rec["hist"])
            all_hits.append({"file": name, "mode": hrow[1], "task": int(hrow[2]), "steps": int(hrow[3]), "hex": hx})
            run["hits_valid_E0"] = run.get("hits_valid_E0", 0) + 1
        for r in tasks:
            mode_r = r[1]
            if mode_r in ("kick", "gls", "wtabu", "sa"):
                task = int(r[2]); steps = int(r[4]); ms = float(r[5]); startE = int(r[6]); bestE = int(r[7]); finalE = int(r[8]); hx = r[12]
            elif mode_r == "kopt2":
                task = int(r[2]); steps = int(r[3]); ms = float(r[4]); startE = int(r[5]); bestE = int(r[6]); finalE = int(r[7]); hx = r[15]
            else:
                raise AssertionError(("unknown TASK mode", mode_r, r[:5]))
            rec = geom.eval_hex(hx)
            if rec["E"] != bestE:
                raise AssertionError(f"TASK best energy mismatch {name} task {task}: reported {bestE} real {rec['E']}")
            run["bestE_hist"][bestE] += 1
            run["minE"] = bestE if run["minE"] is None else min(run["minE"], bestE)
            run["total_steps"] += steps
            run["total_task_ms"] += ms
            run["validated_tasks"] += 1
            run["distinct_best_masks"].add(hx)
            all_taskbest.append({"file": name, "mode": mode_r, "task": task, "steps": steps, "ms": ms,
                                 "startE": startE, "bestE": bestE, "finalE": finalE, "hex": hx})
        run["bestE_hist"] = {str(k): v for k, v in sorted(run["bestE_hist"].items())}
        run["distinct_best_masks"] = len(run["distinct_best_masks"])
        # visit rows
        vis = [l.split("\t") for l in lines if l.startswith("VISIT\t")]
        run["visit_rows"] = len(vis)
        runs[name] = run
        all_visits.extend(parse_visits(geom, fn))
    return runs, all_hits, all_taskbest, all_visits


def main():
    geom = Geom()
    runs, hits, taskbest, visits = parse_results(geom)
    # round18 reference masks
    r18 = []
    for ln in (HERE / "seeds_all.tsv").read_text().splitlines()[1:]:
        f = ln.split("\t")
        r18.append({"E": int(f[5]), "hex": f[6], "source": f"{f[0]}:{f[2]}"})
    r18_e16 = {x["hex"] for x in r18 if x["E"] == 16}
    r18_e24 = {x["hex"] for x in r18 if x["E"] == 24}
    # all distinct VISIT states by energy
    visit_by_E = defaultdict(set)
    visit_rows_by_E = Counter()
    visit_by_file_E = defaultdict(Counter)
    for v in visits:
        visit_by_E[v["E"]].add(v["hex"])
        visit_rows_by_E[v["E"]] += 1
        visit_by_file_E[v["file"]][v["E"]] += 1
    # E24 plateau analysis over all distinct visited E24 masks
    e24m = sorted(visit_by_E.get(24, set()))
    e24_info = []
    for h in e24m:
        rec = geom.eval_hex(h)
        e24_info.append(rec)
    e24_hist = Counter(tuple(sorted(r["hist"].items())) for r in e24_info)
    e24_lowD = Counter(len(set(r["low"]) & D) for r in e24_info)
    e24_highD = Counter(len(set(r["high"]) & D) for r in e24_info)
    e24_disjointD = sum(1 for r in e24_info if not ((set(r["low"]) | set(r["high"])) & D))
    e24_supports = set((tuple(sorted(r["low"])), tuple(sorted(r["high"]))) for r in e24_info)
    e24_match_r18 = len(set(e24m) & r18_e24)
    e24_new = len(set(e24m) - r18_e24)
    # E16 basin analysis
    e16m = sorted((visit_by_E.get(16, set())) | {x["hex"] for x in r18 if x["E"] == 16})
    e16_info = []
    for h in e16m:
        rec = geom.eval_hex(h)
        e16_info.append({"hex": h, "in_r18": h in r18_e16, "hist": rec["hist"], "low": rec["low"], "high": rec["high"],
                         "low_is_D": sorted(rec["low"]) == sorted(D - set(rec["high"])),
                         "supports_subset_D": (set(rec["low"]) | set(rec["high"])) <= D})
    e16_hist = Counter(tuple(sorted(geom.eval_hex(h)["hist"].items())) for h in e16m)
    # kopt2 summaries
    kopt = {}
    for t in taskbest:
        if t["mode"] != "kopt2":
            continue
        key = Path(t["file"]).name
        kopt.setdefault(key, []).append(t)
    # gather extra kopt fields by re-reading raw rows
    kopt_details = {}
    for fn in ("kopt2_seeds.tsv", "kopt2_gls24.tsv"):
        p = HERE / fn
        if not p.exists():
            continue
        rows = [l.split("\t") for l in p.read_text().splitlines() if l.startswith("TASK\t")]
        details = []
        for r in rows:
            details.append({"task": int(r[2]), "rounds": int(r[3]), "startE": int(r[5]), "bestE": int(r[6]),
                            "lastD": int(r[11]), "twoSteps": int(r[12]), "oneSteps": int(r[13]), "lastNeg": int(r[14]),
                            "hex": r[15], "seed": r[16]})
        kopt_details[fn] = details
    out = {
        "task": "task-90",
        "question": "Does a 2-cover disjoint from Y0 exist? Escape attempt from round18 fixed-Y0 low-energy basins.",
        "witness_found": len(hits) > 0,
        "validated_hits_E0": len(hits),
        "all_task_best_masks_validated": len(taskbest),
        "all_distinct_VISIT_masks_validated": len(geom.cache),
        "runs": runs,
        "overall_task_best_minE": min(t["bestE"] for t in taskbest),
        "overall_task_best_hist": {str(k): v for k, v in sorted(Counter(t["bestE"] for t in taskbest).items())},
        "visit_rows_by_E": {str(k): v for k, v in sorted(visit_rows_by_E.items())},
        "visit_distinct_masks_by_E": {str(k): len(v) for k, v in sorted(visit_by_E.items())},
        "visit_by_file_E": {fn: {str(k): v for k, v in sorted(c.items())} for fn, c in visit_by_file_E.items()},
        "E16": {
            "distinct_masks_total": len(e16m),
            "round18_masks": len(r18_e16),
            "new_masks_beyond_round18": len(set(e16m) - r18_e16),
            "load_histograms": {str(k): v for k, v in e16_hist.items()},
            "states": e16_info,
        },
        "E24_plateau": {
            "distinct_visited_masks": len(e24m),
            "round18_E24_best_masks": len(r18_e24),
            "exact_matches_round18": e24_match_r18,
            "new_vs_round18": e24_new,
            "load_histograms": {str(k): v for k, v in e24_hist.items()},
            "distinct_defect_supports_low_high": len(e24_supports),
            "support_completely_disjoint_from_D": e24_disjointD,
            "low_in_D_hist": dict(sorted(e24_lowD.items())),
            "high_in_D_hist": dict(sorted(e24_highD.items())),
            "note": "E24 plateau masks are visited states (local minima of weighted GLS descent), not necessarily round18-style best masks; every distinct mask was re-verified from tracked geometry.",
        },
        "kopt2": {},
        "hits": hits,
    }
    for fn, details in kopt_details.items():
        out["kopt2"][fn] = {
            "rows": len(details),
            "lastD_hist": {str(k): v for k, v in sorted(Counter(d["lastD"] for d in details).items())},
            "rows_with_negative_2swap": sum(1 for d in details if d["lastD"] < 0),
            "twoSteps_total": sum(d["twoSteps"] for d in details),
            "oneSteps_total": sum(d["oneSteps"] for d in details),
            "min_lastD": min(d["lastD"] for d in details),
            "startE_hist": {str(k): v for k, v in sorted(Counter(d["startE"] for d in details).items())},
        }
    (HERE / "results.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ["witness_found", "validated_hits_E0", "all_task_best_masks_validated",
                                          "all_distinct_VISIT_masks_validated", "overall_task_best_minE",
                                          "overall_task_best_hist", "visit_distinct_masks_by_E", "visit_rows_by_E"]}, indent=1))
    print("runs:")
    for name, r in runs.items():
        print(" ", name, "mode", r["mode"], "tasks", r["tasks"], "hits", r["hits"], "minE", r["minE"],
              "validated", r["validated_tasks"], "steps", r["total_steps"], "visits", r.get("visit_rows", 0),
              "bestE_hist", r["bestE_hist"])
    print("E16:", {k: v for k, v in out["E16"].items() if k != "states"})
    print("E24 plateau:", {k: v for k, v in out["E24_plateau"].items() if k != "note"})
    print("kopt2:", out["kopt2"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
