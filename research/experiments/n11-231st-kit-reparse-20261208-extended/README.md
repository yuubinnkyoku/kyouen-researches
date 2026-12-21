# n11 231st kit re-parse EXTENDED addendum: worklist-side dupkey re-derivation, concat-sha, mount-anchor raws (race vs 18a881b5 disclosed; all checks PASS, REPARSE_BAD=0)

Experiment date: 2026-12-08 (~16:41-17:05Z long-term-lane session).
Subject: `research/experiments/n11-class23966-segment-2111-2165-battery-two-hundred-thirty-first-host/`
(class-23966 closeout kit, published 15:45-15:47Z).

**Race disclosure**: a parallel session (16:43Z) published the first
independent re-parse of this kit at 16:55:10Z (commit 18a881b5,
`n11-231st-kit-reparse-20261208/`, ALL PASS). This session's
re-parse was performed independently and concurrently (fetch-back
started 16:41Z, before their publication appeared on main); per the
229th-kit precedent this is published as an EXTENDED addendum, not a
duplicate. The two runs agree on every overlapping claim (70/70 sha
pins, 55/55 verdicts 1 WIN r2142 / 54 LOSS / 0 INDET, two-impl
55/55, node sums 260,073,338 / 301,895,094, max decisive
9,997,338 @r2157 both impls, k18cal pins, 3/3 dupkey anchors
node-exact, r2164=r77 first measurement) — an unplanned
double-verification of the kit.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. nodes/wall_s are df-pn bookkeeping.**

## What THIS addendum adds beyond 18a881b5 (all machine-checked)

1. **Dupkey pairing re-derivation from the pinned probe worklist
   itself** (not from the kit README or input CSVs alone): the
   mount's probe-worklist.csv sha256
   `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
   verified byte-exact against the kit pin, then all 63,759 rows
   string-compared on key lo:hi:
   - intra-segment (2111-2165) dup groups: **0**;
   - cross dups vs rows 1..2110: **exactly 4** [(2142,2054),
     (2153,961), (2161,2108), (2164,77)];
   - forward dups: **exactly the 17 pairs** in the kit README
     (r23916=r2134, r30042=r2136, r30812=r2125, r31459=r2120,
     r36059=r2150, r40264=r2130, r40487=r2148, r40592=r2163,
     r44417=r2135, r48460=r2121, r52561=r2162, r54020=r2155,
     r54104=r2124, r54242=r2165, r54435=r2149, r54530=r2132,
     r56434=r2131).
   The kit's dupkey bookkeeping section reproduces in full from
   the primary source.
2. **Segment composition from the worklist**: serving_class 23966
   uniform 55/55; boundary rows 2110=23960 / 2166=1016; legal
   range 92..110 — all match the kit README.
3. **raw-gate-passes concatenation sha256**: part1+part2 direct
   concatenation = `327a4578cfeb4b7713d5e676df67b43739824ea7136567119637032b7d19e0cd`,
   exact match to the README's pinned concat claim.
4. **Anchor partners verified against the knowledge-mount lane
   raws directly** (prior lanes' results CSVs on the mount, not
   the 231st kit's own restatement): r2054 from the 22637 lane,
   r961 from the 23482 lane, r2108 from the 23960 lane — all
   node-exact PASS; r77 confirmed absent from every lane results
   CSV on the mount (first measurement, no obligation).
5. **Determinism**: two consecutive runs of this session's parser
   byte-identical (cmp), exit 0 both.

## Overlapping checks (independently reproduced, in agreement)

70/70 MANIFEST sha256 pins byte-exact after get_file_contents
fetch-back (resource-text extraction; placeholder heuristic not
used); 55/55 verdicts re-derived from raw transcripts with an
independent parser (`reparse_231.py`, written fresh, no code shared
with assemble_lane23966.py); gate 4/4 passes per row node-exact
(wall_s excluded), all budgets 15M (all-15M segment); third A/B
pair-identical 55/55; WIN detail r2142 gate WIN @8,197,596 + third
WIN @9,723,098; k18cal chain pins; queue.txt 55 rows.

REPARSE_BAD=0. With the kit assembler, the 15:29Z preverify
(360693fe), the 16:43Z re-parse (18a881b5), and this addendum, the
class-23966 segment has four independent machine agreements.

check.py / build.py not run (no repo checkout in sandbox; n11-lane
convention). No knowledge item created or changed.
