# Round13 scratch: E0 random walk / SA from repaired186 (task-58)

**Bottom line.** A new C walker explored the E0 (= valid 2-cover) states reached
by tabu and simulated-annealing walks over all 400 lines, starting from the 186
repaired covers. It produced **233 distinct valid 2-covers**: 99 are repaired186
seeds, **134 are outside `repaired186 ∪ known1428`** — profiles **H_A 89,
H_B 25, Y0_type 20** — and **all 134/134 are existing pseudo-orbit members**:
every one hit reconstructed known1428 under a random symplectic-transvection
walk within **524,387 steps**, and every terminal mask was verified to lie in
known1428. No walk-resistant candidate, no trivial-stabilizer candidate, no
new profile, no Y0-disjoint cover, and no new orbit were found. No tracked file
was edited; no commit was made; only new files in this scratch directory.

## 1. Inputs and independent checks

* `geom.txt` built by copied `export_data.py` from tracked `wplane.build(7)`:
  400 lines of size 8; each point on 8 lines; 11,200 intersecting pairs; max
  intersection 1.
* `validated_covers.json` copied read-only from tracked round12: 186 distinct
  masks. All 186 were re-verified here: 100 lines, every one of 400 point loads
  exactly 2, no duplicates; 0 are literal members of known1428.
* `known1428` reconstructed in scratch by copied `reconstruct_known1428.py`:
  1428 unique masks, all independently re-verified valid 2-covers (H_A 586,
  H_B 428, Y0_type 414).
* `transvections_2400x400.npy` / `.bin` built by copied
  `build_transvections.py` via tracked `orbit_search.build_orbit_tools()`.
* `y0.json`: Y0 mask from tracked `w37-3ovoid-satcl-20261205/output/dual_q7_m2.json`.

## 2. Walker

`walker.c` (gcc 15.2, `-O3 -march=native -funroll-loops -fopenmp`) keeps a
fixed 100-line subset of the 400 lines. Let `I(S)=Σ_p C(load_p,2)`; then
`P=Σ_p(load_p−2)² = 2(I−400)`, so `P=0` (or `I=400`) iff valid 2-cover. Each
swap a→b has exact `ΔI=−degS[a]+degS[b]−[a∼b]`; `degS`, loads, `I`, `P` are
updated incrementally. At an E0 cover every single swap raises `P` by 14 or 16
(strict local minimum), so plain descent cannot move along E0 states; the
walker deliberately leaves E0 and records every return.

* **tabu mode.** Full-neighbourhood least-uphill non-tabu swap walk; starts at
  a repaired cover and records *every* revisit to I=400 (not just first/best).
  Tenure base tested 4,6,8,10,12,16,24,32,48 on a 16-seed pilot; low tenures
  cycle on a small set, tenure 8–10 gave the most distinct E0 states. Also an
  ILS variant restarts periodically from the last E0 with a random kick
  (`reset_after<0`, kick 4/8/12, reset periods 100/500/2000); it raised visit
  counts but mostly re-visited the same small set. Every hit is rechecked in C
  (`exact_P_from_sel`, load check) before writing.
* **sa mode.** Random-swap simulated annealing on exact `P`, incremental
  load-based ΔP, temperature cycles T0→T1 with reheating/restarts. Several
  6–8 s pilots (T0 6–20, T1 0.3–0.5, cycles 8–64, kick 0/4/8) gave only a few
  E0 hits; tabu was much more productive.

Every emitted 100-hex mask (bit `l` = line `l`, `format(mask,'0100x')`) is
re-parsed and independently validated in Python by `classify_hits.py`:
100 distinct lines, all 400 loads exactly 2.

## 3. Runs and distinct hits

