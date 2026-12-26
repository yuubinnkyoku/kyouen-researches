# asym-new236-round12 — exact Aut census of the 236 round11 trade-derived m4 covers (task-54)

Scratch-only, no commits, no tracked edits. Read `REPORT.md` for methods, full tables,
validation and limits; `census_summary.json` is the authoritative machine-readable summary.

**Scope.** All 236 masks in tracked
`research/experiments/w37-trade-apply-gen2-round11-20261226/output/outside_masks.txt.gz`
(118 complement pairs; 222 brand-new beyond all prior explicit covers, 12 rediscoveries of
round10 base162, 2 rediscoveries of round10 extra12). Every mask was re-verified as 200
distinct isotropic lines with point loads `{4:400}` before classification.

## Headline (all exact, exhaustive complete on both graphs)

| Aut order | masks | pairs | line graph | coloured bip incidence graph |
|---:|---:|---:|---:|---:|
| 1 (trivial stabiliser) | **136** | 68 | 136 | 136 |
| 2 | 72 | 36 | 72 | 72 |
| 4 | 26 | 13 | 26 | 26 |
| 24 | 2 | 1 | 2 | 2 |
| **total** | **236** | **118** | **236** | **236** |

* Line-graph and coloured-bipartite orders agree **236/236**; every search tree exhausted
  (`complete=true`, cap64, max count24; 0 failures, 0 incomplete).
* All 118 complement pairs have equal order in both members (68 `1+1`, 36 `2+2`, 13 `4+4`,
  1 `24+24`).
* **Trivial stabiliser: 136 masks = 68 pairs**, all in six round11 histogram classes
  `{0,1,15,17,26,28}` mapping to **already-trivial** prior gen2 classes
  `{22,23,125,126,56,57}`:
  * r11 `0/1` ↔ gen2 `22/23`: 65+65 masks = 65 pairs;
  * r11 `15/17` ↔ gen2 `125/126`: 2+2 masks = 2 pairs;
  * r11 `26/28` ↔ gen2 `56/57`: 1+1 masks = 1 pair.
* **No new trivial/asymmetric profile class beyond the prior 24 gen2 trivial classes.**
  No trivial mask occurs in extra12-only (12 masks, all order2), known383 (2 masks, both
  order24), round9-profile (48 masks, orders2/4), or any previously non-trivial gen2 profile
  class. Trivial masks' Y0 overlap is 33..67 (none 0 or 100).
* Of the 136 trivial masks, **134 are brand-new** beyond all prior explicit covers
  (=67 complete pairs) and 2 (pair55) rediscover a round10 base162 pair. None is an extra12
  rediscovery.
* **Notable new exact order24:** the two brand-new222 masks in known383 histogram classes
  `34,35` (one complement pair, idx42/193) have exact Aut order **24** on both graphs,
  larger than prior round9 max4 and gen2 max8.
* Updated asymmetric tally over the disjoint tested sets:
  round9 `164` masks/82 pairs + gen2 `1646`/823 + new236 `136`/68 = **1946 masks = 973 pairs**.
  Profile-class count of trivial gen2 classes stays 24; the addition is 136 explicit covers.

## Validation

* Freshly compiled C (verbatim tracked `ir_aut.c`, same SHA-256) on freshly prepared binary
  input agreed with the tracked gen2 C reference on **25/25 held-out masks** spanning exact
  orders 1,2,4,6,8 — count, complete flag and search-tree nodes on **both** graphs.
* Tracked custom Python IR (`common.py` copied verbatim) independently enumerated
  **36/36 masks** = one representative per each of the 36 round11 histogram classes (all
  observed orders 1,2,4,24): exact agreement with C on count, complete and nodes both graphs,
  all complete, 19.02 s wall on 12 workers.
* The six trivial-class witness representatives were all directly confirmed identity-only
  (`count=1`, `complete=true`, nodes201 both graphs) by the tracked Python enumerator.

## Key files

| file | content |
|---|---|
| `census_summary.json` | authoritative totals, by-status, all 36 per-class records, trivial pairs, validation, updated asym tally |
| `results/census_new236.tsv` | one row per mask: pair/member/hex/SHA-256/class/status/prior gen2 class/overlap/both Aut records/trivial/flags/hist |
| `trivial_new236_hex.txt`, `trivial_new236_aut.jsonl.gz` | all 136 trivial masks: hex list; full records (lines, both Aut records, flags) |
| `witnesses/index.json`, `witnesses/class*.json` | six representative witnesses, one per trivial round11 hist class, mapped to prior gen2 classes and Python-confirmed |
| `results/c_new236.jsonl`, `results/run_new236.log` | raw C output (236 rows) and run log |
| `results/python_sample.jsonl`, `results/python_sample.log` | tracked Python cross-engine results/log (36 masks) |
| `results/validation_vs_tracked_gen2.tsv`, `results/c_validation.jsonl` | 25 held-out tracked-gen2 validation rows |
| `ir_aut.c`, `common.py` | verbatim copies of tracked round11 sources (SHA-256 equal) |
| `prep_new236.py`, `verify_python_sample.py`, `summarize.py` | input prep/audit, Python cross-check, summarizer/witness writer |
| `geometry.txt`, `tasks_new236.bin`, `tasks_validation.bin`, `meta_*.tsv`, `pairs_new236.json` | reproducible prepared inputs |

## Reproduce

```
python scratch/asym-new236-round12/prep_new236.py
gcc -O3 -march=native -fopenmp -o scratch/asym-new236-round12/ir_aut.exe scratch/asym-new236-round12/ir_aut.c
scratch/asym-new236-round12/ir_aut.exe scratch/asym-new236-round12/geometry.txt scratch/asym-new236-round12/tasks_new236.bin scratch/asym-new236-round12/results/c_new236.jsonl 12 64
scratch/asym-new236-round12/ir_aut.exe scratch/asym-new236-round12/geometry.txt scratch/asym-new236-round12/tasks_validation.bin scratch/asym-new236-round12/results/c_validation.jsonl 8 64
python scratch/asym-new236-round12/verify_python_sample.py --procs 12 --cap 64
python scratch/asym-new236-round12/summarize.py
```

## Limits

* Exact graph Aut orders on exactly these 236 masks (both complement members); not an
  orbit/isomorphism classification. Profile-class statements are exact skew-CN histogram
  classes; all 32 round11 classes matching a gen2 class have the same order as that prior
  gen2 class, but histogram equality is not an isomorphism proof.
* Trivial on both graphs proves trivial geometric setwise stabiliser in `Aut(W(3,7))`;
  order>1 is an exact graph Aut order and an upper bound on geometric stabiliser (not
  investigated for collineation realizability).
* Base162/extra12 masks outside these 236 were not Aut-classified here; splitting/Y0 work
  was out of scope.
* Total size ~0.7 MB; `git status --short` empty (scratch ignored); no commits.
