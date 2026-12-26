#!/usr/bin/env python3
"""Build REPORT.md and results_summary.json from final summary.json + raw logs."""
from __future__ import annotations
import json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

WORKERS = [
    # tag, wave, kind, solver, config summary, pid
    ("g42_pool10080_s1101", "W1 baseline", "PySAT incr", "glucose42", "seed=1101 perm=1 rndphase=1 shuffle=1 pool=10080", 36392),
    ("g42_pool1621_s1102", "W1 baseline", "PySAT incr", "glucose42", "seed=1102 perm=0 rndphase=1 shuffle=1 pool=1621", 35604),
    ("g4_pool10080_s1103", "W1 baseline", "PySAT incr", "glucose4", "seed=1103 perm=1 rndphase=1 shuffle=1 pool=10080", 26872),
    ("c153_pool1621_s1201", "W1 baseline", "PySAT incr", "cadical153", "seed=1201 perm=1 rndphase=1 shuffle=1 pool=1621", 14992),
    ("c153_pool10080_s1202", "W1 baseline", "PySAT incr", "cadical153", "seed=1202 perm=1 rndphase=1 shuffle=1 pool=10080", 10100),
    ("c195_pool1428_s1301", "W1 baseline", "PySAT incr", "cadical195", "seed=1301 perm=0 rndphase=1 shuffle=1 pool=1428", 24100),
    ("c300_pool10080_s1401", "W1 baseline", "PySAT incr", "cadical300", "seed=1401 perm=1 rndphase=1 shuffle=1 pool=10080", 9984),
    ("maplesat_pool1621_s1501", "W1 baseline", "PySAT nonincr-rebuild", "maplesat", "seed=1501 perm=1 rndphase=0 shuffle=1 pool=1621", 16968),
    ("cpsat_randobj_pool1621_s2101", "W2 extra", "CP-SAT", "ortools 9.15.6755", "random linear obj weights[-100,100], per-attempt 40s, 1 worker, pool=1621", 24828),
    ("cpsat_feas_poolnone_s2102", "W2 extra", "CP-SAT", "ortools 9.15.6755", "pure feasibility, per-attempt 40s, 1 worker, pool=none", 24676),
    ("cpsat_randobj_pool10080_s2103", "W2 extra", "CP-SAT", "ortools 9.15.6755", "random linear obj weights[-100,100], per-attempt 40s, 1 worker, pool=10080", 30028),
    ("maplesat_pool10080_s1502", "W2 extra", "PySAT nonincr-rebuild", "maplesat", "seed=1502 perm=1 rndphase=1 shuffle=1 pool=10080", 6492),
    ("maplesat_pool1428_s1503", "W2 extra", "PySAT nonincr-rebuild", "maplesat", "seed=1503 perm=1 rndphase=1 shuffle=1 pool=1428", 29900),
    ("maplecm_pool10080_s1504", "W2 extra", "PySAT nonincr-rebuild", "maplecm", "seed=1504 perm=1 rndphase=1 shuffle=1 pool=10080", 21856),
    ("maplesat_pool1621_s1505", "W3 extra", "PySAT nonincr-rebuild", "maplesat", "seed=1505 perm=1 rndphase=0 shuffle=1 pool=1621", 27612),
    ("maplesat_pool1621_s1506", "W3 extra", "PySAT nonincr-rebuild", "maplesat", "seed=1506 perm=1 rndphase=1 shuffle=0 pool=1621", 37556),
    ("maplesat_poolnone_s1507", "W3 extra", "PySAT nonincr-rebuild", "maplesat", "seed=1507 perm=1 rndphase=1 shuffle=1 pool=none", 10032),
    ("xor_c153_h2_pool1621_s3101", "W4 XOR", "PySAT XOR", "cadical153", "seed=3101 perm=1 rndphase=1 shuffle=1 pool=1621 hashes=2 size=128 nvars=654 clauses=28239", 37660),
    ("xor_g42_h1_pool10080_s3102", "W4 XOR", "PySAT XOR", "glucose42", "seed=3102 perm=1 rndphase=1 shuffle=1 pool=10080 hashes=1 size=200 nvars=599 clauses=36477", 6964),
    ("xor_c195_h4_pool1428_s3103", "W4 XOR", "PySAT XOR", "cadical195", "seed=3103 perm=1 rndphase=1 shuffle=1 pool=1428 hashes=4 size=96 nvars=780 clauses=28552", 15596),
]