| run | seeds | tasks/config | wall | raw HIT visits | role |
|---|---:|---|---:|---:|---|
| `sweep186_tabu8_hits.tsv` | 186 | tenure8, 6 s/task, 1 restart, 16 threads | 72.1 s | 348 | main broad sweep |
| pilot tabu tenures 4/6/8/12/16/24/32/48 | 16 | each tenure, 6–8 s/task | ~6–8 s each | 7495/836/32/1/0/0/0/0 | tenure tuning |
| pilot SA schedules | 16 | 7 useful schedules, 6–8 s/task | ~6–8 s each | 0–5 each | negative/low-yield annealing tune |
| pilot ILS reset variants | 16 | 7 configs, 6 s/task | ~6 s each | 939–10085 | cycling/restart tune |

Combined dedup (`classify_hits.py`, `hits_classified.jsonl.gz`):

| set | distinct valid 2-covers | H_A | H_B | Y0_type | direct known1428 |
|---|---:|---:|---:|---:|---:|
| all walker hits | **233** | 158 | 43 | 32 | 0 |
| already in repaired186 | 99 | 69 | 18 | 12 | 0 |
| **novel outside repaired186 ∪ known1428** | **134** | **89** | **25** | **20** | 0 |

Counts are consistent by subtraction: 158−69=89, 43−18=25, 32−12=20.
`direct known1428 = 0` for all 233. The main sweep alone supplied 348 visits;
after merging all pilots its unique contribution is included in the totals.
No mask had a profile histogram outside the three known ones.

For the 134 novel masks:

| profile | n | overlap_Y0 range | max overlap repaired186 range | max overlap known1428 range | Sp hit-step range |
|---|---:|---|---|---|---|
| H_A | 89 | 13..36 | 37..76 | 38..55 | 691..524,387 |
| H_B | 25 | 12..35 | 37..51 | 38..53 | 5,578..125,583 |
| Y0_type | 20 | 14..36 | 39..76 | 40..55 | 1,909..164,407 |

No novel mask is disjoint from Y0 (minimum overlap_Y0 = 12) and none is Y0
itself; none has overlap_Y0 ≤ 3. All novel masks differ from repaired seeds
(max overlap with repaired186 ≤ 76, i.e. at least 24 lines changed).

## 4. Orbit classification: all novel masks are existing orbit

`spwalk.c` (copied from round12, compiled fresh) does a random walk on the 400
lines by uniformly choosing one of the 2400 symplectic transvections each step
and testing exact membership of the 100-line mask in the known1428 hash table.
Detector negative controls were the round12 control: 12 random non-cover sets
× 2,000,000 steps → 0 hits. Here we additionally re-verified every walk
terminal state in Python: a hit terminal mask, reconstructed from the 100 lines
printed by `spwalk`, is a literal member of known1428.

* Input `novel_all_hex.txt`: the 134 novel masks.
* Command: `spwalk.exe transvections.bin known1428_hex.txt novel_all_hex.txt
  20000000 2026122678 16` → `spwalk_novel_all.tsv`, wall 0.474 s.
* **134/134 hit known1428** within 20,000,000-step budget.
* Hit steps: min **691**, p10 **9,036**, median **61,591**, p90 **219,600**,
  max **524,387**, mean **95,748.6**.
* All **134/134 terminal masks** are in known1428; they are 125 distinct known
  masks (several novel covers transport to the same known cover).
* An earlier pilot-only subset of 67 novel masks was also walked separately for
  20M steps (`spwalk_novel_pilot_all.tsv`); 67/67 hit, max 470,750 steps, and
  those 67 are included in the 134.

**Consequence.** If `g(H)=K∈known1428`, then H lies in the same Sp-orbit as K,
the pseudo-involution family reconstructed from fixed `B_pseudo`. Its stabilizer
is a conjugate of that of K and is nontrivial. Hence all 134 are existing-orbit
2-covers, none is asymmetric/trivial-Aut, and no candidate was walk-resistant,
so no exact automorphism computation was needed for a new candidate. This is
positive membership evidence for 134/134, not a no-hit argument.

Examples of novel masks and their positive hits (`novel134_evidence.jsonl.gz`
has all 134 with `mask_hex`, profile, overlaps, hit step, terminal mask):

