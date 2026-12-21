# n11 pin-horizon forward side batch 7 RECLAIM claim (2026-12-14 long-term lane session 1744z, ~18:12Z)

## Orphan evidence (45-min threshold passed)

The 1620z session claimed batch 7 (commit 732867d28, 17:25:19Z,
claim-before-measure) for the six obligations r36064==r2094,
r10559==r1499, r30048==r2081, r54025==r2101, r27537/r39956==r2255
(3-member group), and its hosting container died in the same reset
wave that killed the four lane drivers (reclaimed by the 1731z
session at 17:36:44Z). The bank
`_n11-pinhorizon7-side-1620z-20261214-bank` is EMPTY (no measure.log,
no raws; the resume-safe driver writes measure.log within its first
second, so the driver never started). No kit, no further commits from
the owner session since 17:25:19Z. The 45-min threshold (18:10:17Z)
has passed with zero bank activity; this session reclaims the batch
per the orphan-reclaim precedent (batch-4: 3431f9ca; esc4725:
876f21f9).

## Pre-measure verification (this session, machine-checked)

- All five partner ledgers re-read from the lane raws on the
  knowledge mount this session (all gate 4/4 node-exact + third A/B
  pair-identical @15M):
  - r2094 (212th-class23960): gate `103,0,15000000,2,2636256`; third
    2 nodes=3000839 secondary=1740770 ttOverwrites=41247
  - r1499 (168th-class11490): gate `96,0,15000000,2,2642909`; third
    2 nodes=3017063 secondary=1725055 ttOverwrites=40743
  - r2081 (212th-class23960): gate `90,0,15000000,2,2654298`; third
    2 nodes=2989764 secondary=1785203 ttOverwrites=37355
  - r2101 (212th-class23960): gate `102,0,15000000,2,2667932`; third
    2 nodes=3031034 secondary=1756075 ttOverwrites=40881
  - r2255 (173rd-class6203): gate `86,0,15000000,2,2688370`; third
    2 nodes=3040151 secondary=1803822 ttOverwrites=40472
  All values identical to the 1620z claim pins (732867d28).
- Dup groups re-derived from the pinned worklist (sha256
  202992f5... re-verified) by string-exact lo:hi grep: four groups
  exactly-2-member, one group 3-member (r2255+r27537+r39956, all
  s5_index 216782) — measuring both unmeasured members closes the
  whole group (r2198 precedent, batch 5).
- None of the six target rows has any raw in any side bank on the
  mount (0 hits per row).
- Binaries re-pinned from `_n11-212th-class23960-lane` (a partner
  lane): host_bin `36542394eb3f7ab0...`, third_impl.js
  `08ea958f...` (fleet pins; cross-verified against the 154th and
  173rd lane copies).

## Protocol (identical to the series)

Gate 4 independent fresh-cold passes @15M node-exact on replay
fields 4-8; third pinned third_impl.js A/B pair @15M node-identical
on fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output is a hard error,
never INDET) and RESUME-SAFE. Expected partner ledgers pinned
verbatim in the driver; IN-DRIVER GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH checks; PINHZ_CONFLICT logged without aborting
remaining rows. Bank on the knowledge mount:
`_n11-pinhorizon7-reclaim-1744z-20261214-bank`. Driver staged at
`_n11-pinhorizon7-reclaim-1744z-20261214-prep/measure_pinhz7r.sh`.

## CPU disclosure

One single-threaded nice-19 measurement process in this container,
started after the 1731z batch-8 driver completes its final row (its
last row r54221 gate completed 18:09:59Z). Fleet: 3 remaining lane
drivers (lane5596 completed 18:00:13Z) + the 1808z batch-9 driver +
this driver = transiently 5 single-threaded nice-19 processes, back
to 4 at batch end; within the guideline.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).
