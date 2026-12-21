# n11 s5 cross-row sharing A/B: fresh-cold near-optimal on a maximum-overlap batch; 11x11 UNKNOWN (2026-12-03)

Long-lane session (parallel to the class-16131 measurement hosts). The 87th host published the
r428-end pin closure at 16:53Z (commit `e2b01594`) while this session ran, so this session
deliberately took the non-intersecting design/measurement question: **how much would cross-row
cache sharing actually save on the s5 measurement lane?** The solver ships two unused sharing
mechanisms (`--exact-replay-share-tt`, `--exact-share-layer=N`) that appear nowhere in the lane
history; if either had cut batch cost by a large factor, it would have been the highest-value
structural change available (task priority 5: improve shared-TT usage based on measurements).

## Environment (published pins only)

- zig 0.13.0 (d45312e6...), trio `9193f5b6` / `5976935d` / `2e36d694` (n85 kit copies,
  sha-verified), `zig c++ -std=c++20 -O2`.
- k18 anchor calibration: result 2, nodes 2,794,769, 2 runs byte-identical, raw sha256
  `04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12` = the lane's published k18
  gate raw sha (04975a19...).
- Batch: 10 published class-16131 rows (r386, r387, r388, r392, r397, r400, r406, r408, r411,
  r417), all pairwise sharing the same 4-stone base (246/406 candidate pairs at exactly 4 shared
  stones), 4 WIN / 6 LOSS, all 15M-decisive, published fresh-cold total 56,548,773 nodes.
  5-row prefix batch (r386, r387, r388, r392, r397) for layer-7/8 runs.

## Results (all 2x determinism-verified, node-identical per config; no conflict throw; rc=0)

| config | mechanism | batch | total nodes | ratio vs fresh |
|---|---|---|---|---|
| A | fresh-cold (lane standard) | 10 rows | 56,548,773 | 1.0000 (10/10 == published) |
| B | shared TT across rows | 10 rows | 56,565,136 | 1.0003 |
| C | shared layer = 6-stone verdicts | 10 rows | 54,170,385 | 0.9579 |
| D | shared layer = 7-stone verdicts | 5 rows | 25,459,912 | 0.9563 |
| E | shared layer = 8-stone verdicts | 5 rows | 25,926,048 | 0.9738 |

- Config A reproduced **all 10 published row values exactly** — an independent-host reproduction of
  the published r386..r417 subset (fourth environment), on top of this study's own gates.
- Verdict agreement with published values: 10/10 (B), 10/10 (C), 5/5 (D), 5/5 (E). No new verdict.
- Qualitative find: under layer 6, **r417 finished in 1 node** — its sorted-first child is the
  common 6-stone child `base+{c417,c411}` already solved LOSS during r411's run, so the AND-node
  root returns LOSS immediately (published fresh cost 1,269,279 nodes). The layer map stayed tiny
  (360 entries after 10 rows; 717 at layer 7; 11,806 at layer 8).

## Interpretation

1. **Cross-row sharing buys single-digit percent, not a factor.** Best mechanism ~4.2-4.4%
   (layers 6/7); full-TT sharing 0% (solved-verdict reuse offset by DFS-order changes: r397 0.945x
   vs r400 1.036x). The lane's fresh-cold discipline is within ~5% of the best shared
   configuration on a maximum-overlap batch, so shared-cache batch infrastructure is not worth its
   determinism cost. This closes the design question with numbers.
2. **Why the overlap does not pay:** same-base s5 roots only share descendants from 6 stones on,
   and both searches rarely reach *and* solve the same positions (layer-6 hits 0-7 per row).
   Each hit saves a whole subtree (r417 is the extreme), but hits are too rare to compound.
3. The layer mechanism itself is sound and cheap (conflict-throw, tiny maps); a persistent
   6-stone verdict store could occasionally answer a row in ~1 node, but the measured ~4% batch
   saving does not justify new persistent infrastructure.

## Limits

One batch, one 4-stone base family, class 16131, 15M-decisive rows only; escalation rows
(30M/60M) unmeasured. B/C/D/E node counts are configuration-specific and not comparable to the
lane's published per-row values. Nothing here adjudicates, adopts, or consumes any verdict.

## Publication

- Experiment kit: `research/experiments/n11-s5-cross-row-sharing-ab-20261203/`
  (inputs 3, outputs 13 incl. analysis.json, scripts/analyze.py with all gates, MANIFEST-sha256).
- K item: K1611 (computation, computed).
- Standard 11x11 empty board, 19 central-reply roots, two-stone roots, S2, and all closure
  classes (16131 included) remain UNKNOWN at every point of this session. nodes/wall_s are
  bookkeeping. check.py/build.py not run (no full repo tree in this sandbox; customary
  disclosure).
