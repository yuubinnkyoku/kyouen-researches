# Round11 task-46: apply round10 distinct trades to gen2 new11,524 sources

Scratch experiment `scratch/trade-apply-gen2-round11` (gitignored; **no commits, no tracked edits**).
All tracked inputs read-only.  Wall time for the full deterministic application
is **4.5 s** with exact big-integer bitsets; an independent naive Python
re-derivation of all 34,053,420 applicability tests takes 7.9 s and agrees
event-for-event.

## Bottom line

1. **Complete deterministic application:** all **2,955** distinct connected
   trades from tracked round10 `newtrades/distinct_trades.jsonl.gz` (sizes
   24..50) were applied in both orientations to all **11,524** tracked gen2 new
   m4 covers (34,053,420 applicability tests). Result: **3,258 valid switch
   events**.
2. **Outside-union frontier:** 252 events target covers outside
   known27,480 U round9new1,670 U gen2new11,524, yielding **236 distinct masks
   = 118 complement pairs**, all independently checked to have 200 lines and
   point loads `{4:400}`, and complement-closed.  Of these 236:
   - **12 rediscover round10 base162 masks** (already outside the exclusion
     union; base162 has 84 masks outside gen2),
   - **2 rediscover round10 extra12 masks**,
   - **222 are brand-new m4 covers beyond known27480 U round9 U gen2 U base162
     U extra12**.
   Prior explicit new covers outside known+r9 were 11,620 (gen2 11,524 + base162
   outside gen2 84 + extra12 12); adding 222 gives **11,842 explicit distinct
   m4 covers outside known+r9**, i.e. **13,512 verified explicit m4 covers
   beyond the 27,480 known catalog** including round9 1,670.
3. **No fixed-Y0 extension:** overlap with Y0 over all 236 outside masks has
   **min 33, max 67**, 33 distinct values; **overlap 100 = 0, overlap 0 = 0**
   (by complement closure overlap 0 would also give a Y0 container). No Y0
   split witness, `fixed_y0_candidates.json = []`.
4. **Profiles:** the 236 masks have **36 distinct exact skew-CN profiles**,
   all already present in the prior explicit universe of **528 classes**:
   **0 new profile classes** beyond known383 + round9 76 + gen2 147 (65 new-only)
   + newtrades base162-added 2 + extra12-added 2. Status of the 236 masks:
   174 match one of the 65 gen2-new-only classes, 48 match round9-76 classes,
   2 match known383 classes, and **12 match the two extra12-added classes**
   (the 2 exact extra12 rediscoveries plus **10 brand-new masks** sharing those
   two classes). The 222 brand-new masks have 28 distinct profiles: 164
   gen2-new-only, 46 round9, 10 extra12-added-only, 2 known-profile; **0 match
   the two newtrades-added classes and 0 are unseen beyond the 528**.
5. **CaDiCaL split:** direct exactly-2-of-4 split CNF (200 vars, 3,200 clauses
   per cover) tested on **all 236 outside masks** (both members of every
   complement pair): **236 UNSAT, 0 SAT, 0 witnesses** (7.05 s, 8 procs).
   Hence every one of the 222 new covers is unsplittable under this encoding.
6. **Independent verification:** a separate naive per-(trade, source) loop
   reproduces the **exact event multiset** (trade, source, side, target,
   region), the 236 outside masks, all per-target witnesses/counts and region
   totals; explicit-geometry load checks give 0 bad.  A fresh rebuild of
   known27,480 from tracked sources equals the tracked reconstructed exclusion
   list; known/round9/gen2 all have loads4 and are complement-closed; all 2,955
   trades have disjoint equal-size sides with equal point-incidence vectors.

No positive SAT split, no Y0 container and no new profile class were found.

## 1. Method

Tracked inputs:

- trades: `research/experiments/w37-newtrades-round10-20261226/distinct_trades.jsonl.gz`
  (2,955; size histogram `{24:729, 28:10, 31:2, 32:1, 33:5, 34:29, 35:42,
  36:8, 37:7, 38:16, 39:44, 40:59, 41:129, 42:147, 43:313, 44:145, 45:171,
  46:106, 47:152, 48:256, 49:225, 50:359}`);
- sources: `research/experiments/w37-switch-closure-round10-20261226/output/gen2_unique_masks_all.txt.gz`
  (11,524);
- exclusion catalog: tracked round10 reconstructed
  `known27480_masks.txt.gz`, `new1670_masks.txt.gz` (round9), and gen2 above;
- prior round10 outside masks for annotation only: `trade_switch_outside_masks.txt.gz`
  (base162), `closure_extra_masks.txt.gz` (extra12);
- geometry: `research/experiments/w37-m4-local-round6-20261226/geometry.json`;
  Y0: `research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json`.

