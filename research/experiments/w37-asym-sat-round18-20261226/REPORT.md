# Round18 `asym-sat-round18` — randomized SAT / CP-SAT / XOR-hash sampling for asymmetric 2-covers (task-83)

Scratch-only experiment (new `scratch/asym-sat-round18/`, 3.4 MB); **no tracked file edited, no commit, no push**.

## 0. Bottom line

* **11 distinct SAT models found; 11/11 independently valid** 100-line 2-covers of W(3,7) (100 distinct lines, every one of 400 points load exactly 2). All 11 raw model rows were distinct; no duplicates.
* Profiles: **H_A 8, H_B 1, Y0_type 2**; no fourth profile.
* Exact C automorphism enumeration (line graph and coloured line+point bipartite incidence graph; all counts complete, cap 4096): **line order `{'16': 3, '4': 8}`, bipartite order `{'16': 3, '4': 8}`**.
* **Trivial-Aut/asymmetric models: 0. No Aut-order-1 model was found.**
* Random Sp-transvection walk (budget 20,000,000): **11/11 hit `known1428`**; every terminal mask was independently re-parsed, is valid, and is a literal member of `known1428`. Steps: 4855..150162.
* Literal membership: in old1428 `0`, in known1621 `0`, in full B_pseudo-fixed census10080 `0`. Thus all models are outside the explicit blocked pools, yet positive walk hits put all of them in the existing pseudo-involution Sp-orbit family.
* Therefore this bounded randomized sampling campaign produced **no new orbit, no asymmetric 2-cover, no new profile and no Y0-disjoint cover**. It is not an exhaustive or non-existence result.
* CP-SAT portfolio: **0 models** in 48 total single-worker attempts (40 s each), all returned UNKNOWN. XOR/hash PySAT portfolio: **0 solving runs**, all three workers failed at startup on a backend-map bug (`Glucose41` attribute lookup; see §3). Neither zero is evidence of infeasibility.

## 1. Encoding, pools and randomization

* Variables are the 400 isotropic lines of W(3,7) in tracked `wplane.build(7)` order. For each of the 400 points, its 8 incident lines satisfy exact sum 2: all C(8,3)=56 negative triples per point (22,400 clauses) and 8 positive clauses of size 7 per point (3,200 clauses) = **25,600 base clauses on 400 variables** (`src/common.py:base_clauses`).
* Explicit blocker pools loaded read-only from tracked artifacts: **1621** = `pools.json.gz` A186+B1428+E7; **1428** = old `pseudo1428_masks.json`; **10080** = full B_pseudo-fixed census (`w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`, verified contain old1428). Each blocker is one all-negative 100-literal clause. Blocked totals were 27,221 (1621), 27,028 (1428) and 35,680 (10080); one run used no pool (25,600).
* `src/sat_worker.py` options: random permutation of the 400 variable names (`perm`), random initial phase polarities (`rndphase`), shuffled clause order including blockers (`shuffle`), solver random seed. CaDiCaL195 additionally set `lucky=0,shuffle=1`; Glucose42 set `set_rnd_seed, set_rnd_pol=True, set_rnd_init_act=True, set_rnd_freq=0.03`; both received `set_phases`. Other CaDiCaL/Glucose variants kept default tuning with a seed. Non-incremental backends (`maplesat`, `maplecm`) were restarted from base+blockers+accumulated no-goods for every model.
* No-goods are added for each model returned by that worker (100-literal negative clause in worker numbering; maplesat/maplecm rebuild includes all prior no-goods). No no-goods for un-found models or other workers' models were added beyond the selected explicit pool.
* Independent validation and classification: `src/classify.py` re-reads raw worker JSONL, recomputes geometry from tracked `wplane`, verifies 100 distinct lines and all loads2, checks raw worker line consistency, computes the skew-common-neighbour profile, checks literal membership in A186/B1428/E7/1621/1428/10080, runs `bin/spwalk.exe` against `known1428`, and runs `bin/ir_aut_m2.exe` (compiled with `gcc -O3 -march=native -fopenmp` from tracked round14 `ir_aut_m2.c`, cap4096, 4 threads). Walk and Aut outputs are in `results.jsonl` / `summary.json`; final log `out/classify_final.log`.

## 2. Models (all independently validated; full witnesses in `results.jsonl`)

