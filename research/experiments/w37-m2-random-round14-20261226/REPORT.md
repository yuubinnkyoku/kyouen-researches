# Round14 scratch (task-60): unseeded random multistart reaches E0 2-covers — all 62 distinct hits lie in the existing pseudo-involution Sp-orbit

**Bottom line.** Starting every task from an independent uniformly random
100-line subset of the 400 isotropic lines of W(3,7) (initial energy
`P = Σ_p (load_p−2)^2 ≈ 600`), plain tabu search and a short simulated-annealing
pilot both reached `E0` (`P=0`, all 400 point loads exactly 2) within seconds.
Four runs (192 tasks total, 16 OpenMP threads) produced **160 raw E0 visit rows
and 62 distinct valid 2-covers**. All 62 are literal non-members of
`known1428` and `repaired186`; their exact skew-common-neighbour profiles are
**H_A 44, H_B 8, Y0_type 10** (no fourth profile). Every one of the **62/62**
hit `known1428` under a positive random symplectic-transvection walk (budget
20,000,000 steps; observed hit steps **1,102–358,081**, median 72,313,
mean 98,494.1), and all **62/62 terminal masks were independently re-parsed in
Python and are literally in known1428** (57 distinct terminals). Hence all 62
are Sp-transports of the reconstructed B_pseudo-invariant family — the existing
pseudo orbit, with conjugate nontrivial stabilizer. **No new orbit, no new
profile, no asymmetric/trivial-Aut candidate, no Y0-disjoint cover.** No tracked
file was edited and no commit was made; all files are new under this
scratch directory.

## 1. Setup and independent checks

* `export_inputs.py` exports `geom.txt` from tracked `wplane.build(7)`:
  400 lines of size 8, each point on 8 lines. `validate_hits.py` rebuilds
  point-line incidence from `geom.txt` and checks every hit: 100 distinct lines
  and every one of the 400 loads exactly 2. Each hit also has induced line
  intersection graph 8-regular with 400 edges.
* `known1428_hex.txt`: copied verbatim (read-only) from tracked
  `w37-m2-hybrids-round13-20261226/among186/pseudo1428_masks.json`
  (1428 unique masks, all previously verified). `repaired186_hex.txt`: copied
  from tracked `w37-repair-e16-localsearch-round12-20261226/validated_covers.json`.
  `y0_hex.txt`: from tracked `w37-3ovoid-satcl-20261205/output/dual_q7_m2.json`.
* `transvections.bin`: 2400 symplectic transvection permutations on the 400
  lines, freshly built by `build_transvections.py` via tracked
  `orbit_search.build_orbit_tools()` (30.5 s, asserted shape 2400x400).
* `verify_membership.py` recomputes the merged summary and checks each spwalk
  terminal state against the literal known1428 set.

## 2. Methods (`randwalk.c`, gcc 15.2 `-O3 -march=native -funroll-loops -fopenmp`)

`P = Σ_p (load_p−2)^2 = 2(I−400)` where `I = Σ_p C(load_p,2)` and `Σ_p load_p = 800`.
Thus `P=0` iff `I=400` iff valid 2-cover. Every task initializes by an
independent partial Fisher–Yates shuffle of lines `0..399`, taking the first
100 as `S` and the remaining 300 as complement; **no known cover or partial
known cover is used**. RNG is xorshift64 seeded from
`seed0 + 0x9E3779B97F4A7C15*(task+1)`; task ranges are disjoint per run.

* **tabu (`run_tabu`).** Fixed-size state; full `100×300 = 30,000` swap
  neighbourhood each step. Exact O(1) delta from selected-intersection
  degrees: `ΔI = −degS[a] + degS[b] − adj(a,b)`; `degS` updated in O(112) on
  each accepted swap. Steepest non-tabu move, random tie-breaking; tabu tenure
  drawn uniformly from `[tmin,tmax]`; aspiration when a tabu move would set a
  new global-best `I`. Variant 0 puts the full tenure on both moved lines;
  variant 1 puts `ten/2` on the entering line (round13 walker style). Every
  state with `I=400` is double-checked by exact recomputation from the selected
  list, then written as a `HIT` row; search continues to collect revisits.
* **sa (`run_sa`).** Random-swap Metropolis annealing on exact `P` with
  incremental load-based `ΔP` (`Σ_{p∈a\q}(5−2load_p)+Σ_{p∈b\q}(2load_p−3)`),
  geometric schedules `T0→T1`, exponential cooling, acceptance table refreshed
  every 512 proposals. Each cycle reinitializes a fresh independent random
  subset. Records every excursion that reaches `P=0`; exact recomputation is
  enforced at hits and periodically for drift. Short pilot only, not an
  optimized annealing study.