For a trade `(P,N)` and a 200-line source `C`, applicability is exactly
`P subset C and N disjoint C` (target `C xor (P|N)`, side `p`) or the reversed
orientation (side `n`).  The fast script builds for each of 400 lines an
11,524-bit integer `contain[l]`; for a side S it computes
`AND_{l in S} contain[l]` for containment and `AND_{l in S} ~contain[l]` for
disjointness, then enumerates set bits of the intersection.  No catalog
membership is used for applicability.  `apply_trades.py` asserts exact
containment/disjointness on the actual source mask for every event and verifies
every newly discovered outside target before saving it.  `events_all.jsonl.gz`
stores every event compactly; outside discoveries were streamed to LIVE files
every 20 trades and finalized deterministically sorted.

`verify_naive.py` uses no bitsets: nested loops over all (trade, source), plain
`m & p` / `m & n` tests, then compares exact event Counter, outside set,
per-target aggregates and summary numbers.  It also re-verifies all 236 targets
with an explicit geometry loop (`ld[point] +=1` per selected line).

## 2. Events and trade sizes

Targets by region of the exclusion union:

| target region | events | distinct targets |
|---|---:|---:|
| known27480 | 8 | 8 |
| round9 new1670 | 154 | 138 |
| gen2 new11524 | 2,844 | 2,288 |
| **outside union** | **252** | **236** |
| **total** | **3,258** | **2,670** |

Contained side is perfectly balanced: `p` 1,629 and `n` 1,629.
All 236 outside targets were distinct at end; 252 outside events = 222 targets
with 1 event + 12 with 2 events + 2 with 3 events.  Outside-event multiplicity
hist `{1:222, 2:12, 3:2}`.

Per trade size (only sizes with at least one event; sizes 31,32,33,35,36,47,49
had zero events; every trade and every source was still tested):

| trade size | events | ->known | ->round9 | ->gen2 | ->outside | distinct outside targets first seen / total | outside targets by this size |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 24 | 2,588 | 8 | 152 | 2,224 | 204 | 188 / 188 | 188 |
| 28 | 22 | 0 | 0 | 12 | 10 | 10 / 10 | 10 |
| 34 | 4 | 0 | 0 | 4 | 0 | 0 / 0 | 0 |
| 37 | 52 | 0 | 0 | 52 | 0 | 0 / 0 | 0 |
| 38 | 8 | 0 | 0 | 8 | 0 | 0 / 0 | 0 |
| 39 | 36 | 0 | 0 | 32 | 4 | 4 / 4 | 4 |
| 40 | 68 | 0 | 0 | 68 | 0 | 0 / 0 | 0 |
| 41 | 98 | 0 | 0 | 96 | 2 | 2 / 2 | 2 |
| 42 | 62 | 0 | 2 | 60 | 0 | 0 / 0 | 0 |
| 43 | 94 | 0 | 0 | 92 | 2 | 2 / 2 | 2 |
| 44 | 44 | 0 | 0 | 40 | 4 | 4 / 4 | 4 |
| 45 | 24 | 0 | 0 | 24 | 0 | 0 / 0 | 0 |
| 46 | 16 | 0 | 0 | 16 | 0 | 0 / 0 | 0 |
| 48 | 40 | 0 | 0 | 40 | 0 | 0 / 0 | 0 |
| 50 | 102 | 0 | 0 | 76 | 26 | 26 / 26 | 26 |
| **total** | **3,258** | **8** | **154** | **2,844** | **252** | **236 / 236** | **236** |

Outside distinct targets by first-witness trade size:
`{24:188, 28:10, 39:4, 41:2, 43:2, 44:4, 50:26}`; accordingly the outside-event
trade-size histogram equals `{24:204, 28:10, 39:4, 41:2, 43:2, 44:4, 50:26}`.
No outside target is reachable only by a trade size other than these.  All 236
outside targets come from a first witness with side `p` or `n` (stored in
`outside_targets.jsonl.gz`).

Sources: **2,540 distinct gen2 covers** produce at least one event; event-count
per source histogram `{1:2024, 2:364, 3:118, 4:22, 5:8, 6:4}` (sum 3,258).
**248 distinct gen2 covers** produce outside events: `{1:244, 2:4}` (sum 252).
The remaining events return to existing catalog/gen2 masks.

Seed-catalog prior: base162 has 78 masks in gen2 and 84 outside the union;
extra12 has 0 in gen2 and 12 outside the union.  Round11 rediscovers 12 of the
84 base162 masks and 2 of the 12 extra12 masks.  No extra-union target equals
a known/round9 mask by definition.

## 3. Outside-union masks and Y0

`outside_masks.txt.gz`: 236 sorted mask hex; `outside_targets.jsonl.gz`: per
target complement hex, overlapY0, flags in_base162/in_extra12, first witness
(trade id/size/side/source index/source mask hex), event count, distinct
sources/trades, all trade sizes and source indices.

