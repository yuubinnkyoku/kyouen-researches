# Round41 multi-seed shared-orbit-blocking portfolio over the full 286 H-orbit known census (task-196)

## 0. Status (honest, bounded)

- **Bounded negative: 0 new orbits, 0 SAT models, 0 UNSAT, 0 duplicates/alerts/anomalies.** All 14 workers loaded and ran until the 07:34:20 JST stop. Wall **1651.4 s** (stop window 1646.4 s; manager 07:06:53.63 -> finalize 07:34:25.60 JST).
- Pivot per lead message: preblock **all 286 generated H-orbits = 37,296 raw anchored completions** (not only91). No model outside this census was found; **no UNSAT proof** was reached, so completeness of286 is NOT claimed by this portfolio run. It supplies bounded negative evidence across diverse seeds/configs/phases.
- Control: known91 **91/91 H-orbits, 12,708/12,708 raw members** occur inside generated286; 3 round40 c4sat reps are label O6 and c4canon rep label O1, consistent. A direct classifier control on all286 canonical reps gave **286/286 positive O1..O6 hits, 0 MISS, 0 label/hex mismatches** (labels O1=29,O2=29,O3=23,O4=91,O5=23,O6=91; hit steps36..88,998; wall3.708s). A separate known1428 literal-walk control gave **286/286 positive hits, 0 MISS, hit steps598..601,619, 0 label mismatches after aligning spwalk OpenMP stdout rows by explicit ci** (see anomaly note below).
- No outside/miss exists to report from workers; classifier pending queue never became nonempty. No commits/tracked edits; all writes under `scratch/orbit-portfolio-round41/` (<100MB).

## 1. Independent validation of the286 census and shared registry (`build_known.py`)
- Rebuilt tracked known91 from round38 `base_out.tsv` (118 raw ->87 H-orbits,12,132 raw) + round40 `run_cad195_y0_pre_orbits.tsv`3 reps (O6) + tracked c4canon rep (O1): **91 orbits, 12,708 raw**, size hist144:86,72:4,36:1; all members geometry-validated (anchored,100 distinct lines, all400 points load2).
- Expanded each of lead `scratch/known-anchor-gen-round41/generated_orbits.tsv`286 reps under tracked `Hcand_144x372.u16`; validated **all 37,296 members** independently as anchored 2-covers. Exact partition: union of286 H-orbits == `generated_raw_masks.tsv` set (37,296; no overlaps/extras/missing). Every rep equals its orbit H-min; every weight/stab matches (144:238,72:36,36:12; stab1:238,2:36,4:12); raw label counts O1=3708,O2=3708,O3=2628,O4=12312,O5=2628,O6=12312; all37,296 member labels agree; orbit counts O1=29,O2=29,O3=23,O4=91,O5=23,O6=91.
- Known91 keys all present in generated286 (91/91; raw overlap12,708); generated adds195 known H-orbits beyond known91. `known91_map_to_generated286.tsv` records mapping.
- Shared preload: `known_orbits.tsv`286 rows, `known_members.tsv`37,296 hex members, initial `registry.tsv`286 known rows (`preloaded-286`). Each worker adds the20,712-clause tracked residual CNF (SHA `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`) plus **37,296 member blocking clauses** `[-v for v in member]`; a fine-grid known-orbit block forbids exactly one 96-variable cardinality model.

## 2. Portfolio design, configs and per-worker outcomes
- Manager `manager.py` launched14 independent OS processes `worker.py`, each directly using pysat `Cadical195(use_timer=True)` incremental CaDiCaL1.9.5. No shared solver state/learnt clauses. Each loads all286 preblock blocks, sets phase hints, calls `.configure(config)` before clauses, adds clauses, then solves.
- Unbounded workers call `solve()` once and remain in that call until SAT/UNSAT or termination (no mid-solve interrupt is supported by pysat CaDiCaL195). Chunked workers call `conf_budget(budget)` + `solve_limited()` repeatedly; on `None` (UNKNOWN chunk) they emit checkpoint, **poll shared registry under lock, add any newly published orbit blocks**, and continue with retained learnt clauses. `conf_conflicts` are CaDiCaL reported cumulative conflicts; chunk budgets are per-call limits.
- Shared registry `registry.tsv` append+`O_EXCL` lock; each found model would be fully validated then `NEW_ORBIT_REGISTERED` only if key unseen (re-read under lock), else duplicate skip/block logged. `classifier.py` polls PENDING rows and would immediately run both tracked walks; any MISS/mismatch/error appended to `classify/alerts.log` and printed by manager. None occurred.