def log_info(tag):
    f = HERE / "logs" / f"{tag}.log"
    txt = f.read_text(encoding="utf-8", errors="replace").splitlines() if f.exists() else []
    models = []
    for l in txt:
        if l.startswith("MODEL"):
            d = {}
            for key in ("idx", "solve_elapsed", "total_elapsed", "hex"):
                if f"{key}=" in l:
                    d[key] = l.split(f"{key}=")[1].split()[0]
            models.append(d)
    att = [l for l in txt if l.startswith("ATTEMPT")]
    att_stat = Counter(l.split("status=")[1].split()[0] for l in att)
    att_times = [float(l.split("solve_elapsed=")[1].split()[0]) for l in att if "solve_elapsed=" in l]
    err = HERE / "logs" / f"{tag}.stderr.log"
    errtxt = ""
    if err.exists():
        es = [x for x in err.read_text(encoding="utf-8", errors="replace").strip().splitlines() if x.strip()]
        if es:
            errtxt = es[-1]
    return {"models": models, "attempts": len(att), "attempt_status": dict(att_stat),
            "attempt_solve_s": [round(min(att_times), 2), round(max(att_times), 2)] if att_times else None,
            "stderr_last": errtxt}


def main():
    s = json.loads((HERE / "summary.json").read_text())
    stopped = json.loads((HERE / "out" / "stopped.json").read_text())
    workers = []
    for tag, wave, kind, solver, cfg, pid in WORKERS:
        info = log_info(tag)
        if kind == "CP-SAT":
            status = f"{info['attempts']} attempts, all UNKNOWN (0 models)"
        elif kind == "PySAT XOR":
            status = "BUILD_FAIL before solving: " + info["stderr_last"]
        elif info["models"]:
            tm = ", ".join(f"{m['solve_elapsed']}s (total {m['total_elapsed']}s)" for m in info["models"])
            status = f"{len(info['models'])} model(s) at {tm}; stopped while continuing"
        else:
            status = "0 models; first-model solve still running at forced stop"
        workers.append({"tag": tag, "wave": wave, "kind": kind, "solver": solver, "config": cfg, "pid": pid,
                        "models": len(info["models"]), "model_times": info["models"], "status": status,
                        **({k: info[k] for k in ("attempts", "attempt_status", "attempt_solve_s")} if kind == "CP-SAT" else {})})
    out = dict(s)
    out["workers"] = workers
    out["stop"] = {"forced_stop_at": stopped["stopped_at"], "killed_pids": stopped["killed"],
                   "xor_workers_exited_before_stop": [r["pid"] for r in workers if r["kind"] == "PySAT XOR"]}
    (HERE / "results_summary.json").write_text(json.dumps(out, indent=1))
    (HERE / "out" / "launch_registry.json").write_text(json.dumps(workers, indent=1))
    # also save registry into launch script companion? static data above is authoritative.
    recs = s["records"]
    full_by_hex = {r["hex"]: r for r in (json.loads(x) for x in (HERE / "results.jsonl").read_text().splitlines() if x.strip())}
    L = []
    A = L.append
    A("# Round18 `asym-sat-round18` — randomized SAT / CP-SAT / XOR-hash sampling for asymmetric 2-covers (task-83)")
    A("")
    A("Scratch-only experiment (new `scratch/asym-sat-round18/`, 3.4 MB); **no tracked file edited, no commit, no push**.")
    A("")
    A("## 0. Bottom line")
    A("")
    A(f"* **{s['n_distinct']} distinct SAT models found; {s['n_valid']}/{s['n_distinct']} independently valid** 100-line 2-covers of W(3,7) (100 distinct lines, every one of 400 points load exactly 2). All {s['n_distinct']} raw model rows were distinct; no duplicates.")
    A(f"* Profiles: **H_A {s['profiles'].get('H_A',0)}, H_B {s['profiles'].get('H_B',0)}, Y0_type {s['profiles'].get('Y0_type',0)}**; no fourth profile.")
    A(f"* Exact C automorphism enumeration (line graph and coloured line+point bipartite incidence graph; all counts complete, cap 4096): **line order `{s['aut_order_line']}`, bipartite order `{s['aut_order_bip']}`**.")
    A(f"* **Trivial-Aut/asymmetric models: {len(s['asymmetric_trivial_aut'])}. No Aut-order-1 model was found.**")
    A(f"* Random Sp-transvection walk (budget 20,000,000): **{s['walk_hits']}/{s['n_valid']} hit `known1428`**; every terminal mask was independently re-parsed, is valid, and is a literal member of `known1428`. Steps: {min(s['walk_hit_steps'])}..{max(s['walk_hit_steps'])}.")
    A(f"* Literal membership: in old1428 `{s['membership']['in_known1428']}`, in known1621 `{s['membership']['in_known1621']}`, in full B_pseudo-fixed census10080 `{s['membership']['in_known10080']}`. Thus all models are outside the explicit blocked pools, yet positive walk hits put all of them in the existing pseudo-involution Sp-orbit family.")
    A("* Therefore this bounded randomized sampling campaign produced **no new orbit, no asymmetric 2-cover, no new profile and no Y0-disjoint cover**. It is not an exhaustive or non-existence result.")
    A("* CP-SAT portfolio: **0 models** in 48 total single-worker attempts (40 s each), all returned UNKNOWN. XOR/hash PySAT portfolio: **0 solving runs**, all three workers failed at startup on a backend-map bug (`Glucose41` attribute lookup; see §3). Neither zero is evidence of infeasibility.")
    A("")
    A("## 1. Encoding, pools and randomization")
    A("")
    A("* Variables are the 400 isotropic lines of W(3,7) in tracked `wplane.build(7)` order. For each of the 400 points, its 8 incident lines satisfy exact sum 2: all C(8,3)=56 negative triples per point (22,400 clauses) and 8 positive clauses of size 7 per point (3,200 clauses) = **25,600 base clauses on 400 variables** (`src/common.py:base_clauses`).")
    A("* Explicit blocker pools loaded read-only from tracked artifacts: **1621** = `pools.json.gz` A186+B1428+E7; **1428** = old `pseudo1428_masks.json`; **10080** = full B_pseudo-fixed census (`w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`, verified contain old1428). Each blocker is one all-negative 100-literal clause. Blocked totals were 27,221 (1621), 27,028 (1428) and 35,680 (10080); one run used no pool (25,600).")
    A("* `src/sat_worker.py` options: random permutation of the 400 variable names (`perm`), random initial phase polarities (`rndphase`), shuffled clause order including blockers (`shuffle`), solver random seed. CaDiCaL195 additionally set `lucky=0,shuffle=1`; Glucose42 set `set_rnd_seed, set_rnd_pol=True, set_rnd_init_act=True, set_rnd_freq=0.03`; both received `set_phases`. Other CaDiCaL/Glucose variants kept default tuning with a seed. Non-incremental backends (`maplesat`, `maplecm`) were restarted from base+blockers+accumulated no-goods for every model.")
    A("* No-goods are added for each model returned by that worker (100-literal negative clause in worker numbering; maplesat/maplecm rebuild includes all prior no-goods). No no-goods for un-found models or other workers' models were added beyond the selected explicit pool.")
    A("* Independent validation and classification: `src/classify.py` re-reads raw worker JSONL, recomputes geometry from tracked `wplane`, verifies 100 distinct lines and all loads2, checks raw worker line consistency, computes the skew-common-neighbour profile, checks literal membership in A186/B1428/E7/1621/1428/10080, runs `bin/spwalk.exe` against `known1428`, and runs `bin/ir_aut_m2.exe` (compiled with `gcc -O3 -march=native -fopenmp` from tracked round14 `ir_aut_m2.c`, cap4096, 4 threads). Walk and Aut outputs are in `results.jsonl` / `summary.json`; final log `out/classify_final.log`.")
    A("")
    A("## 2. Models (all independently validated; full witnesses in `results.jsonl`)")
    A("")
    A("| # | hex prefix (16 digits of 100) | profile | Aut line | Aut bip | complete | in1621 / in1428 / in10080 | overlap Y0 | walk hit step | terminal in known1428 | source worker:idx |")
    A("|---:|---|---|---:|---:|---|---|---|---:|---|---|")
    for i, r in enumerate(recs):
        line = next(x for x in s["records"] if x["hex"] == r["hex"])
        full = full_by_hex[r["hex"]]
        A(f"| {i} | `{r['hex'][:16]}` | {r['profile_label']} | {r['aut_line']} | {r['aut_bip']} | {r['aut_complete']} | {int(full['in_known1621'])} / {int(full['in_known1428'])} / {int(full['in_known10080'])} | {r['overlap_Y0']} | {r['walk_known1428']['hit_step']} | {r['walk_known1428']['terminal_in_known1428']} | {', '.join(line['sources'])} |")
    A("")
    A("All 11 models have line-graph and coloured bipartite incidence-graph automorphism groups of equal order (4 for the 8 H_A models, 16 for the 3 H_B/Y0_type models), each with `complete=true` far below the cap. By K3435/K3446 every non-trivial-stabilizer 2-cover belongs to the known pseudo-involution orbit family; the positive random-transvection hits on `known1428` independently confirm each model is an Sp-transport of that family. No model is literal in old1428 or known10080, consistent with generic conjugates rather than B_pseudo-fixed members.")
    A("")
    A("Aut order distributions: line `{4: 8, 16: 3}`; bipartite `{4: 8, 16: 3}`. Profile×Aut: H_A×4 = 8; H_B×16 = 1; Y0_type×16 = 2. Y0 overlap range 21..35; no overlap 0 or 100.")
    A("")
    A("Full 100-hex-digit witnesses:")
    A("")
    for i, r in enumerate(recs):
        A(f"* model {i} (`{r['profile_label']}`, Aut {r['aut_line']}/{r['aut_bip']}, Y0∩={r['overlap_Y0']}): `0x{r['hex']}`")
    A("")
    A("## 3. Worker portfolio and outcomes")
    A("")
    A(f"20 processes were launched in four waves (W1 baseline randomized PySAT; W2 extra CP-SAT + maplesat/maplecm; W3 additional maplesat; W4 random-XOR PySAT). The 17 processes still alive were force-stopped at **{stopped['stopped_at']}**; the 3 XOR workers had already exited at startup. `out/pids_sat.json`, `out/stopped.json`, `logs/*.log`, `results_summary.json:workers` record this.")
    A("")
    A("| worker tag | wave / kind | solver | config | pid | models | outcome at stop |")
    A("|---|---|---|---|---:|---:|---|")
    for w in workers:
        A(f"| `{w['tag']}` | {w['wave']} / {w['kind']} | {w['solver']} | {w['config']} | {w['pid']} | {w['models']} | {w['status']} |")
    A("")
    A("Model-producing workers (8): `g42_pool10080_s1101` 2, `g42_pool1621_s1102` 3, `c153_pool1621_s1201` 1, `c153_pool10080_s1202` 1, `maplesat_pool1621_s1501` 1, `maplesat_pool10080_s1502` 1, `maplesat_pool1621_s1505` 1, `maplecm_pool10080_s1504` 1. Of the 14 non-XOR PySAT workers, 8 produced models and 6 (`g4_pool10080_s1103`, `c195_pool1428_s1301`, `c300_pool10080_s1401`, `maplesat_pool1428_s1503`, `maplesat_pool1621_s1506`, `maplesat_poolnone_s1507`) were still solving their first model when stopped; zero-model PySAT runs are censored at the forced stop, not UNSAT/timeout claims. The 3 XOR workers failed at startup (§ below).")
    A("")
    A("### CP-SAT observations")
    A("")
    for w in workers:
        if w["kind"] == "CP-SAT":
            A(f"* `{w['tag']}`: {w['attempts']} attempts, statuses {w['attempt_status']}, per-attempt solve range {w['attempt_solve_s']} s, 0 models.")
    A("")
    A("Each CP-SAT attempt was a fresh exact-2of8 model with single search worker (`num_search_workers=1`), `stop_after_first_solution=True`, `randomize_search=True`, a fresh random seed, 40 s attempt cap and accumulated no-goods for found models (none found). `random_obj` used fresh random integer line weights in [-100,100] maximized; `feas` was pure feasibility with no pool. All attempts returned `UNKNOWN` at the per-attempt cap, so CP-SAT contributed no model and no infeasibility evidence. It remains untested whether longer per-attempt budgets or multi-worker CP-SAT would produce models.")
    A("")
    A("### XOR/hash observation (build failure, not a mathematical negative)")
    A("")
    A("All three W4 XOR workers logged `hash_specs` then crashed before constructing a solver: `src/xor_worker.py` eagerly evaluated a backend map containing `ps.Glucose41`, which is absent in this installed PySAT (`AttributeError: module 'pysat.solvers' has no attribute 'Glucose41'`). Their planned cells were: CaDiCaL153, pool1621, 2 parity hashes of 128 lines (nvars654, 28239 clauses); Glucose42, pool10080, 1 parity hash of 200 lines (nvars599, 36477 clauses); CaDiCaL195, pool1428, 4 parity hashes of 96 lines (nvars780, 28552 clauses). **None solved; XOR/hash constraints therefore yielded zero models and no evidence.** The hash-cell generator/Tseitin encoding was not exercised at all. `src/xor_worker.py` was left as-run for exact reproducibility; this startup bug should be fixed before any future XOR attempt.")
    A("")
    A("## 4. Interpretation and honest limits")
    A("")
    A("* All 11 models are new explicit masks relative to old1428 / known1621 / known10080, but all 11 have positive Sp-transvection walks into known1428 and exact non-trivial Aut, so they are existing-orbit transports, not new orbits or asymmetric covers.")
    A("* By tracked K3435 (solver-reported exclusion of all non-pseudo prime-order stabilizers) and K3446 (complete B-fixed census10080 all normalizer transports of old1428), every 2-cover with non-trivial stabilizer lies in the known pseudo orbit; a genuinely new 2-cover must have trivial stabilizer. No such model appeared here; this does not prove none exists.")
    A("* Search was bounded by roughly 20 minutes wall and CPU contention with other round18 workers; the forced stop at 20:52:06 JST censored all still-running workers mid-solve (workers' own maxtime had not expired). Model counts per solver are observations, not rates or exhaustions. Random phases/permutations/pools changed which known-orbit members were found but did not reach an Aut-order-1 model in this sample.")
    A("* No NetworkX re-check of the 11 Aut counts was performed here; the C enumerator is the same exact individualization-refinement port calibrated in round14 (root13 H_B model count16 matched NetworkX) and all counts are complete far below cap4096. Walk terminal membership was independently re-parsed against literal known1428.")
    A("* Scratch size is about 3.4 MB, far below the 200 MB budget. All files are new under `scratch/asym-sat-round18/`; no tracked file was edited and no commit/push occurred.")
    A("")
    A("## 5. Reproduce")
    A("")
    A("```powershell")
    A("cd scratch/asym-sat-round18")
    A("# deterministic inputs copied from tracked artifacts/teammate scratch before cutoff; provenance/hashes in data/README_data.txt")
    A("python -u src/classify.py > out/classify_final.log   # validates models, profiles, membership, walk, exact C Aut")
    A("python -u src/make_report.py                         # rebuilds REPORT.md, results_summary.json")
    A("# search re-run (takes ~20 min; exact worker configs in REPORT section 3 and out/launch_registry.json):")
    A("#   pwsh -NoProfile -File src/launch_sat.ps1 -MaxTime 1050")
    A("#   plus CP-SAT / extra maplesat / (fixed) XOR workers as listed in section 3")
    A("```")
    A("")
    A("## 6. Files")
    A("")
    A("`README.md`, `REPORT.md`, `results.jsonl` (per-model full records), `summary.json`, `results_summary.json` (includes worker table/CPSAT statuses), `out/classify_final.log`, `out/stopped.json`, `out/pids_sat.json`, `out/launch_registry.json`, `out/aut_results.jsonl`, `out/walk_cache.json`, `out/geometry.txt`, `out/tasks_aut.bin`, `out/pilot_solvers.json`, `models/*.models.jsonl` (raw 11 rows + empty logs), `logs/*.log`, `src/` (`common.py`, `sat_worker.py`, `cpsat_worker.py`, `xor_worker.py`, `launch_sat.ps1`, `classify.py`, `make_report.py`, `pilot_solvers.py`, copies of tracked `ir_aut_m2.c`/`spwalk.c`), `bin/ir_aut_m2.exe`, `bin/spwalk.exe`, `data/` (`geom.txt`, `transvections.bin` SHA256 `864964C94B0E574B616F2F30A38A2EFD46E6E2F4C83568874EBF8989300417B1`, `known1428_hex.txt`, `known10080_hex.txt`, `y0_hex.txt`).")
    A("")
    (HERE / "REPORT.md").write_text("\n".join(L), encoding="utf-8")
    print("wrote REPORT.md, results_summary.json, out/launch_registry.json")


if __name__ == "__main__":
    main()
