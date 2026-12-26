# Round 6: diverse-basin local search for W(3,7) 2-covers (task-21)

All work is new scratch under `scratch/new2covers-round6/`; no tracked file was edited,
no commit/push was made. Timebox: 2026-12-26 ~13:56-14:22 JST.

## Headline (honest scope)

* **No fourth profile, no proven new orbit, no asymmetric certificate and no disjoint
  2-cover was found.** Every verified candidate has one of the three known exact
  nonadjacent-common-neighbour histograms `H_A`, `H_B`, `Y0_type`.
* **60 distinct newly generated, independently verified 2-covers** were saved as JSON
  certificates, plus 5 records that are exact re-finds of known covers (Y0 itself and
  four round-5 certificates) which are **not** counted as new. All 60 new certificates
  have 100 distinct isotropic lines and every one of the 400 points has load exactly 2.
* New profile counts among the **60 distinct new certificates**:
  **H_A 41, H_B 9, Y0-type 10** (total 60). Together with the exact re-finds, the
  records are H_A 42, H_B 12, Y0-type 11 (total 65 records).
* **Main positive by products: many low-Y0-overlap witnesses and a new basin for
  Y0-type covers.**
  - Warm tabu started from random 100-line halves of known 200-line m4 covers found
    H_A/H_B **and Y0-type** covers; round 5's general tabu found only H_A/H_B.
  - Random-start penalised tabu `J = I + lambda |S intersect Y0|` found valid covers
    with much lower Y0 overlap than the warm penalty runs of round 5: minimum
    **overlap Y0 = 2** for both an H_B cover and a Y0-type cover, and **overlap 3**
    for H_A covers. These are explicit witnesses for root's orbit/repair work.
* Lead/root reported that the earlier overlap-3 Y0-type witness (`y0_lam2_r3_bestJ`,
  sha `433bed5e...`) and overlap-4 H_A witness (`y0_lam4_r2_bestJ`, sha `fdaac8f9...`)
  are `Sp` transports of covers in the known 1428 fixed-pseudo family. Root also
  produced external orbit certificates for both overlap-2 witnesses in
  `research/experiments/w37-orbit-local2cover-20261226/output/`
  (`round6_HB_ov2_in_pseudo_orbit.json` iter 832 seed 31337;
  `round6_Y0type_ov2_in_pseudo_orbit.json` iter 37716 seed 31337). This worker checked
  read-only that both files' `original_lines` equal our two `lam5_*_bestJ` witnesses
  exactly, their histograms and overlapY0=2 match, and each gives 100 distinct
  `image_in_known1428_lines`. Orbit classification is root's work, not independently
  recomputed here. **All reported low-overlap witnesses are therefore known-profile and
  root-certified transports of the known 1428 pseudo family, not new orbits.**

## Exact profile definitions

For the induced line-intersection graph on the 100 selected lines (8-regular, 400 edges),
histogram over the 4550 nonadjacent pairs of their number of common neighbours in S:

* `H_A` = `{0:2356, 1:1664, 2:456, 3:72, 4:2}`
* `H_B` = `{0:2296, 1:1744, 2:476, 3:32, 4:2}`
* `Y0_type` = `{0:2422, 1:1592, 2:416, 3:104, 4:16}`

The adjacent-pair histogram is `{0:400}` for every cover. Any histogram outside these
three would prove a non-isomorphic orbit; none occurred. Matching one of the three is
**not** evidence of a new orbit, and no automorphism/stabilizer computation was done in
this round. `validate.py` imports `wplane.build(7)` from tracked source and recomputes
loads and both histograms independently of the C search.

## Low-overlap witnesses (all known profiles; not new orbits by profile alone)

Sorted by `overlap_Y0` among the 60 distinct new certificates. Full sorted-line arrays
are in `candidates_round6/<candidate_id>.json`; raw lists under `results/`.