| # | hex prefix (16 digits of 100) | profile | Aut line | Aut bip | complete | in1621 / in1428 / in10080 | overlap Y0 | walk hit step | terminal in known1428 | source worker:idx |
|---:|---|---|---:|---:|---|---|---|---:|---|---|
| 0 | `0226114c04902088` | Y0_type | 16 | 16 | True | 0 / 0 / 0 | 21 | 36477 | True | g42_pool10080_s1101:1 |
| 1 | `05120092288a0115` | H_A | 4 | 4 | True | 0 / 0 / 0 | 25 | 42732 | True | maplesat_pool10080_s1502:0 |
| 2 | `10c0941082524022` | H_A | 4 | 4 | True | 0 / 0 / 0 | 35 | 126770 | True | c153_pool1621_s1201:0 |
| 3 | `128a21288c00b0c0` | H_A | 4 | 4 | True | 0 / 0 / 0 | 32 | 25699 | True | g42_pool1621_s1102:1 |
| 4 | `1290808848622415` | H_A | 4 | 4 | True | 0 / 0 / 0 | 31 | 150162 | True | maplesat_pool1621_s1501:0 |
| 5 | `240ca201382250a0` | H_B | 16 | 16 | True | 0 / 0 / 0 | 27 | 4855 | True | g42_pool1621_s1102:0 |
| 6 | `28270124908085a0` | H_A | 4 | 4 | True | 0 / 0 / 0 | 31 | 105252 | True | c153_pool10080_s1202:0 |
| 7 | `4208a4210a0a1180` | H_A | 4 | 4 | True | 0 / 0 / 0 | 31 | 31416 | True | maplesat_pool1621_s1505:0 |
| 8 | `4424a0a890008988` | Y0_type | 16 | 16 | True | 0 / 0 / 0 | 24 | 37522 | True | g42_pool10080_s1101:0 |
| 9 | `44624110c8424230` | H_A | 4 | 4 | True | 0 / 0 / 0 | 29 | 141829 | True | maplecm_pool10080_s1504:0 |
| 10 | `6014a22102601406` | H_A | 4 | 4 | True | 0 / 0 / 0 | 25 | 81405 | True | g42_pool1621_s1102:2 |

All 11 models have line-graph and coloured bipartite incidence-graph automorphism groups of equal order (4 for the 8 H_A models, 16 for the 3 H_B/Y0_type models), each with `complete=true` far below the cap. By K3435/K3446 every non-trivial-stabilizer 2-cover belongs to the known pseudo-involution orbit family; the positive random-transvection hits on `known1428` independently confirm each model is an Sp-transport of that family. No model is literal in old1428 or known10080, consistent with generic conjugates rather than B_pseudo-fixed members.

Aut order distributions: line `{4: 8, 16: 3}`; bipartite `{4: 8, 16: 3}`. Profile×Aut: H_A×4 = 8; H_B×16 = 1; Y0_type×16 = 2. Y0 overlap range 21..35; no overlap 0 or 100.

Full 100-hex-digit witnesses:

* model 0 (`Y0_type`, Aut 16/16, Y0∩=21): `0x0226114c04902088491092300803238222804060924580a088015118250502023120a8240a03024301c1410b014124854118`
* model 1 (`H_A`, Aut 4/4, Y0∩=25): `0x05120092288a01150222124502120580c0582128101505086810420a280d81028230420a0c22208444d085408914460c5050`
* model 2 (`H_A`, Aut 4/4, Y0∩=35): `0x10c094108252402290602602480c430410c60086303005241218018540606104321208065008a49404114861092c14064484`
* model 3 (`H_A`, Aut 4/4, Y0∩=32): `0x128a21288c00b0c0482869004a05124b022809240306c22102507006288444224150b090110d042603068080240802080111`
* model 4 (`H_A`, Aut 4/4, Y0∩=31): `0x129080884862241502009288510c801209843104a0098049248148209104550421200c12882d008824221231228314029824`
* model 5 (`H_B`, Aut 16/16, Y0∩=27): `0x240ca201382250a0a0203480c30c2443021834114104906110c19410c10488345200e0285280a48809058204202400500811`
* model 6 (`H_A`, Aut 4/4, Y0∩=31): `0x28270124908085a0603604405206244700980508c845101a00d202a26140086a0a08c442091442484c440300140020a00111`
* model 7 (`H_A`, Aut 4/4, Y0∩=31): `0x4208a4210a0a118031104308830406c0428a1082211410c3044214440250960041861030854026030203a0a04c260450a482`
* model 8 (`Y0_type`, Aut 16/16, Y0∩=24): `0x4424a0a89000898829211800a1410a61404051030a50440c0060e4484840248282832180044860651440802a10aa06240360`
* model 9 (`H_A`, Aut 4/4, Y0∩=29): `0x44624110c842423018c214804a60486018310c028c8261102141581190882055014960242120a82a09110806020080808181`
* model 10 (`H_A`, Aut 4/4, Y0∩=25): `0x6014a221026014062622060206242425011800d4441241210422a2182015021c050c020a2088528a202804442c28814a0584`

