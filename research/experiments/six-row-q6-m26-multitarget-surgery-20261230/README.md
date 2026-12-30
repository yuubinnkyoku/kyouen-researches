# Six-row q=6, 6x25/6x26: complete multi-target two-edit surgery over all published witnesses — negative (2026-12-30 fast lane)

Single-owner lane declared in
`research/log/2026-12-30-six-row-q6-m26-multitarget-surgery-declaration.md`
(declaration-time HEAD `9956819722f9d723dbdf3dcf6d2267a92bbd3136`; declaration
commit `0b2252a0`). All official record runs below were executed AFTER the
declaration commit.

## Headline result

The COMPLETE two-edit neighborhood
(S' = seed − R + A, 1 ≤ |R| ≤ 2, 0 ≤ |A| ≤ |R| i.e. a ≤ r by the size bound,
A on empty cells, final size ≤ 29 = row-deficiency requirement)
of **every published (6,6) witness** — the 6x23 anchor
(`six-row-q6-m24-class-split-20261121` extended_verify_input anchor_w6x23_w23pub),
both 6x24 witnesses (K1215 class{1}/class{2}) and the 6x25 witness (K1217
class{2}, sha256 pin `4ec08870…` byte-verified) — contains **no safe
row-deficient maximal configuration on either the 6x25 or the 6x26 board**:

| run | board | U (uncovered seed cells) | candidates | safe-maximal |
|-----|-------|--------------------------|-----------:|------------:|
| m25-b25 | 6x25 | (none)                   |  3,000,630 | 0 |
| m25-b26 | 6x26 | (25,2)                   |  3,304,086 | 0 |
| c1-b25  | 6x25 | (24,1)                   |  3,000,630 | 0 |
| c1-b26  | 6x26 | (24,1),(25,1)            |  3,304,086 | 0 |
| c2-b25  | 6x25 | (24,2)                   |  3,000,630 | 0 |
| c2-b26  | 6x26 | (24,2),(25,2)            |  3,304,086 | 0 |
| w23-b25 | 6x25 | (23,1),(24,1)            |  3,000,630 | 0 |
| w23-b26 | 6x26 | (23,1),(24,1),(25,1)     |  3,304,086 | 0 |

Total 25,218,864 enumerated final states, 0 safe-maximal. Candidate counts
are asserted in-engine against the closed formula
29(1+|E|) + 406(1+|E|+C(|E|,2)) (|E| = empty cells).

- This is a **local negative only**: any 6x26 (resp. 6x25) witness is at
  edit distance ≥ 3 (a > r or |R| ≥ 3) from every published witness.
  NOT an absence claim for 6x26 overall.
  **M_{6,6} stays in [26, 495]** (K1217 lower bound, K0806/K0318 upper bound
  unchanged). Frontier stays 6x26.
- Together with the published 2026-11-27 single-target negative
  (`six-row-q6-m26-two-edit-surgery-20261127`: 836,890 T-restricted
  candidates from the m=25 seed, 0 safe-maximal), the 2-edit layer around
  the entire published witness set is now closed at both widths.
- **m25-b25 isolation observation**: on its own 6x25 board the m=25
  witness has U = ∅ and its complete two-edit neighborhood is still
  witness-free (3,000,630 states, 0 safe-maximal, including all a=0 pure
  removals: no ≤2-stone-deleted subconfiguration is maximal). The
  published witness is 2-edit-isolated even where maximality is easiest.
  **[Amended later this session — see "Self-board scans" below: this
  isolation is m=25-specific, not a property of frontier witnesses in
  general.]**
- **Transplant census observation** (machine-verified, all 8 runs +
  independent re-verifier): each transplanted published witness leaves
  exactly ONE uncovered cell per extra column, all in its deficient row
  (class{1}/w23: row 1; class{2}/m25: row 2). The 6x25→6x26 one-stone-short
  structure T=(25,2) of the published kit is reproduced exactly.

## Completeness argument (why the enumeration covers the whole neighborhood)