| ov Y0 | profile | candidate_id / raw file | SHA-256 of sorted CSV |
|---:|---|---|---|
| 2 | H_B | `lam5_r1_ten12_bestJ` (`results/E8_wpen_more/lam5_r1_ten12_bestJ.txt`) | `3eb8af6ad63380cc8d3e395053057773367fb7c34798977064af4cfa53753b1b` |
| 2 | Y0_type | `lam5_r7_ten12_bestJ` (`results/E8_wpen_more/lam5_r7_ten12_bestJ.txt`) | `699f3daf5e7295bf5111cd71af11243f7fc7b544d052208e8b8d6f2cc704c8ba` |
| 3 | H_A | `lam2_r4_ten12_bestJ` | `2a01babd84ed16b49dde1f0a0c990bac48a1ea2714ea36ccb863bad0da49becf` |
| 3 | H_A | `lam4_r4_ten12_bestJ` | `91f9d078944a530b7b1075c2c365c1dbca6ee2388a62b167e86d3420065afaa9` |
| 3 | H_A | `lam2_r8_ten16_bestJ` | `a48c7b2c686f0078d0d8204ce553116b2f315fd614de0c8df5b79573a49337ec` |
| 3 | Y0_type | `y0_lam2_r3_bestJ` | `433bed5e8bc711ad005bbdca3775d2574da10ff7aec21a4bc002ffd53639751f` |
| 4 | H_A | `y0_lam4_r2_bestJ` | `fdaac8f931b3a56e0dab9869814e11430e22925a4309289492c83389be9ecd6a` |
| 4 | Y0_type | `lam2_r1_ten12_bestJ` | `fe2509f0a30c86ca76f0bcac607ff14b736af3bf2e407879c84f404c3be81816` |
| 5 | H_A | `lam2_r6_ten8_bestJ` | `19a33a78f5ceb5bee9c4a5bc7353492ff0a335a6db06089023937f2b9502466c` |
| 5 | H_A | `lam3_r3_ten8_bestJ` | `b3850fca904c1141b2f52c909fdd41ea7814dd7d35f0a07a1a0c49434a705fa4` |
| 5 | Y0_type | `lam4_r3_ten8_valid_w5_it122293` | `de546f9a3b852a1518ffdfa35d463d6f609750e60ac7f822c56b6681e6e25353` |
| 7 | Y0_type | `lam2_r3_ten8_bestJ` | `118cb7ba71b526dff74b441e49bc52b1b698b55fb60c98e1e9f71b2f250db06b` |

Per-profile Y0 overlap over the 60 distinct new certificates:

| profile | n | min ovY0 | max ovY0 |
|---|---:|---:|---:|
| Y0_type | 10 | 2 | 34 |
| H_A | 41 | 3 | 35 |
| H_B | 9 | 2 | 34 |

No overlap-0 or overlap-1 valid cover was found. These remain bounded-search observations.
Root checked the two overlap-2 certificates as belonging to the known pseudo family (see
above); the remaining new certificates were not individually orbit-classified by this
worker.

## What was tried (new code `ls6.c`)

`ls.c` from the tracked round-5 experiment was copied read-only into scratch and extended;
the original tracked source was never modified. New/changed facilities:

* robust comment-aware list parsing for `--init`, `--exclude`, `--weights`, `--y0file`;
* `--mode wpen`: tabu on general linear weight penalty
  `J(S) = I(S) + lambda * sum_{v in S} w_v`, with the round-5 `pen` Y0 case as weights
  `1_{Y0}`; logs every valid record-low weighted-overlap state;
* `--mode itabu`: iterated tabu, adaptive tenure after stagnation, kicks from the
  incumbent, warm start allowed;
* candidate directories are created by the batch runner (the first E2 launch lost its
  raw outputs because the runner did not create prefix directories; fixed, E2 rerun,
  only saved rerun certificates are counted).

