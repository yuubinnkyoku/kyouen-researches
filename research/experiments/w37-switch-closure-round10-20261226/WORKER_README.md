# switch-closure-round10 (Round10 scratch deliverable)

Second-generation exploration of the round9 breakthrough. Read-only on tracked repo; only this new scratch directory was written. No commits/tracked edits. Full details and exact tables: [REPORT.md](REPORT.md).

## TL;DR

- Rebuilt maximal tracked known m4 catalog **27,480** from tracked compressed sources (verified, loads `{4:400}`), added round9's **1,670** new masks (disjoint, canonical-gzip-equal) → **augmented, complement-closed source catalog 29,150**.
- Ran **800,000** random Sp(4,7) walk16 images (8 seeds 20261227–20261234 ×100,000) through both sides of both explicit a24 trades: **17,112 valid switch events, 17,112 independently verified, 0 bad**.
- **15,360 events** produced **11,524 distinct new-gen2 m4 masks = 5,762 complement pairs outside augmented** (complement closed). **1,752 events** rediscovered augmented masks: 872 events → 544 known masks, 880 events → 692 round9 masks. Sources: 13,762 events from known covers (2,790 distinct), 3,350 from round9 covers (1,284 distinct); 2,470 events went round9→outside-aug and 12,890 known→outside-aug.
- **Profiles (all 11,524 masks individually, exact skew-CN histogram):** 147 classes = **76 round9-profile matches (9,960 masks)** + **6 known383-profile matches (54 masks)** + **65 NEW-ONLY beyond known383∪round9 76 (1,510 masks = 755 pairs)**. New exact profile classes found. Note: skew-CN profile is NOT complement-invariant in general; every mask profiled separately.
- **overlap_Y0:** min **27**, max **73**, 47 distinct values; canonical members 27..72. **overlap 100 = 0, overlap 0 = 0.** No Y0 container.
- **Split test:** pysat **Cadical195** direct exactly-2-of-4 CNF (200 vars/3,200 clauses) on **all 11,524 masks (both complement members): 11,524 UNSAT, 0 SAT, 0 split witnesses**, 46.15 s with 8 workers. No new 2-cover obtained.
- Honest scope: random sample, lower bounds, not orbit-complete; profile equality ≠ isomorphism; no asymmetry claim.

## Deliverables

| file | content |
|---|---|
| `REPORT.md` | full method, exact counts, tables, witness, limits |
| `gen2_canonical_pairs.jsonl.gz` | 5,762 complement pairs: hex, SHA, canonical 200 lines, exact histograms, both member profile ids/statuses, both overlapY0, seeds |
| `gen2_unique_masks_all.txt.gz` | all 11,524 new masks hex |
| `gen2_profiles_all.jsonl.gz` | per-mask exact profile + overlap |
| `gen2_all_verified_events.jsonl.gz` | all 17,112 verified events with source/target hex and g sequence |
| `profile_gen2_summary.json` | 147 classes table, status counts, overlap stats |
| `analysis_gen2.json` | pooled event statistics/per-seed |
| `split_gen2_result.json`, `split_gen2.log` | full UNSAT split result |
| `catalog_stats.json`, `trades_verified_round9.json` | catalog and trade verification |
| `build_augmented.py`, `prep_transvections.py`, `sweep_round10.py`, `analyze_round10.py`, `profile_round10.py`, `split_round10.py` | reproduction code |

Total ≈24.7 MB.

## Key numbers at a glance

| quantity | count |
|---|---:|
| augmented source catalog | 29,150 (27,480 known + 1,670 round9) |
| samples / seeds / walk | 800,000 / 8 / 16 |
| valid switch events | 17,112 |
| new events outside augmented | 15,360 |
| **new unique gen2 masks / pairs** | **11,524 / 5,762** |
| rediscovery events / distinct masks | 1,752 / 1,236 |
| distinct source covers switched | 2,790 known, 1,284 round9 |
| gen2 exact profile classes | 147 (76 round9-match, 6 known-match, 65 NEW-ONLY) |
| masks in NEW-ONLY classes | 1,510 |
| overlap_Y0 range / 100 count | 27..73 / 0 |
| split SAT / UNSAT / witnesses | 0 / 11,524 / 0 |

First canonical pair0 is a genuine second-generation hit: seed 20261227 sample 62,867, trade1 `R_in_C`, source a round9 cover `0x269650f6…`, target new class23/22 pair `0xe1f41b6b…`; see REPORT §2. Complement non-invariance of skew profile (including round9 canonical pair) is documented in REPORT §3.
