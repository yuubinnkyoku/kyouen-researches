# n11 pin-horizon batch 39 (cross-cap) kit (0333z, 2026-12-16)

Fourth cross-cap closure batch: both far rows of the next-cheapest
remaining cross-cap group (the r1749 group, partner gate 14,876,707),
closed by measuring each far row at the partner's exact cap
structure. Produced by the 0315z long-lane session (continuation,
same session as batch 38). Claim (before measure):
research/log/2026-12-16-n11-pinhorizon39-crosscap-claim-0333z.md
(commit 9b29d39f, 2026-12-16T03:33:10Z; measurement START 03:33:25Z).

Batch 37 (r8793==r1632, r43784==r1033) is claimed by the parallel
0253z continuation (00593845) and is NOT touched by this batch.
Batch 38 (the r740 group) was claimed and closed by this session
(25501e7f, kit research/experiments/n11-pinhorizon38-crosscap-0322z
-20261216/).

## Contents

- output/ - bank copy at completion: measure.log + 2 rows x 13 files
  (gate pp1-4 .out/.err @15M, .done, .gate.fields4-8, third A/B @30M,
  .third.done). 27 files.
- input/ - per-row input.csv (driver-written originals) + worklist
  lines for each far row.
- scripts/measure_pinhz39.sh - the driver (deterministic adaptation of
  the batch-38 driver, sha256
  3e25e98ae733ae329cd29db8a0429e5c7ea1b123bd6fd4751be8c6ea64a47e25:
  BANK/WORK constants, PINHZ39 tags, batch-39 row table; cross-cap
  protocol unchanged; sha256
  371eef5c313dc3e464f327e9a4f9131a1d19aaa9ddfbaf5675b79856dbd15e6b).
- scripts/verify_pinhz39.py - the verifier. Primary sources only
  (kit output, partner lane raws re-read from the knowledge mount,
  pinned worklist, driver). PINHZ39_OK checks=75 BAD=0, run 3x
  byte-identical, stderr empty.
- MANIFEST-sha256 - sha256 of every file above (MANIFEST itself
  excluded).

## Results (measure.log, partner ledger re-read from lane raws)

- r39243 == r1749 (key 1155314041908887552:132, legal 91): gate 4/4
  @15M node-exact result=1 nodes=14,876,707 (partner match); third
  pair @30M node-identical result=1 nodes=17,710,573 (partner match,
  fields 3-8,10-).
- r56312 == r1749 (same key, legal 91): gate 4/4 @15M node-exact
  result=1 nodes=14,876,707 (partner match); third pair @30M
  node-identical result=1 nodes=17,710,573 (partner match).
- PINHZ39_CONFLICT 0; no NOT_NODE_EXACT / PAIR_MISMATCH / HARD_ERROR
  findings. PINHZ39_DONE (2 rows), single invocation rc=0, no
  resumes. Total wall time 03:33:25 - 03:40:59 UTC (7 min 34 s for
  both rows including 8 gate passes and 4 third runs).

## Protocol notes

- Cross-cap extension of the dup-pin standard (b36/b38 precedent):
  the far row is measured at the partner's cap structure (gate @15M,
  third @30M). The verification standard is unchanged: node-exact
  agreement with the partner ledger on every compared field.
- The r1749 group is a 3-member group (partner + two far rows); this
  batch closes the whole group (group-complete).
- Fleet pins: host_bin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
- Both far rows UNSTAGED (no lane directory for serving classes
  5363 / 5383; no markers anywhere on the mount before this batch,
  per the 03:15:18Z walk snapshot).

## Disclosure

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch. result=1/2 is a per-row df-pn gate result, not a board
  verdict. No win/loss claims are made.
- The 11x11 empty board remains UNKNOWN.