Search energy remains `I(S)` = number of intersecting selected line pairs; `I=400` iff
the subset is a 2-cover. Every `FOUND`/`VALID` raw state was checked by `validate.py`.

## Experiment table

Wall times approximate on shared 16-logical-CPU Windows host, 12 worker processes per
batch unless noted. "hits" = valid 2-covers; "distinct new" excludes exact re-finds of
Y0 / the 14 round-5 certificates already in our reference set.

| ID | design | runs x budget | valid hits | distinct new / outcome |
|---|---|---|---:|---|
| E1 | restricted tabu **inside a sampled m4 cover**: forbid the other 200 lines, warm start from best-of-6 random 100-line half; 16 p5,4 p3_00,4 p3_01 m4 covers | 24 x 12 s | 0 | no balanced bisection; final best I 424-438 (min 424) |
| E2 | unrestricted warm full-neighbourhood tabu from random 100-line halves of m4 covers (p5/p3_00/p3_01/B_pseudo/C_outer) | 32 x 18 s | 6 | 6: H_A 4, Y0-type 2 |
| E3a | iterated tabu from m4 halves, kick 4/8/14, tenure 8/12 | 24 x 18 s | 5 | 5: H_A 3, H_B 1, Y0-type 1 |
| E3b | itabu from Y0 perturbed by k=2..30 random swaps | 24 x 20 s | 24 | **0 new**: all returned exact Y0 in <=25 iterations (sha b2b21b21...); strong local attraction |
| E3c | itabu from perturbed round-5 covers k=3/6/10 | 15 x 15 s | 15 | **0 new**: all returned exact originals. Config-name collision (`name[:16]`) meant only 4 distinct originals were actually seeded; all 15 raws map to those four; original general2_tabu_s3000 was not actually tested |
| E4y0 | random-start `wpen`, weights `1_{Y0}`, lambda 1/2/4/8 | 16 x 22 s | 8 distinct valid states | 8: H_A 6, H_B 1, Y0-type 1; min overlaps 3,4,6,6,9,10,10,13; lambda 8: 0 hits |
| E4target | random-start `wpen`, weights `1_R` for one known round-5 cover R, lambda1/2/4/8 | 32 x 16 s | 5 | 5: H_A 3, H_B 2. Weighted overlaps with R: 8(H_A vs H_B R), 9(H_B vs H_A R), 5(H_B vs H_A R), 6(H_A vs H_A R), 9(H_A vs H_A R). No overlap 0 |
| E4freq | random-start `wpen`, weights = frequency over all 14 round-5 covers, lambda1/2/3 | 9 x 22 s | 0 | no valid cover |
| E5 | unrestricted tabu in random restricted pools of 300 lines (forbid random 100), tenure 8/12/20 | 28 x 20 s | 0 | best I per run 422-435 |
| E5b | tabu with each of 8 known round-5 covers' 100 lines forbidden (pool 300, target overlap 0 with that R) | 16 x 20 s | 0 | best I 407-424; 2 runs reached I=407 (forbidding general_tabu_s2000 or probe_ils_0_best) but not covers |
| E6 | more warm tabu from random m4 halves, tenure 6/8/10/12/16/20/30, restart 30000/50000/120000/300000 | 56 x 20 s | 20 | 20: H_A 14, H_B 4, Y0-type 2 |
| E7 | **Y0 line-replacement repair**: drop t random Y0 lines, replace by random outside lines, forbid the dropped Y0 lines, warm tabu; t=1..36 | 28 x 18 s | 5 | 5 all H_A, ovY0 17,27,27,26,13. Hits only at t=4 (2), t=6 (1), t=8 (1), t=30 (1); no t=1,2,3,5,10,12,16,20,24,36 hits. No Y0-type from repairing Y0 this way |
| E8 | longer/more random-start `wpen` on Y0, lambda 2/3/4/5, tenure 8/12/16, restart 30000/80000 | 36 x 25 s | 11 distinct valid states | 11: H_A 6, H_B 1, Y0-type 4; includes the two ovY0=2 witnesses above |

