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

## Honest disclosures

- Preliminary runs (engine build, calibration, unit tests, positive
  controls, the 8 main enumerations, determinism, spot-check, tamper)
  happened BEFORE the declaration was pushed; the declaration discloses
  this, and ALL record runs published in this kit (calibration, mains,
  determinism pair, spot-check, tamper, unit, controls) were re-executed
  AFTER the declaration commit `0b2252a0` (2026-12-30T20:16-20:21Z).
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
```