## 3. Runs, hit rates and timings

All runs used 16 threads. `secs` is per task; OpenMP schedules tasks dynamically.
`raw HIT` counts every recorded E0 visit row (a cover can be revisited many
times); `distinct` is the deduplicated valid cover count after independent Python
validation. `minP` is the best energy reached by a task.

| run | mode / arguments | wall | tasks with ≥1 E0 hit | raw HIT rows | distinct valid covers | profiles | ov Y0 range |
|---|---|---:|---:|---:|---:|---|---|
| `pilot_tabu` | tabu; secs=4, tasks=32, tmin=8, tmax=12, variant0, seed0=140001 | 8.10 s | 2/32 (6.3%) | 4 | 3 | H_A 2, Y0_type 1 | 27–35 |
| `sweep1_tabu` | tabu; secs=12, tasks=96, tmin=8, tmax=12, variant0, seed0=140101 | 73.52 s | 36/96 (37.5%) | 59 | 48 | H_A 33, H_B 8, Y0_type 7 | 16–37 |
| `sweep2_tabu` | tabu; secs=8, tasks=32, tmin=8, tmax=12, variant1, seed0=140777 | 16.19 s | 8/32 (25.0%) | 92 | 9 | H_A 8, Y0_type 1 | 15–35 |
| `pilot_sa` | sa; secs=5, tasks=32, T0=12, T1=0.2, cycles=2, seed0=140201 | 10.20 s | 2/32 (6.3%) | 5 | 2 | Y0_type 1, H_A 1 | 17–22 |
| **total** | | **108.01 s** | **48/192 (25.0%)** | **160** | **62** | **H_A 44, H_B 8, Y0_type 10** | **15–37** |

The four distinct-cover sets are disjoint (3+48+9+2=62). Tabu overall reached
E0 in 46/160 tasks = 28.75%; the observed raw tabu rows are 155. The distinct
tabu masks are 60; SA added 2 more.

**Time/speed.** Tabu tasks that hit did so quickly: pilot task 0 first hit at
step 9,723 / 2.087 s and revisited at steps 12,083–12,109; pilot task 18 hit
at step 23,254 / 3.252 s. Across the 36 hitting sweep1 tasks, first-hit elapsed
times ranged 0.016–11.953 s (median 4.227 s); across the 8 hitting sweep2 tasks
they ranged 0.404–7.936 s (median 3.533 s). Hits occurred in tasks whose minimum
energy was 0; non-hitting
tabu tasks mostly ended at local minima minP 14–40 (per-task `minP` histograms
are in `results_summary.json`). The SA pilot first reached E0 in task 16 at
30,171,564 proposals / 1.442 s (cycle 0) and task 11 at 74,337,319 proposals /
4.046 s (cycle 1); other SA tasks typically stalled at minP 32–50. SA throughput
was roughly 13–16 M proposals per 5 s task per thread. Raw/first-hit timing is
in the TSV files.

**Distinct yield vs time.** Variant-1 sweep2 had high revisit counts (92 raw
rows → only 9 distinct covers; one small set revisited), whereas variant 0
produced 59 raw → 48 distinct in sweep1. Both reached only known-orbit covers.
Sweep2 was launched before the lead's stop request and completed; its 9 masks
are included in all totals and were membership-tested. No further runs started.

## 4. Validation, profiles, direct membership

`validate_hits.py` unpacked `mask_hex` (bit `l` = line `l`, Python
`format(mask,'0100x')` convention), verified 100 distinct lines and loads
`{2:400}` on every distinct mask, then computed the exact histogram of the
number of common neighbours over all non-adjacent pairs of the induced line
intersection graph (4,550 pairs). Known profile definitions:

* H_A `{0:2356,1:1664,2:456,3:72,4:2}`
* H_B `{0:2296,1:1744,2:476,3:32,4:2}`
* Y0_type `{0:2422,1:1592,2:416,3:104,4:16}`

Results: 62/62 valid, **0 new profiles**, **0 direct members of known1428**,
**0 members of repaired186**. All 62 have overlap with Y0 in `[15,37]`, so none
is Y0, none is disjoint from Y0, and none has overlap ≤3 or ≥99.

Per-mask evidence including first source, profile histogram, overlaps, and
direct membership flags is in `sweep1_classified.jsonl.gz`,
`sweep2_classified.jsonl.gz`, `pilot_classified.jsonl.gz`,
`pilot_sa_classified.jsonl.gz`.