- Every S' with |R| ≤ 2 removals and |A| ≤ 2 additions, a ≤ r (size ≤ 29),
  A disjoint from seed − R is enumerated; A ⊆ empty covers re-adds as
  smaller-edit duplicates (S' = seed − (R\A)). The in-engine count assert
  makes the coverage formula-checkable.
- Safety: a curve reaching 6 stones of S' has ≥ 4 seed stones, hence is a
  seed curve through an added cell (tab4); checked exactly per candidate.
- Maximality: a blocking curve (≥ 5 stones of S') through any cell has
  ≥ 3 seed stones, hence is a seed curve; the per-(R,u) option split
  (c=5: t=0 free / t=1 k=1 / t=2 k=2; c=4: k=1+t; c=3: k=2; c−t ≤ 2
  impossible with |A| ≤ 2; removals never create blocking curves) is
  applied to the uncovered cells U as a SOUND pre-filter (bitmask k=1
  unions + k=2 pair tests), and every pre-filter survivor goes through the
  full published-logic safe_and_max over all board cells.
- The pre-filter is soundness-verified three ways: (1) r=1 fast-vs-naive
  full cross-check (unit-fast-r1 vs unit-naive-r1: identical
  3,538/0/0), (2) positive controls where the pre-filter must PASS the
  true witness, (3) the independent spot-checker below re-derives
  rejections from scratch.

## Engine, calibration, controls

- `scripts/surgery_engine.py`: single-target two-edit surgery engine, a
  parameterized port of the published 7-row m=31 engine lineage
  (`seven-row-q6-m31-frontier-20261115`). **Calibration (exact)**: on the
  published 7x31 m=30 seed / T=(30,3) it reproduces the published record
  completely — candidates 2,140,633 / safe 1 / witnesses 1 /
  R={(19,2),(25,4)} → A={(27,2),(29,4)} (`output/calib_m31.json`).
  On 6x26 with the K1217 seed / T=(25,2) it reproduces the published
  2026-11-27 record exactly — 836,890 / 0 / 0, T-curve census c4=3 c3=3
  (`output/surgery-m26.json`) — an **independent cross-implementation
  reproduction** of the published negative by a different code lineage
  (m31-engine port vs the kit's m32-generalization).
- `scripts/surgery_multi.py`: the multi-target engine (this kit's main
  tool). Complete blocking option split, Exact Fraction curve arithmetic,
  integer-bitmask fast path (indices only), formula-exact candidate count
  assert, seeded reject sampling, `--naive` and `--rmax` modes for
  cross-checks. Self-tests included.
- `scripts/spotcheck_indep.py`: **method-disjoint re-verifier** (no seed
  tables, no bitmasks, no case split; direct construction of every
  line/circle through each uncovered cell from S' itself, Fraction
  exact). Re-verified the U census on all 8 runs (8/8 MATCH) and
  **1,915/1,915 sampled pre-filter rejects** (7 runs with nonempty U;
  m25-b25 has U=∅ hence no pre-filter rejects) as truly not-maximal.
  0 flagged misses (`logs/spotcheck.log`).
- **Positive controls (rediscovery)**: the m=25 witness damaged by a safe
  1-stone relocation (remove (10,0), add (0,0)) and a safe 2-stone
  relocation (remove (10,0),(12,1), add (0,0),(0,1)); the multi engine
  rediscovers the original witness as the UNIQUE safe-maximal state in
  each damaged seed's full 2-edit neighborhood (3,000,630 candidates,
  exactly 1 witness, correct R/A) — `output/ctrl-1reloc.json`,
  `output/ctrl-2reloc.json`.
- **Determinism**: all 8 main runs re-run post-declaration; run1 vs run2
  byte-identical (`output/multi-*.run2.json`).
- **Tamper battery**: `scripts/surgery_multi_tamper.py` (blocking gate
  Q−1 → Q−2, disclosed) diverges fail-loud on c1-b26: 78,992 spurious
  safe-maximal vs official 0 (`output/tamper-c1-b26.json`,
  `logs/tamper.log`).
- Seed provenance: `seeds/w6x25_class2.json` stones byte-match the
  published witness (fetched file sha256
  `4ec0887057b0d60397401f99a15ec43c3c61076eddd0b4e6c1fdd88fb4b4f309` =
  published pin); the other three seeds match the published kit files
  (`w6x24_class1.json`, `w6x24_class2.json`,
  `extended_verify_input.json` anchor_w6x23_w23pub) stone-for-stone.

## Self-board scans (amendment, later 2026-12-30 session)

Scope extension declared in
`research/log/2026-12-30-six-row-q6-m26-selfboard-surgery-declaration.md`
(amendment commit `c7e48a84`, declaration-time HEAD `1808c37b`; parent
declaration `0b2252a0`). The same complete two-edit neighborhoods of the
6x23 anchor / 6x24 class{1} / 6x24 class{2} seeds, enumerated on their OWN
boards (the m=25 seed's own board was already covered by the declared
m25-b25 run). All official runs below were executed AFTER the amendment
commit.

| run | board | U | candidates (formula-exact) | safe-maximal | witnesses |
|-----|-------|---|---------------------------:|-------------:|----------:|
| w23-b23 | 6x23 | ∅ | 2,437,566 | 6 | **6** |
| c1-b24  | 6x24 | ∅ | 2,711,790 | 4 | **4** |
| c2-b24  | 6x24 | ∅ | 2,711,790 | 1 | **1** |

(The engine's `safe` counter counts candidates passing `safe_and_max`,
i.e. safe-MAXIMAL states — it does not count safe-but-not-maximal
candidates; see the correction note in the layer-2 section.)

- **11 new witnesses found** (`output/witnesses-selfboard/`): the 11 are
  exactly the safe-maximal states found by the runs (`safe` counter ==
  witness list, by engine semantics), all 29-stone row-deficient maximal
  safe configurations (rows [5,4,5,5,5,5] x10, [5,5,4,5,5,5] x1). In
  every case the seed itself has U = ∅ on its own board (maximality is
  easiest there), yet its 2-edit neighborhood contains other witnesses —
  unlike the m=25 seed. Whether additional safe-but-not-maximal
  candidates exist is not measured by the run counters (the 435
  pure-removal candidates per run are trivially safe).
- **Bounds unchanged**: 6x23 and 6x24 already carry published witnesses,
  so **M_{6,6} stays in [26, 495]** and the frontier stays 6x26. The 11
  are new congruence classes added to the (6,6) witness census.
- **From-scratch verification** (`scripts/verify_witness_fromscratch.py`,
  method-disjoint: no engine tables/bitmasks, Fraction exact, all-triples
  census → `output/verify-fromscratch-selfboard.json`): 11/11 new
  witnesses PASS (safe maxCurve=5, maximal 0 uncovered, 29 stones,
  row-deficient); positive controls: the 4 published seeds PASS on their
  own boards; negative controls FAIL as expected (1-stone removal →
  not maximal with 11 uncovered cells; 1-stone addition → unsafe via a
  6-stone curve). 17/17 records as expected.
- **Congruence** (`scripts/congruence_check.py` →
  `output/congruence-selfboard.json`): the 11 are pairwise non-congruent
  under translation + {id,H,V,HV} and under full D4; **0 matches** against
  all 16 published stone lists checked (the 4 frontier seeds; K0815's
  eight 6x23 deep-removal witnesses `ref/k0815_w66_23.json`; K0815's four
  column-extension witnesses `ref/k0815_extended.json`, fetched from
  `witness-extension-kissat-20261114` / `extend6-deep-removal-20261114`).
  The K0815 dai-6 "ninth isometry class" (6x23 direct-SAT witness, rows
  4,5,5,5,5,5, stone list never published) is excluded by the
  deficient-row orbit argument: its orbit is {0,5}, all 11 new witnesses
  are in {1,4} (10) or {2,3} (1). The K0808–K0811 historical witnesses
  were left unchecked at amendment-1 time (disclosed there) and are fully
  closed by amendment 3 below (10 published-coordinate witnesses directly
  checked, m=8..14 excluded by the span bound).
- **Witness-density observation** (structural, machine-backed): the
  self-board 2-edit witness count decreases toward the frontier —
  6 (6x23 anchor) / 4 (6x24 class{1}) / 1 (6x24 class{2}) / 0 (6x25
  class{2}). The published m=25 witness is the only frontier witness
  whose own-board neighborhood is witness-free; the "isolation"
  observation above is thereby m=25-specific. All 6 w23-b23 witnesses
  share the anchor's compact bbox (18x6); the c1-b24 witnesses span
  bboxes 22x6/23x6.
- Determinism: run1 vs run2 byte-identical for all three runs; the
  official post-amendment outputs are byte-identical to the preliminary
  in-session runs disclosed in the amendment declaration.

## New-witness 6x25/6x26 layer (amendment 2, same later session)

Scope extension declared in
`research/log/2026-12-30-six-row-q6-m26-newwitness-layer-declaration.md`
(amendment 2 commit `98588e55`, HEAD `4ae84fd3` at declaration). The
complete two-edit neighborhoods of the 11 new witnesses (as seeds,
transplanted at shift 0) enumerated on BOTH the 6x25 and 6x26 boards
(22 configurations). All official runs below were executed AFTER the
amendment-2 commit.

| seed group | board | U per run | candidates (formula-exact) | safe-maximal | witnesses |
|------------|-------|-----------|---------------------------:|-----:|----------:|
| w23b23 x6 | 6x25 | (23,1),(24,1) | 3,000,630 each | 0 | **0** |
| w23b23 x6 | 6x26 | (23,1),(24,1),(25,1) | 3,304,086 each | 0 | **0** |
| c1b24 x4 | 6x25 | (24,1) | 3,000,630 each | 0 | **0** |
| c1b24 x4 | 6x26 | (24,1),(25,1) | 3,304,086 each | 0 | **0** |
| c2b24 x1 | 6x25 | (24,2) | 3,000,630 | 0 | **0** |
| c2b24 x1 | 6x26 | (24,2),(25,2) | 3,304,086 | 0 | **0** |

- **Complete negative**: 22 runs, 69,351,876 enumerated final states,
  0 safe-maximal, 0 witnesses. **Correction (2026-12-30, same session,
  post-publication)**: an earlier draft of this section and of amendment
  declaration 2 read the engine's `safe = 0` output as "no configuration
  in the layer is even safe" — that was a misreading of the counter
  semantics (`safe_and_max` returns None for unsafe OR non-maximal, so
  the `safe` counter equals the safe-MAXIMAL count and safe-but-not-
  maximal states are not counted at all). In fact the 435 pure-removal
  candidates per run (29 one-stone + 406 two-stone removals, a = 0) are
  trivially safe, and on a transplant board (U ≠ ∅) they can never be
  maximal because removals cannot block the uncovered cells; the
  witness-free content of the layer therefore lies entirely in the
  a ≥ 1 candidates. The headline negative (0 safe-maximal, layer closed)
  is unaffected by the correction.
- **Layer closure**: together with the parent-declaration 8 runs
  (25,218,864 states), the complete two-edit neighborhoods of ALL 15
  known (6,6) witnesses (4 published + 11 new) are witness-free on both
  6x25 and 6x26 — 30 runs, 94,570,740 final states total. Any 6x26
  witness is at edit distance ≥ 3 from every known witness, including
  the 11 new ones. **Local negative only, NOT an absence claim for
  6x25/6x26. M_{6,6} stays in [26, 495], frontier stays 6x26.**
- Transplant U census: exactly one uncovered cell per extra column, in
  the seed's deficient row (class{1}-lineage row 1, class{2}-lineage
  row 2) — same structure as the published seeds (machine-verified,
  see spot-check below).
- Verification: determinism run1 vs run2 byte-identical (22/22);
  official runs byte-identical to the disclosed preliminary runs
  (22/22); method-disjoint re-verifier (`spotcheck_indep.py`) confirms
  the U census 22/22 MATCH and 1,903/1,903 sampled pre-filter rejects
  as truly not-maximal, 0 flagged misses
  (`logs/spotcheck-layer2.log`, reject samples at rate 4e-5; the main
  run JSONs are byte-identical with and without sampling — verified).
- Outputs: `output/layer2/` (22 mains + 22 determinism doubles +
  22 reject samples), `logs/layer2/` (44 run logs).

## Honest disclosures

- Preliminary runs (engine build, calibration, unit tests, positive
  controls, the 8 main enumerations, determinism, spot-check, tamper)
  happened BEFORE the declaration was pushed; the declaration discloses
  this, and ALL record runs published in this kit (calibration, mains,
  determinism pair, spot-check, tamper, unit, controls) were re-executed
  AFTER the declaration commit `0b2252a0` (2026-12-30T20:16-20:21Z).
- The three self-board scans were likewise run preliminarily in-session
  (witnesses found) BEFORE the amendment declaration `c7e48a84` was
  pushed; the amendment declares and discloses this, and the official
  self-board records published here (mains, determinism pair,
  from-scratch verification, congruence check) were re-executed AFTER
  the amendment commit (2026-12-30T20:28-20:33Z), byte-identical to the
  preliminary outputs.
- The 2026-11-27 single-target kit remains the authoritative record for
  its own result; this kit's `surgery-m26.json` is an independent
  cross-implementation reproduction, not a replacement.
- check.py / build.py not run (sandbox has no PC access; standard
  disclosure). 11x11 empty board, two-stone roots, third move, S2,
  closure classes are untouched and remain UNKNOWN at all times; verdicts
  are not consumed; candidates/safe counts are bookkeeping.
- SAT lanes (6x26 class splits, minpos-REST, multidef, deep-deficiency)
  are untouched; this kit is solver-free.

## Outputs

- `output/calib_m31.json` + `logs/calib_m31.log`: single-target calibration
  (published 7x31 record, exact).
- `output/surgery-m26.json` + `logs/surgery-m26-single.log`: single-target
  6x26 reproduction (published 836,890/0/0, exact).
- `output/multi-{m25-b25,m25-b26,c1-b25,c1-b26,c2-b25,c2-b26,w23-b25,w23-b26}.json`
  (+ `.run2.json` determinism doubles, + `.rejects.jsonl` seeded reject
  samples where U ≠ ∅) + `logs/multi-*.log`: the 8 official main runs.
- `output/ctrl-1reloc.json`, `output/ctrl-2reloc.json`: rediscovery
  positive controls.
- `output/unit-fast-r1.json`, `output/unit-naive-r1.json`: prefilter
  cross-check.
- `output/tamper-c1-b26.json`: tamper record (not a witness claim).
- `logs/spotcheck.log`: independent re-verification record.
- `output/multi-{w23-b23,c1-b24,c2-b24}.json` (+ `.run2.json` determinism
  doubles) + `logs/multi-{w23-b23,c1-b24,c2-b24}*.log`: the 3 official
  self-board runs (amendment scope; U = ∅, no pre-filter rejects).
- `output/witnesses-selfboard/w_*.json`: the 11 new witnesses (stones,
  R/A provenance, board).
- `output/verify-fromscratch-selfboard.json` +
  `logs/verify-fromscratch-selfboard.log`: from-scratch verification
  battery (11 witnesses + 4 seed positive controls + 2 negative
  controls, 17/17 as expected).
- `output/congruence-selfboard.json`: congruence report (pairwise
  distinct, 0 matches vs 16 published stone lists, ninth-class orbit
  exclusion).
- `ref/k0815_w66_23.json`, `ref/k0815_extended.json`: fetched published
  reference witnesses (provenance in the congruence section).

## Reproduction

```sh
python3 scripts/surgery_engine.py --bx 31 --by 7 --t 30,3 \
  --seed <published m=30 7-row seed> --size 34 --out calib.json --label calib7x31
# calib.json: 2,140,633 / safe 1 / witnesses 1, R/A as published
python3 scripts/surgery_engine.py --bx 26 --by 6 --t 25,2 \
  --seed seeds/w6x25_class2.json --size 29 --out surgery-m26.json --label m26single
# surgery-m26.json: 836,890 / 0 / 0 (published record reproduced)
python3 scripts/surgery_multi.py --bx 26 --by 6 --seed seeds/w6x24_class1.json \
  --out multi-c1-b26.json --label c1-b26 --sample-rejects 0.00012
# 3,304,086 / 0 / 0; repeat for the other 7 configs (bx 25/26 x 4 seeds)
python3 scripts/spotcheck_indep.py multi-c1-b26.json multi-c1-b26.rejects.jsonl
python3 scripts/surgery_multi_tamper.py --bx 26 --by 6 \
  --seed seeds/w6x24_class1.json --out tamper.json --label tamper
# self-board amendment runs (official records):
python3 scripts/surgery_multi.py --bx 23 --by 6 --seed seeds/w6x23_pub.json \
  --out multi-w23-b23.json --label w23-b23   # 2,437,566 / 6 / 6
python3 scripts/surgery_multi.py --bx 24 --by 6 --seed seeds/w6x24_class1.json \
  --out multi-c1-b24.json --label c1-b24     # 2,711,790 / 4 / 4
python3 scripts/surgery_multi.py --bx 24 --by 6 --seed seeds/w6x24_class2.json \
  --out multi-c2-b24.json --label c2-b24     # 2,711,790 / 1 / 1
python3 scripts/verify_witness_fromscratch.py output/witnesses-selfboard/*.json
python3 scripts/congruence_check.py   # writes output/congruence-selfboard.json
python3 output/historical-congruence/analyze_hist66.py   # amendment 3
```

## Historical-congruence closure (amendment 3, same later session)

Closes the amendment-1 disclosure gap ("K0808–K0811 historical witnesses
not machine-checked"). Deterministic analysis of published coordinates
only — no search, no WIN/LOSS verdict, bounds untouched
(M_{6,6} ∈ [26,495], frontier 6x26).

Inputs (`output/historical-congruence/hist66_cells.json`, cells verbatim
from the source artifacts with per-witness provenance):

- **10 published-coordinate historical (6,6) witnesses** (all 29 stones,
  one deficient row each): K0808 m=15; K0809 m=16; K0810 m=17, m=19;
  K0811 first batch m=15, 17, 18, 19, 20; K0811 second batch m=21.
- the 11 new kit witnesses and the 4 published frontier seeds.

Results (`output/historical-congruence/hist66_analysis.json`,
`run1.log`; determinism double `run2` byte-identical):

- **From-scratch re-verification (fresh verifier, exact integer
  arithmetic: pair-line walk + 3-point circle 4x4-determinant reduced to
  3x3, maximality via (q-1)-stone-curve blocking)**: 10/10 historical
  PASS, 11/11 new PASS (third independent pass), 4/4 seeds PASS.
- **Congruence (translation + D4 canonical form)**: new-vs-historical
  **0/110**, seed-vs-historical **0/40**, historical pairwise 10
  distinct classes, new pairwise 11 distinct (re-confirmed).
- **Span bound closes the coordinate-unpublished part**: K0808's
  (6,6) m=8..14 witnesses have no published coordinates; any 6xm config
  with m<=14 has span_x<=13, span_y<=5, while every new witness has
  span_x>=17, span_y=5; translation+D4 preserves the span multiset and
  span_y<=5<17 rules out swap alignment, so congruence is impossible.
  The 11 new witnesses are therefore non-congruent to the ENTIRE
  published (6,6) witness record (K0808–K0811 + K0815 + frontier
  seeds), completing their novelty claim.
- **Symmetric difference (min over D4 x translations)**: every new
  witness is at sd 26..32 (>=13 stone moves) from every historical
  witness; the 4 seeds at sd 26..32. Consistent with the large
  consecutive-width witness jumps measured across the family.
- **Bonus observation**: the historical record itself contains >=2
  distinct congruence classes at m=15 (K0808 vs K0811 first-batch),
  m=17 and m=19 (K0810 vs K0811 first-batch) — the SA control runs
  "29-stone (stone count matching K0808)" found different witnesses
  than the greedy/SAT runs at the same widths; the K0811 report's
  "一致" is a stone-count match, not coordinate identity (no error in
  the historical record).
- **Controls** (`controls.log`, all PASS): congruence positive
  (translate/H/V/HV/rot90/rot90+shift all collapse to the same
  canonical form), congruence negative (1-stone move differs), sd
  positive (H-image sd=0), verify negative (rm 1 stone -> unblocked;
  add 1 stone -> 6-stone line).

Verdict-stone bookkeeping: this amendment consumes no verdicts, makes
no absence claim, and does not touch the 11x11 empty board (UNKNOWN).
check.py/build.py not run (scheduled task, no PC access — standard
disclosure).

## 2-hop self-board census + 6x26 all-placement layer (amendment 4, same later session)

Declared in `research/log/2026-12-30-six-row-q6-2hop-census-allplacement-declaration.md`
(amendment 4 commit `ad6aedf5`). Official runs executed after the declaration;
192/192 byte-identical to the disclosed preliminary runs (96 scan outputs + 96
per-scan seed files). Driver: `scripts/run_amendment4.py`.

### (a) 2-hop self-board census (11 scans)

The complete two-edit neighborhoods of the 11 new witnesses on their own home
boards (6x23: 2,437,566 candidates/scan; 6x24: 2,711,790/scan). Results
(`output/witnesses-2hop/`):

- 289 witness finds (6x23: 269, 6x24: 20) -> **127 congruence classes at 6x23**
  (all 7 known re-found + **120 NEW**) and **8 at 6x24** (6/7 known re-found +
  **2 NEW**).
- All **122 new witnesses from-scratch verified** (122/122, exact integer
  verifier: pair-line walk + 3-point circle 4x4-determinant -> 3x3,
  maximality via (q-1)-stone-curve blocking; `witnesses_2hop.jsonl` carries
  rows/deficient-rows/span/canon-key per witness).
- **0 clashes** against all 34 reference canonical forms (K0815's 12 lists +
  10 historical + 15 known). New-witness spans 17..21 (6x23) / 21..22 (6x24),
  so the amendment-3 span bound (m<=14 exclusion) applies to all of them.
  Deficient rows: all 120 at 6x23 in row 1; 6x24 in rows 1/2 (K0815's ninth
  class, orbit {0,5}, unrelated).
- **Census impact**: 6x23 witness census >= 16 -> **>= 127 congruence
  classes**; 6x24 >= 7 -> **>= 9**. Lower bounds within the 2-edit reach of
  the known witnesses; NOT a closure (the 127 neighborhoods are unscanned).
- **Observation correction**: the amendment-1 "witness density thins toward
  the frontier (6/4/1/0)" was a 1-hop observation around the original seeds.
  The 2-hop census shows the 6x23 two-edit reach is DENSE (120 new witnesses).
  The m=25 self-board 1-hop isolation stands; "rear boards have sparse
  neighborhoods" does not generalize.

### (b) 6x26 all-placement layer (85 scans, complete negative)

All minx placements (minx = 0..26-width, excluding the already-published
shift-0 placement) of all 15 known witnesses, transplanted on 6x26
(3,304,086 candidates/scan). Mirrors (H/V/HV) are redundant: they preserve
witness-ness and map placements to placements, so minx enumeration is
complete up to board symmetry.

- **85/85 scans: safe-maximal 0, witnesses 0** (280,847,310 final states).
  Candidates formula-exact in every scan.
- U census: one uncovered cell per extra column, in the deficient row, at
  most one per column — **0 pattern violations across all 85 scans**
  (U sizes 1..7).
- Combined with the 15 published shift-0 scans: the two-edit neighborhoods
  of **every placement (up to symmetry) of every known (6,6) witness** are
  witness-free on 6x26 (100 placements, 330,408,600 states). Any 6x26
  witness is at edit distance >= 3 from every placement of every known
  witness. Local negative, not absence.
- **M_{6,6} in [26,495] unchanged, frontier stays 6x26.**

Out of scope (disclosed): self-board scans of the 122 new witnesses
(3-hop), their 6x26 transplant scans, and any closure claim.

Verdict-stone bookkeeping: no verdicts consumed, no absence claim, 11x11
empty board untouched (UNKNOWN). check.py/build.py not run (scheduled
task, no PC access — standard disclosure).