## 3. Worker portfolio and outcomes

20 processes were launched in four waves (W1 baseline randomized PySAT; W2 extra CP-SAT + maplesat/maplecm; W3 additional maplesat; W4 random-XOR PySAT). The 17 processes still alive were force-stopped at **2026-12-26T20:52:06.6513145+09:00**; the 3 XOR workers had already exited at startup. `out/pids_sat.json`, `out/stopped.json`, `logs/*.log`, `results_summary.json:workers` record this.

| worker tag | wave / kind | solver | config | pid | models | outcome at stop |
|---|---|---|---|---:|---:|---|
| `g42_pool10080_s1101` | W1 baseline / PySAT incr | glucose42 | seed=1101 perm=1 rndphase=1 shuffle=1 pool=10080 | 36392 | 2 | 2 model(s) at 135.33s (total 147.12s), 441.68s (total 588.97s); stopped while continuing |
| `g42_pool1621_s1102` | W1 baseline / PySAT incr | glucose42 | seed=1102 perm=0 rndphase=1 shuffle=1 pool=1621 | 35604 | 3 | 3 model(s) at 147.64s (total 157.52s), 320.31s (total 477.83s), 686.01s (total 1163.85s); stopped while continuing |
| `g4_pool10080_s1103` | W1 baseline / PySAT incr | glucose4 | seed=1103 perm=1 rndphase=1 shuffle=1 pool=10080 | 26872 | 0 | 0 models; first-model solve still running at forced stop |
| `c153_pool1621_s1201` | W1 baseline / PySAT incr | cadical153 | seed=1201 perm=1 rndphase=1 shuffle=1 pool=1621 | 14992 | 1 | 1 model(s) at 468.19s (total 479.05s); stopped while continuing |
| `c153_pool10080_s1202` | W1 baseline / PySAT incr | cadical153 | seed=1202 perm=1 rndphase=1 shuffle=1 pool=10080 | 10100 | 1 | 1 model(s) at 918.59s (total 931.52s); stopped while continuing |
| `c195_pool1428_s1301` | W1 baseline / PySAT incr | cadical195 | seed=1301 perm=0 rndphase=1 shuffle=1 pool=1428 | 24100 | 0 | 0 models; first-model solve still running at forced stop |
| `c300_pool10080_s1401` | W1 baseline / PySAT incr | cadical300 | seed=1401 perm=1 rndphase=1 shuffle=1 pool=10080 | 9984 | 0 | 0 models; first-model solve still running at forced stop |
| `maplesat_pool1621_s1501` | W1 baseline / PySAT nonincr-rebuild | maplesat | seed=1501 perm=1 rndphase=0 shuffle=1 pool=1621 | 16968 | 1 | 1 model(s) at 42.42s (total 50.97s); stopped while continuing |
| `cpsat_randobj_pool1621_s2101` | W2 extra / CP-SAT | ortools 9.15.6755 | random linear obj weights[-100,100], per-attempt 40s, 1 worker, pool=1621 | 24828 | 0 | 17 attempts, all UNKNOWN (0 models) |
| `cpsat_feas_poolnone_s2102` | W2 extra / CP-SAT | ortools 9.15.6755 | pure feasibility, per-attempt 40s, 1 worker, pool=none | 24676 | 0 | 18 attempts, all UNKNOWN (0 models) |
| `cpsat_randobj_pool10080_s2103` | W2 extra / CP-SAT | ortools 9.15.6755 | random linear obj weights[-100,100], per-attempt 40s, 1 worker, pool=10080 | 30028 | 0 | 13 attempts, all UNKNOWN (0 models) |
| `maplesat_pool10080_s1502` | W2 extra / PySAT nonincr-rebuild | maplesat | seed=1502 perm=1 rndphase=1 shuffle=1 pool=10080 | 6492 | 1 | 1 model(s) at 257.20s (total 261.74s); stopped while continuing |
| `maplesat_pool1428_s1503` | W2 extra / PySAT nonincr-rebuild | maplesat | seed=1503 perm=1 rndphase=1 shuffle=1 pool=1428 | 29900 | 0 | 0 models; first-model solve still running at forced stop |
| `maplecm_pool10080_s1504` | W2 extra / PySAT nonincr-rebuild | maplecm | seed=1504 perm=1 rndphase=1 shuffle=1 pool=10080 | 21856 | 1 | 1 model(s) at 664.68s (total 669.34s); stopped while continuing |
| `maplesat_pool1621_s1505` | W3 extra / PySAT nonincr-rebuild | maplesat | seed=1505 perm=1 rndphase=0 shuffle=1 pool=1621 | 27612 | 1 | 1 model(s) at 200.10s (total 214.99s); stopped while continuing |
| `maplesat_pool1621_s1506` | W3 extra / PySAT nonincr-rebuild | maplesat | seed=1506 perm=1 rndphase=1 shuffle=0 pool=1621 | 37556 | 0 | 0 models; first-model solve still running at forced stop |
| `maplesat_poolnone_s1507` | W3 extra / PySAT nonincr-rebuild | maplesat | seed=1507 perm=1 rndphase=1 shuffle=1 pool=none | 10032 | 0 | 0 models; first-model solve still running at forced stop |
| `xor_c153_h2_pool1621_s3101` | W4 XOR / PySAT XOR | cadical153 | seed=3101 perm=1 rndphase=1 shuffle=1 pool=1621 hashes=2 size=128 nvars=654 clauses=28239 | 37660 | 0 | BUILD_FAIL before solving: AttributeError: module 'pysat.solvers' has no attribute 'Glucose41'. Did you mean: 'Glucose4'? |
| `xor_g42_h1_pool10080_s3102` | W4 XOR / PySAT XOR | glucose42 | seed=3102 perm=1 rndphase=1 shuffle=1 pool=10080 hashes=1 size=200 nvars=599 clauses=36477 | 6964 | 0 | BUILD_FAIL before solving: AttributeError: module 'pysat.solvers' has no attribute 'Glucose41'. Did you mean: 'Glucose4'? |
| `xor_c195_h4_pool1428_s3103` | W4 XOR / PySAT XOR | cadical195 | seed=3103 perm=1 rndphase=1 shuffle=1 pool=1428 hashes=4 size=96 nvars=780 clauses=28552 | 15596 | 0 | BUILD_FAIL before solving: AttributeError: module 'pysat.solvers' has no attribute 'Glucose41'. Did you mean: 'Glucose4'? |