| worker | mode | conflict budget/chunk | phases (p if random) | config | setup s | UNKNOWN chunks | max conflicts reported | max decisions reported | SAT | UNSAT | new | dup | last event (elapsed s) |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| w01 | unbounded | - | y0 | `{"seed": 0}` | 6.165 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PHASES_SET (14.0) |
| w02 | unbounded | - | random(p=0.200) | `{"seed": 3}` | 6.454 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PHASES_SET (14.4) |
| w03 | unbounded | - | random(p=0.350) | `{"seed": 7, "shuffle": 1}` | 9.472 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PHASES_SET (16.9) |
| w04 | unbounded | - | inverse_y0 | `{"polarity": -1, "seed": 11}` | 4.944 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PHASES_SET (10.8) |
| w05 | unbounded | - | random_sign | `{"phase": 0, "seed": 23}` | 7.488 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PHASES_SET (15.6) |
| w06 | unbounded | - | random(p=0.100) | `{"forcephase": 1, "phase": 0, "seed": 101}` | 8.158 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PHASES_SET (16.3) |
| w07 | chunked | 30000 | y0 | `{"seed": 17}` | 5.426 | 64 | 1920050 | 2533760 | 0 | 0 | 0 | 0 | CHUNK_UNKNOWN (1644.1) |
| w08 | chunked | 100000 | random(p=0.258) | `{"seed": 29, "shuffle": 1}` | 5.313 | 25 | 2500027 | 3179792 | 0 | 0 | 0 | 0 | CHUNK_UNKNOWN (1625.7) |
| w09 | chunked | 120000 | inverse_y0 | `{"phase": 0, "polarity": 1, "seed": 43}` | 7.207 | 22 | 2640014 | 2983776 | 0 | 0 | 0 | 0 | CHUNK_UNKNOWN (1590.9) |
| w10 | chunked | 150000 | random(p=0.100) | `{"forcephase": 1, "seed": 59, "walk": 0}` | 5.593 | 13 | 1950006 | 3498390 | 0 | 0 | 0 | 0 | CHUNK_UNKNOWN (1620.8) |
| w11 | chunked | 180000 | random_sign | `{"seed": 71, "warm": 1}` | 5.9 | 14 | 2520008 | 2850379 | 0 | 0 | 0 | 0 | CHUNK_UNKNOWN (1531.4) |
| w12 | chunked | 200000 | random(p=0.500) | `{"seed": 89, "walk": 1}` | 8.74 | 13 | 2600007 | 2945265 | 0 | 0 | 0 | 0 | CHUNK_UNKNOWN (1639.5) |
| w13 | chunked | 250000 | y0 | `{"phase": 0, "seed": 131}` | 10.578 | 8 | 2000005 | 2370972 | 0 | 0 | 0 | 0 | CHUNK_UNKNOWN (1494.7) |
| w14 | chunked | 300000 | random(p=0.300) | `{"seed": 173, "shuffle": 1}` | 8.172 | 8 | 2400007 | 2856181 | 0 | 0 | 0 | 0 | CHUNK_UNKNOWN (1500.5) |

- All14 workers reported LOADED (20,712 CNF clauses +37,296 known blocks; setup ~10-17s wall under launch/CPU contention). No SAT model, no UNSAT, no worker fatal, no blocked-orbit re-found anomaly.
- **Chunked work (complete reported chunks, conservative lower bounds on work done): 167 UNKNOWN chunks; sum of per-worker max cumulative conflicts = 18530124 (~18.53M); sum max decisions = 23218515 (~23.22M).** Per-worker max conflicts is its last completed chunk; a further chunk may have been in flight at kill. Unbounded6 workers stayed inside their first `solve()` for the whole ~1643s window and expose no mid-call conflict count, so their work is not included in the conflicts total.
- Six chunked workers also had a further chunk in progress at stop; totals above exclude it. No wall-clock timeout inside solver returns; termination was manager kill at hard stop (final_returncode1 on Windows). Classifier exited cleanly0.