- 236 distinct masks = **118 complement pairs**, complement-closed exactly
  (`all (FULL ^ m) in outside_set`), no missing complements.
- Final re-verification: 236/236 explicit geometry loads `{4:400}` and 200
  lines (0 bad); discovery verification also passed for every first target.
- Membership: 12 in base162, 2 in extra12, disjoint, **222 brand-new**.
- Overlap Y0 over all 236: **min 33, max 67, 33 distinct values**, histogram
  symmetric; overlap 0 count 0, overlap 100 count 0.  Full histogram and top/bottom
  lists are in `profile_summary.json -> overlap_Y0`.  Y0 itself was checked to
  be 100 lines with point loads all 2.
- Therefore **no fixed-Y0 extension**: `fixed_y0_candidates.json` is `[]`
  (no mask contains Y0 and, by complement closure, none is disjoint from Y0).
  The application script was prepared to save any overlap-100 or overlap-0
  event immediately to dedicated LIVE files; none occurred.

## 4. Exact skew-CN profiles

Definition (identical to tracked round10 `profile_round10.py`): for each mask
separately, the 200 selected lines form the collinearity graph; adjacent pairs
must have common-neighbour histogram `{2:2400}` (2,400 edges, 24-regular,
1,600 triangles) and the non-adjacent (skew) 17,500 pairs give the exact
histogram used as profile signature.  Self-tests: round9 canonical pair0
reproduces stored canonical histogram and overlap; tracked first gen2 mask
reproduces its stored histogram and overlap.  All 236 masks pass the graph
assertions; errors 0.  The histogram is not complement-invariant, so each of
the 236 masks (both members) was profiled individually.  12 base162
rediscoveries reproduce the tracked `new162_profiles.json` skew histogram and
overlap exactly.

Reference universe reconstructed from tracked artifacts:

| source | profile classes | masks | role |
|---|---:|---:|---|
| known catalog | 383 | 27,480 | reference |
| round9 new-only | 76 | 1,670 | reference |
| gen2 new11,524 | 147 | 11,524 | 6 match known classes, 76 match round9 classes, **65 new-only** (1,510 masks) |
| round10 newtrades base162 | 53 | 162 | **2 classes added** beyond known+r9+gen2 |
| round10 closure extra12 | 8 | 12 | **2 classes added** beyond known+r9+gen2+newtrades |
| **union** | **528** | | 383+76+65+2+2 |

Round11 236 outside-union masks:

| status vs full 528-class universe | all 236 masks | brand-new 222 masks | profiles represented |
|---|---:|---:|---:|
| matches known383 profile | 2 | 2 | 2 |
| matches round9-76 profile | 48 | 46 | 10 |
| matches gen2-new-only65 profile | 174 | 164 | 22 |
| matches round10 newtrades-added-only (2 classes) | 0 | 0 | 0 |
| matches round10 extra12-added-only (2 classes) | 12 | 10 | 2 |
| **UNSEEN beyond all 528 classes** | **0** | **0** | **0** |
| **total** | **236** | **222** | **36** (brand-new 222: **28**) |

Equivalent baseline statuses relative to known383 U round9-76 U gen2-147:
174 gen2-profile (all gen2-new-only), 48 round9-profile, 2 known-profile, and
12 **NEW-ONLY beyond known+r9+gen2**; those 12 are exactly the masks matching
the two extra12-added classes, and only 2 of them are actual extra12 masks —
the other 10 are brand-new covers not present in round10 at all.  The two
newtrades-added classes are not represented among round11 targets.

Complement-pair status combos: all 118 pairs have both members in the same
bucket: 87 gen2-new-only+gen2-new-only, 24 round9+round9, 6 extra12-added+
extra12-added, 1 known+known.  Full new classes (counts, statuses, histograms,
examples) in `new_profile_classes.json`; per-mask profiles in
`profiles_new.jsonl.gz`; summary in `profile_summary.json`.

## 5. CaDiCaL direct split test

`split_new.py` (pysat `Cadical195`, 8 procs) builds for each 200-line mask 200
variables and 3,200 clauses: for each of 400 points with its four cover lines
a,b,c,d, the four "at least 2" and four "at most 2" length-3 clauses encoding
exactly two true.  SAT would partition C into two 100-line 2-covers; every SAT
model is checked geometrically on both parts (100 lines each, disjoint, point
loads exactly 2 by both bitset and explicit loops).  All 236 outside masks
(118 pairs, i.e. both complement members) tested: **236 UNSAT, 0 SAT, 0
witnesses, 0 invalid witnesses**, 7.05 s.  Per-mask UNSAT list is
`split_new_result.json -> unsat_mask_hex`.  Thus all 222 brand-new covers are
unsplittable under this direct encoding; no new 2-cover was obtained.