## 5. Existing-orbit membership: 62/62 positive Sp-walk hits

Because a random hit is not literally in the 1428-mask list (it is a generic
Sp-image), direct set membership alone does not classify it. We therefore used
the round13 positive transport test:

`spwalk.exe transvections.bin known1428_hex.txt all_hits_hex.txt 20000000 2026122699 16 > spwalk_all_hits.tsv`

Each cover starts its own random walk on the 400 lines by applying a uniformly
random one of the 2,400 symplectic transvections per step; a hit is declared
when the current 100-line mask equals a literal known1428 member.
`spwalk` was run on all 62 distinct masks in sorted-hex order.

* **62/62 hit known1428** within the 20M-step budget; zero non-hits.
* Hit steps: min **1,102**, median **72,313**, mean **98,494.1**, max **358,081**
  (the budget was not approached; earlier 51-mask subset run with different
  per-index seeds had min 186, max 580,200).
* `verify_membership.py` independently reconstructs each terminal 100-line set
  from the printed line list and confirms **62/62 terminal masks are literally
  in known1428**; they give 57 distinct terminals.
* **Consequence.** For each hit `H` there is an element `g∈Sp(4,7)` generated by
  the walk with `g(H)=K∈known1428`; hence `H` is in the same Sp-orbit as the
  B_pseudo-invariant reconstructed covers, and its stabilizer is a conjugate of
  a known member's nontrivial stabilizer. All 62 are existing pseudo-orbit
  members, not new/asymmetric. This is positive membership evidence, not a
  no-hit argument.
* Independent consistency: the lead parsed the first 51 distinct tabu hits
  (pilot + sweep1) with the same profiles and 51/51 positive spwalk; root's
  independent NetworkX check on the first hit found graph Aut order ≥4
  (nontrivial), consistent with existing orbit.

No walk-resistant or trivial-Aut candidate arose, so no exact automorphism
search was needed or run for these masks. No candidate was flagged to lead.

## 6. Interpretation and honest limits

* **Surprising positive methodology result:** unseeded random 100-line starts
  are not stuck at P≈40–50 local minima; tabu search with tenure 8–12 reaches
  the zero-energy pseudo-orbit covers reliably within a few seconds on one core
  (task-level hit rate 28.75% for tabu under these budgets). Reaching E0 is
  therefore much easier than expected from random starts, yet every basin
  reached here belongs to the same known Sp-orbit.
* **Not evidence of uniqueness of the orbit.** These are bounded heuristic
  samples: 192 tasks, 160 raw visits, 62 distinct masks. A rare new orbit with
  small basin could be missed. No claim is made that no other 2-cover orbit
  exists; only that every observed hit is valid and positively identified as an
  existing pseudo-orbit member.
* SA was only a 32-task, 5 s × 2-cycle pilot at one schedule; higher budgets or
  parallel tempering were not tested. Tabu tenant range/aspiration variants were
  lightly tested. Sweep2's 9 distinct covers came from variant 1; its raw visit
  count is inflated by revisits, and it should not be compared as independent
  efficiency evidence without noting this.
* No tracked edits/commits. All scripts/results are new under
  `scratch/m2-random-round14/` (well under 150 MB).

## 7. Files

* Code: `export_inputs.py`, `randwalk.c`, `validate_hits.py`,
  `build_transvections.py`, `verify_membership.py`, `summarize_runs.py`;
  compiled `randwalk.exe`, `spwalk.exe` (source copied from tracked round13
  into this scratch dir).
* Inputs: `geom.txt`, `known1428_hex.txt`, `repaired186_hex.txt`, `y0_hex.txt`,
  `known1428_source.json`, `transvections.bin`, `transvections_2400x400.npy`.
* Raw outputs/logs: `pilot_tabu.tsv/.err`, `sweep1_tabu.tsv/.err`,
  `sweep2_tabu.tsv/.err`, `pilot_sa.tsv/.err`, `build_transvections.log`,
  `sweep2_validate.log`, `spwalk_novel_all.tsv/.err` (first 51-mask subset),
  `spwalk_all_hits.tsv/.err` (final 62 masks).
* Classified evidence: `pilot_classified.jsonl.gz`,
  `sweep1_classified.jsonl.gz`, `sweep2_classified.jsonl.gz`,
  `pilot_sa_classified.jsonl.gz`, `all_hits_hex.txt`, `all_hits_raw.tsv`.
* Summary: `results_summary.json` (machine-readable totals, run metadata,
  per-task minP distributions, per-mask membership rows).
