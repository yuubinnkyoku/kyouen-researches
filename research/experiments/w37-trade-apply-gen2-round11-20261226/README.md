# scratch/trade-apply-gen2-round11 (Round11 task-46)

**Scope:** apply every tracked round10 distinct connected trade (2,955) to every
tracked gen2 new m4 cover (11,524) as source; collect/verify targets outside
known27,480 U round9new1,670 U gen2new11,524; profile them exactly; test Y0
extension; run direct CaDiCaL split on all new targets.  Scratch only; **no
commits, no tracked edits**.  REPORT.md has full evidence/tables/limits.

## Headline results

- **34,053,420 applicability tests** (2,955 x 11,524) exhaustive deterministic,
  both orientations, exact big-int bitset engine (4.5 s) and independent naive
  re-derivation (7.9 s) agree event-for-event.
- **3,258 events**: target regions known 8, round9 154, gen2 2,844, outside
  union **252 events -> 236 distinct masks = 118 complement pairs**.
- All 236 outside masks independently verified: 200 lines, point loads
  `{4:400}`, complement-closed. 12 rediscover tracked round10 base162 masks,
  2 rediscover extra12 masks, **222 are brand-new beyond all prior explicit
  covers** (gen2 U base162 U extra12).  Event multiplicity `{1:222,2:12,3:2}`.
- **Y0 overlap over 236: min 33, max 67, 33 values, overlap0=0, overlap100=0
  -> no fixed-Y0 extension** (`fixed_y0_candidates.json = []`); no Y0 split.
- **Profiles:** 36 distinct exact skew-CN profiles among 236 (28 among the 222
  brand-new), **0 new profile classes beyond the prior 528-class explicit
  universe**. Status of 236: 174 gen2-new-only65 classes, 48 round9-76, 2
  known383, **12 in the two extra12-added classes** (2 exact extra12
  rediscoveries + 10 brand-new masks); 0 newtrades-added classes; 0 unseen.
  Brand-new 222: 164 gen2-only, 46 round9, 10 extra12-only, 2 known.
- **Split:** direct CaDiCaL195 exactly-2-of-4 encoding on all 236 masks (both
  complement members): **236 UNSAT, 0 SAT, 0 witnesses** (7.05 s, 8 procs).
- **Inputs audited:** fresh rebuild of known27,480 from tracked sources equals
  tracked reconstructed known set; known/round9/gen2 all loads4 +
  complement-closed; all 2,955 trades disjoint equal-size sides with equal
  point-incidence vectors.
- Explicit verified m4 covers beyond known27,480: prior 13,290
  (round9 1,670 + round10 explicit new 11,620), plus 222 new = **13,512**.
  Beyond known+r9: 11,842 explicit covers (11,620 prior + 222).

## Key files

- `REPORT.md` — full report, tables, method, limits, reproduce commands.
- `output/apply_summary.json` — events by region/size/target, outside counts,
  source counts, multiplicity, Y0 range/hist, overlap with base162/extra12.
- `output/events_all.jsonl.gz` — all 3,258 events compactly
  `{t:trade_id,z:size,s:source_index,o:side,c:target_hex,r:region}`.
- `output/outside_masks.txt.gz` (236 hex masks), `output/outside_targets.jsonl.gz`
  (per-target witnesses, source/trade sets, overlap, flags).
- `output/fixed_y0_candidates.json` — empty.
- `output/split_new_result.json`, `output/split_new.log` — 236 UNSAT list.
- `output/profile_summary.json`, `output/new_profile_classes.json`,
  `output/profiles_new.jsonl.gz` — exact profiles/statuses/Y0.
- `output/inputs_check.json`, `output/naive_verify_summary.json` — audits.
- scripts: `apply_trades.py`, `verify_naive.py`, `check_inputs.py`,
  `split_new.py`, `profile_new.py`.

## Limits

- Gen2 sources are a random-walk sampled lower bound; one wave only (trades
  not re-applied to new236/222), so no third-generation closure claim.
- Optional intersection/smaller-trade scan among new targets not run.
- Profile equality is an invariant comparison, not isomorphism proof; hists are
  not complement-invariant and every mask was profiled separately.
- UNSAT covers only the direct exactly-2-of-4 split encoding for listed masks.
- No positives to report: no split SAT, no Y0 container, no new profile class.