## 6. Independent verification and input audit

`verify_naive.py` (7.92 s): 34,053,420 plain tests; event Counter equality
exact (3,258), outside set equality exact (236), bad loads 0, complement
closed, all 236 per-target rows (events, distinct sources/trades, sizes, first
witness, overlapY0, flags, complement hex) match with 0 mismatches, apply
summary headline numbers consistent.  Region totals re-derived:
`{gen2:2844, outside:252, known:8, round9:154}`.

`check_inputs.py` (8.56 s): fresh known rebuild from tracked compressed
sources (known48 48, p5 closed 872, p3_00 closed 5,366, p3_01 closed 21,166,
B closed 10, C closed 12, zero 2, tracked invariant closed 8) has 27,480 masks
and equals the tracked `known27480_masks.txt.gz` set exactly.  Round9
`new1670_masks.txt.gz` equals the tracked original `new_covers_all1670_masks.txt.gz`
and the canonical835 SHA/member set.  Explicit geometry loads: known27,480
bad0, round9 1,670 bad0, gen2 11,524 bad0; all three complement-closed and
pairwise disjoint.  Base162/extra12 loads bad0, complement-closed.  All 2,955
trades: sides disjoint, equal size, point-incidence vectors equal (sum 8*size).
One optional tracked invariant witness (`C_outer_inv_m4.json`) is absent and
was skipped exactly as in tracked round10 rebuild; the rebuilt union still
equals the tracked known27480 set and all loads pass.

## 7. Limits

- Application is exhaustive and deterministic for all 2,955 x 11,524 pairs;
  no sampling in the trade-switching step.  Gen2 11,524 is itself a random-walk
  sampled lower bound, not all m4 covers/orbits, so discovered masks remain
  lower bounds.
- Only **one wave** was applied: trades to original gen2 sources.  Trades were
  not applied to the new222/236 targets, so this report makes no closure or
  saturation claim for a round11 third generation.
- The optional intersection/smaller-trade scan among new targets was not run
  within the timebox; no claim is made about intersections s>176 or new
  component trades below size24.
- Skew-CN histogram equality is a graph invariant and a sufficient condition
  for non-isomorphism only when unequal; equal profiles do not prove
  isomorphism.  "Matches known/round9/gen2/extra12 profile" is a profile-class
  statement, not catalog membership.
- UNSAT is for the direct exactly-2-of-4 split encoding per listed mask; it
  rules out partitions of that cover into two 100-line 2-covers, not other
  constructions.
- Profile universe counts include round10 base162 and extra12 as reconstructed
  from tracked artifacts; their breakdown matches tracked `profile_union.json`
  expectations (528 explicit classes).

## Reproduce (from repo root, Windows PowerShell, python3 with numpy/scipy/pysat)

```powershell
python scratch/trade-apply-gen2-round11/check_inputs.py    # ~9 s -> output/inputs_check.json
python scratch/trade-apply-gen2-round11/apply_trades.py    # ~5 s -> output/apply_summary.json + events/outside files
python scratch/trade-apply-gen2-round11/verify_naive.py    # ~8 s -> output/naive_verify_summary.json
python scratch/trade-apply-gen2-round11/split_new.py --procs 8  # ~7 s -> output/split_new_result.json/log
python scratch/trade-apply-gen2-round11/profile_new.py --procs 8 # ~14 s -> output/profile_summary.json/profiles_new.jsonl.gz/new_profile_classes.json
```

## File map (all under `scratch/trade-apply-gen2-round11/`)

- `output/apply_summary.json` — complete event/region/size/source/Y0 summary.
- `output/events_all.jsonl.gz` — all 3,258 events `{t:trade_id,z:size,s:source_index,o:side,c:target_hex,r:region}`.
- `output/outside_masks.txt.gz` — 236 sorted new-candidate masks (hex).
- `output/outside_targets.jsonl.gz` — 236 per-target witnesses/aggregates (also contains both complement members).
- `output/fixed_y0_candidates.json` — `[]` (no fixed-Y0 extension).
- `output/split_new_result.json`, `output/split_new.log` — 236 UNSAT, 0 SAT, per-mask list.
- `output/profile_summary.json` — profile classes, statuses, reference breakdown, Y0 histogram.
- `output/new_profile_classes.json` — 36 round11 profile classes with exact hists/status/example.
- `output/profiles_new.jsonl.gz` — per-mask exact skew hist, overlapY0, class/status.
- `output/inputs_check.json`, `output/naive_verify_summary.json` — independent audits.
- scripts: `check_inputs.py`, `apply_trades.py`, `verify_naive.py`, `split_new.py`, `profile_new.py`.