## 3. Rates and accounting
- Observed: **new orbits %d**, **new raw outside known census %d**, duplicates0. Accounted raw = preblocked37,296 + new0 = **37,296** across **286 H-orbits**; this is input accounting, not a discovered count.
- Observed new-orbit rate **0.0000/s wall**; outside raw rate **0.0000/s wall**; accounted raw incl preblocked 22.6/s. Per-worker new orbit mean0. Over chunked completed work, conflicts rate aggregate k = 11221/s wall (conservative; ignores unbounded workers).
- Since no SAT/UNSAT was returned, the absence of outside-known models is only bounded to this ~27.4min wall / ~18.53M reported chunked conflicts / 14 configs. It is not an exhaustive proof; UNSAT remains open. The complete generated286 census itself is supplied/independently expanded by lead; this run did not prove completeness.

## 4. Classification controls and honest anomaly note
- Both tracked classifiers are compiled from tracked C sources into `bin/` (OpenMP). Direct `classify_walk.c` uses tracked `targets10080_labeled.txt`; spwalk uses tracked round19 `spwalk.c`, `transvections.bin`, `known1428_hex.txt` (1428 seeds, all present in targets map; label distribution O1=192,O2=222,O3=220,O4=258,O5=208,O6=328).
- Direct control all286 canonical reps:286 hits,0 misses,0 mismatches; labels match generated exactly. Known1428 control all286:286 hits,0 misses; terminal label counts match generated exactly after correct row alignment. **Why an uncorrected batch control initially showed10 terminal-label nibble mismatches: `spwalk.c` prints from an OpenMP `critical` section in nondeterministic completion order, so stdout row order != input ci order. Aligning by explicit ci removes all10. For classification of a new representative the classifier runs one cover per call (ci=0), so this batch-only ordering artifact cannot affect it; recorded rows in `classify/` preserve explicit indices.**
- No new reps existed, so new-orbit classification table is empty (`classification.tsv` header only; alerts none). Classifier evidence for direct/spwalk parameters/controls in `control_known286_direct.json`, `control_known286_spwalk.json`, `classify/control_*`.

## 5. Artifacts and SHA-256 (all under `scratch/orbit-portfolio-round41/`, new/gitignored)
- `registry.tsv`: `06084a02f9487073111bb8a80477b7b9317b8d1106d3b82f40e561ef309d005d`
- `registry_final.tsv`: `6921d27c920b9441ff5ffa6e9e433170796f12512bf81d810c1925ece43d7f20`
- `timeline.tsv`: `6d63bc85c909595b055f6b08ec3de78cba6742fe814d48757fa510172b358f06`
- `classification.tsv`: `None`
- `known_orbits.tsv`: `0e2af85c0d0e341836913a1e1849bc426c36a900a9b479540474e77e4c105042`
- `known_members.tsv`: `308b387151023997836c6644f03752fa6afdd2bc9b93b80e53422abcb8a979ab`
- `known_summary.json`: `d074d5e4ef811e4b70c6d7e218f95b7616b816cd0c45544a48e5a9435763b661`
- `tracked_CNF`: `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`
- `tracked_Hcand`: `7007e12d717fcbf9b80de487be440e0069190315c07ae8f18076a45b8012fb02`
- `classify_walk.exe`: `149e4e021a69333f72d907cdffbad20488efdcc4013a3036fce6fa07b91e2ea0`
- `spwalk.exe`: `44d7d4fbc65063c343fefb951784b49011e18eff4daf2621cfc543f7eeced0e2`
- Control `control_known286_direct.json` / `control_known286_spwalk.json` saved; `known_summary.json` registry known SHA; `summary.json` compact all-worker metrics; `timeline.tsv` empty (header); `registry_final.tsv`286 known rows + classification cols; `run/manager.log`, `run/events_w*.jsonl`, `run/w*.stdout.log`; source `common.py build_known.py worker.py classifier.py manager.py finalize.py`.
- Sizes: all scratch files small (tens of MB), well below800MB. No tracked files modified by this worker; no commits.