Model-producing workers (8): `g42_pool10080_s1101` 2, `g42_pool1621_s1102` 3, `c153_pool1621_s1201` 1, `c153_pool10080_s1202` 1, `maplesat_pool1621_s1501` 1, `maplesat_pool10080_s1502` 1, `maplesat_pool1621_s1505` 1, `maplecm_pool10080_s1504` 1. Of the 14 non-XOR PySAT workers, 8 produced models and 6 (`g4_pool10080_s1103`, `c195_pool1428_s1301`, `c300_pool10080_s1401`, `maplesat_pool1428_s1503`, `maplesat_pool1621_s1506`, `maplesat_poolnone_s1507`) were still solving their first model when stopped; zero-model PySAT runs are censored at the forced stop, not UNSAT/timeout claims. The 3 XOR workers failed at startup (§ below).

### CP-SAT observations

* `cpsat_randobj_pool1621_s2101`: 17 attempts, statuses {'UNKNOWN': 17}, per-attempt solve range [39.81, 40.08] s, 0 models.
* `cpsat_feas_poolnone_s2102`: 18 attempts, statuses {'UNKNOWN': 18}, per-attempt solve range [39.73, 40.72] s, 0 models.
* `cpsat_randobj_pool10080_s2103`: 13 attempts, statuses {'UNKNOWN': 13}, per-attempt solve range [33.85, 40.05] s, 0 models.

Each CP-SAT attempt was a fresh exact-2of8 model with single search worker (`num_search_workers=1`), `stop_after_first_solution=True`, `randomize_search=True`, a fresh random seed, 40 s attempt cap and accumulated no-goods for found models (none found). `random_obj` used fresh random integer line weights in [-100,100] maximized; `feas` was pure feasibility with no pool. All attempts returned `UNKNOWN` at the per-attempt cap, so CP-SAT contributed no model and no infeasibility evidence. It remains untested whether longer per-attempt budgets or multi-worker CP-SAT would produce models.