| profile | mask_hex | ovY0 | hit step |
|---|---|---:|---:|
| H_A | `2288620880e0608415003184214218410a109801c210512010a290c08490841489011115011030a12460203051284a180930` | 27 | 691 |
| Y0_type | `40181b080246400614620446200c424500a0c0a12818052114088318082609090251024814089184816048451282224644a0` | 27 | 1,909 |
| H_A | `834013004304836100c010d20350802441242612088208941480c4038140c30190019082289098044260144448a290521448` | 23 | 524,387 |

No mask was left without a positive known1428 hit; therefore 0 candidates were
flagged to the lead as walk-resistant/trivial-Aut.

## 5. Trades / overlap structure (screening only)

`analyze_trades.py` (`overlap_stats.json`, `trades_summary.json`,
`trades_unique.jsonl.gz`) computed all pairwise differences:

* repaired186 pairs: C(186,2)=17,205; overlaps 7..54 (diff side a=46..93).
  **Every pair's difference is a single connected incidence component**
  (`components/pair hist {1:17205}`), confirming the lead's independent check.
* repaired186 × known1428: 265,608 pairs; overlaps 5..56 (a=44..95); every
  difference is a single connected component. Max overlap only 56 (example
  repaired seed index80 with known index847).
* known1428 × known1428: overlaps 3..76 (e.g. a=24 pairs at overlap76).
* All diffs balanced per point; 282,813 unique large trades stored (min side
  a=44). Consistent with the lead's conclusion that repaired-reservoir
  differences are large connected trades with low applicability elsewhere;
  they were **not** BFS-applied, per lead's timebox guidance.

## 6. Honest limits

* The walker results are bounded heuristic samples of the E0 reachable set,
  not an exhaustive census; no claim is made that other 2-cover orbits do not
  exist. What is proven here is that every one of the 233 distinct hit masks
  is valid, and every one of the 134 novel masks is in the existing Sp orbit
  via a positive hit whose terminal state is literally in known1428.
* SA schedules tested had low E0 yield; no optimized long annealing was run.
  The broad tabu sweep was 186 tasks × 6 s; ILS variants only piloted on 16
  seeds. Low-tenure tabu trajectories often cycle within a small set of E0
  states, which limited unique-mask yield relative to total visits.
* Only 233 unique masks (134 novel) were generated; this is smaller than the
  round12 finding of186 seed covers, and no asymmetric/new-orbit 2-cover was
  observed. The E0 basins reached from repaired186 appear confined to the
  known pseudo-involution orbit.
* No tracked files changed, no commits. Scratch total ≈30 MB, no large junk
  intermediates beyond the 21 MB compressed raw trade list.

## 7. Files

* Code: `export_data.py`, `build_transvections.py`, `reconstruct_known1428.py`,
  `walker.c`, `spwalk.c`, `classify_hits.py`, `analyze_trades.py`.
* Inputs derived: `geom.txt`, `y0.json`, `candidates_E16.json`,
  `validated_covers.json`, `pseudo1428_masks.json`,
  `transvections_2400x400.npy`, `transvections.bin`, `seeds_repaired.txt`,
  `seeds_known.txt`, `known1428_hex.txt`, `repaired186_hex.txt`.
* Raw hits: `sweep186_tabu8_hits.tsv`, `pilot_*_hits.tsv` (and
  `pilot_tabu_ten16/24/32/48_hits.tsv` empty, `pilot_sa2_..._k8_hits.tsv`
  empty), logs `*.log`.
* Classified: `hits_classified.jsonl.gz` (233 records), `classify_all.log`.
* Walk: `novel_all_hex.txt`, `spwalk_novel_all.tsv/.err`,
  `spwalk_novel_pilot_all.tsv/.err`, `novel134_evidence.jsonl.gz`.
* Trades screening: `overlap_stats.json`, `trades_summary.json`,
  `trades_unique.jsonl.gz`, `analyze_trades.log`.
* Summary: `results_summary.json`.
