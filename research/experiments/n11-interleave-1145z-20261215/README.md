# n11-interleave-1145z-20261215 (INTERLEAVE, K2398)

Long lane 1145z, 2026-12-15.  Closes K2390 next-task (b) /
K2396 next-task (d): the structure of the closed-pair
over-walk of the sign-split walks, and the interleaved
sign-split walk family as a walk-order candidate.  Reuses the
K2396 kit (exc_rule.py) parts A..L verbatim (all published
pins reproduce: part-I walk totals / term-type costs, part-J
features, part-K lattice, fold-back, exception curves, the
K2396 EXC-RULE part L) and adds part M.

Numbering note: the (1/2) commit message carries K2397
because a parallel session (EXC-KCURVE, 1115z) claimed
K2397 in the same window (its (1/2) 095ba2e3ec is the
parent of this kit's (1/2) 6040db224c).  Per the 0330z
renumbering precedent the later publisher yields, so this
kit is published as K2398.  No published output file
carries a K number; the script docstring says "K2397 kit
(provisional number)" and is left unchanged so that it
stays byte-identical to the three verified runs
(sha256 c04d78df...).

## Contents

- `scripts/interleave.py` (330,327 B): parts A..L verbatim +
  part M.  stdlib only, no floats, no randomness beyond the
  disclosed fixed-seed LCG of the census positions.
- `output/interleave-log.json` (1,085,556 B): full log
  including `part_m`.
- `output/run{1,2,3}.{log,err}`: three verification runs.
- `MANIFEST-sha256`: sha256 of every kit file.

## Verification

- `INTERLEAVE_OK checks=16426253 failures=0` in all three
  runs.
- Three runs byte-identical: run log sha256
  `adf5e2175dfcfa6a1ad6ba70ef38b209bee51665c281a2d8990fa6ba04f54993` (all three), JSON sha256
  `119ab99d3286c08c7edd539ce664c0c535582ade526b39283291ccffc30b1bfe`, stderr empty.  ~290 s/run.

Part M re-runs the part-I census loop (same walks, same 229
positions, same order), recomputes the five published walks
(merged / SS-NF / SS-PF / HYB-NF / HYB-PF) and pins every
aggregate against part I of the same run (walk totals, NONE
count, per-term-type costs and counts for merged and both
hybrid walks).  Per-pair soundness of the five walks is
re-verified by the same per-pair checks part I runs on the
same pairs; the interleave walks carry their own per-pair
checks (closed agreement with merged, `verify_cert` on every
interleave-closed pair, extremes agreement on non-closed
pairs, term type in {closed, certified}).

## Design

- **M1 RE-PIN**: the five walk families recomputed and
  pinned to part I (same run).
- **M2 INTERLEAVE-K WALK**: the sign-split sublists are
  walked in alternating chunks of k r4-classes (first chunk
  side = neg or pos), with per-side suffix fin bounds, class
  boundaries charged once (no double charge at switches), one
  bcheck after each extreme update, certified when both sides
  finalize, closed when the scanned extremes cross, and no
  re-walk of the final side.  Swept over
  k in {1,2,4,8,16,32} x first in {neg,pos} on all 28,682
  NONE pairs.  Soundness per pair: closed agreement with
  merged (same closed set), certificate verification on
  every closed pair, extremes agreement on non-closed pairs.
- **M3 CLOSED STRUCTURE**: the closed-pair over-walk of the
  hybrid walks decomposed by phase-1 depth.  `hyb_phase1_cost`
  is an exact mirror of the hybrid walk accounting restricted
  to phase 1 (before either side finalizes), machine-checked
  as a prefix of the hybrid walk (fin reason: ph1 <= u_hyb;
  term reason: ph1 == u_hyb).  Also: over-walk histograms
  (best-side and nf), per-dm2 / per-(dm2,d2bucket) / per-g /
  per-wk strata of the closed pairs, and the fraction of
  closed pairs whose phase-1 cost alone exceeds the merged
  closure cost.
- **M4 WALK-FAMILY FLOOR**: per-pair min over the 17 walk
  variants (5 published + 12 interleave), the hindsight
  upper bound of walk-order adaptation inside this family.
- **M5 EXT5 MENU**: the 12 interleave candidates added to
  the part-I per-dm2 and per-(dm2,d2bucket) menus.
  Part I stores only the totals of the extended4 menu (its
  cap/tight candidates were never chosen), so the extended2
  table is used as the ext4 base; the equality
  ext2 == ext3 == ext4 totals is machine-checked at both
  groupings before use (disclosed).

Two development bugs were found and fixed before the
verified runs, both caught at run time with no false PASS
possible: a missing `nonlocal` on the interleave best/floor
accumulators (UnboundLocalError), and the M5 KeyError on the
non-stored `extended4` per-group tables (replaced by the
machine-checked ext2 table as above).

## Headline results

All costs are NONE-side walk totals over the same 28,682
NONE pairs (229 positions, 568,836 pairs, 126,518
level-1-UNRESOLVED, tests 1,021,162; merged walk total
1,541,607 = published pin).

1. **Interleave-k curve (M2)**: monotone in k; the best
   single order in the family is first=pos, k=1:
   **1,328,980 (-212,627, -13.79% vs merged)**.  neg/1
   1,329,521; k=2 ~1.343M, k=4 ~1.443M, k=8 ~1.661M,
   k=16 ~1.845M, k=32 ~1.900M (converging to the hybrid
   walks, HYB-NF 1,869,703).  Fine-grained alternation is
   the good regime; coarse alternation degenerates toward
   the sequential hybrid walk.
2. **Where the gain comes from**: the -212,627 decomposes
   exactly (machine-summed) into merged-certified pairs
   -153,647 (579,449 vs 733,096), merged-exhausted pairs
   -154,203 (248,053 vs 402,256), merged-closed pairs
   +95,223 (501,478 vs 406,255).  The interleave walk never
   exhausts: it closes the same 22,999 pairs as merged
   (per-pair agreement checked) and certifies 5,683 pairs,
   including all 739 pairs that merged exhausts.  k=1 is a
   single order that behaves like merged on closed pairs and
   like the hybrid walks on certified/exhausted pairs.
3. **Closed over-walk structure (M3, closes K2390(b) /
   K2396(d))**: the hybrid closed over-walk (best-side
   955,314 vs merged 406,255, +549,059 over 22,999 closed
   pairs) is a **phase-1 depth phenomenon**: phase 1 alone
   costs 885,876 (nf) / 890,605 (pf), i.e. 84.2% / 84.5% of
   the one-sided hybrid closed cost (1,051,558 / 1,054,139),
   and 2.18x merged's entire closure cost.  On 18,159 (nf) /
   18,194 (pf) of 22,999 closed pairs (79.0% / 79.1%),
   phase-1 alone already exceeds the merged closure cost.
   The final-side re-walk is the smaller (~16%) remainder.
4. **ext5 menu (M5)**: **flips = 0 at both groupings**;
   ext5 == ext4 == 2,554,209 (per-(dm2,d2bucket)) /
   2,712,834 (per-dm2).  Every group's already-chosen
   candidate dominates every interleave variant's group sum.
   The published sound menu is unchanged: the interleave
   family's global gain is already captured by per-group
   selection (merged on closed-heavy groups, hybrid on
   certified/exhausted-heavy groups).
5. **Walk-family floor (M4)**: per-pair min over the 17
   variants = **1,122,179**, 27.2% below merged and 15.6%
   below the best single order (1,328,980); interleave-only
   hindsight 1,248,120 (-19.0% vs merged).  This is the
   hindsight bound for any walk-order adaptation inside the
   17-variant family; the per-group menus realize part of it
   (ext4 route none-cost <= 1,328,980 by the flips=0
   inequality), the rest would need finer (per-pair)
   walk-order selection.

## Epistemic status

All measurements are proof-accounting on the same disclosed
synthetic census (229 positions, 568,836 pairs, 126,518
level-1-UNRESOLVED, BOTH 34,847 / ONE 62,989 / NONE 28,682;
tests 1,021,162).  Walk costs are bcheck counts of sound
certification schedules; no verdict is consumed and no
position is decided.  The 11x11 empty board remains UNKNOWN;
nothing here changes that.  check.py / build.py not run (no
repo checkout; disclosed convention for this lane).  mount
(bank / ledger / df-pn environment) unreachable from the
scheduled-task sandbox.