### XOR/hash observation (build failure, not a mathematical negative)

All three W4 XOR workers logged `hash_specs` then crashed before constructing a solver: `src/xor_worker.py` eagerly evaluated a backend map containing `ps.Glucose41`, which is absent in this installed PySAT (`AttributeError: module 'pysat.solvers' has no attribute 'Glucose41'`). Their planned cells were: CaDiCaL153, pool1621, 2 parity hashes of 128 lines (nvars654, 28239 clauses); Glucose42, pool10080, 1 parity hash of 200 lines (nvars599, 36477 clauses); CaDiCaL195, pool1428, 4 parity hashes of 96 lines (nvars780, 28552 clauses). **None solved; XOR/hash constraints therefore yielded zero models and no evidence.** The hash-cell generator/Tseitin encoding was not exercised at all. `src/xor_worker.py` was left as-run for exact reproducibility; this startup bug should be fixed before any future XOR attempt.

## 4. Interpretation and honest limits

* All 11 models are new explicit masks relative to old1428 / known1621 / known10080, but all 11 have positive Sp-transvection walks into known1428 and exact non-trivial Aut, so they are existing-orbit transports, not new orbits or asymmetric covers.
* By tracked K3435 (solver-reported exclusion of all non-pseudo prime-order stabilizers) and K3446 (complete B-fixed census10080 all normalizer transports of old1428), every 2-cover with non-trivial stabilizer lies in the known pseudo orbit; a genuinely new 2-cover must have trivial stabilizer. No such model appeared here; this does not prove none exists.
* Search was bounded by roughly 20 minutes wall and CPU contention with other round18 workers; the forced stop at 20:52:06 JST censored all still-running workers mid-solve (workers' own maxtime had not expired). Model counts per solver are observations, not rates or exhaustions. Random phases/permutations/pools changed which known-orbit members were found but did not reach an Aut-order-1 model in this sample.
* No NetworkX re-check of the 11 Aut counts was performed here; the C enumerator is the same exact individualization-refinement port calibrated in round14 (root13 H_B model count16 matched NetworkX) and all counts are complete far below cap4096. Walk terminal membership was independently re-parsed against literal known1428.
* Scratch size is about 3.4 MB, far below the 200 MB budget. All files are new under `scratch/asym-sat-round18/`; no tracked file was edited and no commit/push occurred.

## 5. Reproduce

```powershell
cd scratch/asym-sat-round18
# deterministic inputs copied from tracked artifacts/teammate scratch before cutoff; provenance/hashes in data/README_data.txt
python -u src/classify.py > out/classify_final.log   # validates models, profiles, membership, walk, exact C Aut
python -u src/make_report.py                         # rebuilds REPORT.md, results_summary.json
# search re-run (takes ~20 min; exact worker configs in REPORT section 3 and out/launch_registry.json):
#   pwsh -NoProfile -File src/launch_sat.ps1 -MaxTime 1050
#   plus CP-SAT / extra maplesat / (fixed) XOR workers as listed in section 3
```

## 6. Files

`README.md`, `REPORT.md`, `results.jsonl` (per-model full records), `summary.json`, `results_summary.json` (includes worker table/CPSAT statuses), `out/classify_final.log`, `out/stopped.json`, `out/pids_sat.json`, `out/launch_registry.json`, `out/aut_results.jsonl`, `out/walk_cache.json`, `out/geometry.txt`, `out/tasks_aut.bin`, `out/pilot_solvers.json`, `models/*.models.jsonl` (raw 11 rows + empty logs), `logs/*.log`, `src/` (`common.py`, `sat_worker.py`, `cpsat_worker.py`, `xor_worker.py`, `launch_sat.ps1`, `classify.py`, `make_report.py`, `pilot_solvers.py`, copies of tracked `ir_aut_m2.c`/`spwalk.c`), `bin/ir_aut_m2.exe`, `bin/spwalk.exe`, `data/` (`geom.txt`, `transvections.bin` SHA256 `864964C94B0E574B616F2F30A38A2EFD46E6E2F4C83568874EBF8989300417B1`, `known1428_hex.txt`, `known10080_hex.txt`, `y0_hex.txt`).