Totals over E2,E3a,E4y0,E4target,E6,E7,E8: **60 distinct new certificates**
(H_A 41, H_B 9, Y0-type 10). E1/E3b/E3c/E4freq/E5/E5b produced no new certificate.

Attribution of the 60 distinct new certificates:

| batch | H_A | H_B | Y0_type | total |
|---|---:|---:|---:|---:|
| E2 warm halves | 4 | 0 | 2 | 6 |
| E3a itabu halves | 3 | 1 | 1 | 5 |
| E4y0 wpen Y0 | 6 | 1 | 1 | 8 |
| E4target wpen known R | 3 | 2 | 0 | 5 |
| E6 warm halves | 14 | 4 | 2 | 20 |
| E7 Y0 replacement | 5 | 0 | 0 | 5 |
| E8 wpen Y0 | 6 | 1 | 4 | 11 |
| **total** | **41** | **9** | **10** | **60** |

## Interpretation and negatives

* Tuning energy toward Y0-disjointness was very effective at producing low-overlap
  **valid** covers from random starts (ovY0=2 in two different profiles), but not
  disjoint ones. At lambda 4-5 the objective trades a few intersections for lower
  overlap; near-disjoint invalid states (I~406-412) remain cheaper than a valid cover
  with moderate overlap. No I=400 with ovY0<=1 was observed.
* Random restricted pools of 300 lines were much harder (best I 422-435), and forbidding
  a known cover's lines gave best I 407. Restriction alone did not open a new basin.
* Sampling random halves of m4 covers was the key new seed basin: 31 of 60 distinct new
  certificates (E2+E3a+E6 = 6+5+20=31) came from that family, including 5 Y0-type
  covers. Round-5 random/general tabu had produced zero Y0-type hits.
* Y0 itself is strongly isolated under line-swap tabu: every perturbation returned
  exactly Y0. Repair after dropping 4-30 Y0 lines did yield five H_A covers but none
  with a different profile.
* Not run in this round: pure SA with tuned temperatures from halves, exact large-
  neighbourhood (k>=24) moves, general Hamming-repulsion from a full known-orbit
  catalogue, automorphism/rigidity tests of new certificates. No nonexistence claim is
  made. The negatives above are bounded local-search observations.

## Files and reproduction

All paths relative to `scratch/new2covers-round6/`.

* `ls6.c`, `ls6.exe`: enhanced search engine (copy of tracked `ls.c` plus new modes).
  Compile: `gcc -O3 -march=native -funroll-loops -o ls6.exe ls6.c -lm`.
* `build_data.py`: builds `instance.txt`, `y0.txt`, `seed_Y0.txt` from `wplane.build(7)`;
  decodes and checks the tracked m4 catalog masks (`p5_02` 872, `p3_00` 2683,
  `p3_01` 10583, B_pseudo 10, C_outer 12) into `catalog.json`; loads 14 round-5
  certificates. All decoded masks had 200 lines and load 4 at every point.
* `explore_seeds.py`: energy checks, random-half statistics, writes `seeds/`,
  `seeds_pure/`, `seed_halves_meta.json`, `seed_near408.txt`.
* `make_manifests.py`, `make_more.py`: generate configs and `manifest_E*.json`.
  Note E3c config-name collision documented above.
* `batch.py`: parallel launcher; logs under `logs/`, raw candidate lists under
  `results/`.
* `validate.py`: independent `wplane.build(7)` verifier; scans raw outputs, checks
  loads and computes exact profiles/overlaps; writes `candidates_round6/*.json`,
  `summary.json` (65 records with merged raw file lists) and `summary.txt`.
* `REPORT.md`, `README.md`: this report / pointer.
* Total new scratch size is far below 100 MB; `__pycache__` and temporary self-test
  files are removed. No tracked modifications, commits or pushes.
