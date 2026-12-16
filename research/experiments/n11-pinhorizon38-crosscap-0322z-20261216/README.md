# n11 pin-horizon batch 38 (cross-cap) kit (0322z, 2026-12-16)

Third cross-cap closure batch: both far rows of the cheapest
remaining cross-cap group (the r740 group, partner gate 13,844,050),
closed by measuring each far row at the partner's exact cap
structure. Produced by the 0315z long-lane session. Claim (before
measure): research/log/2026-12-16-n11-pinhorizon38-crosscap-claim-0322z.md
(commit 25501e7f, 2026-12-16T03:21:49Z; measurement START 03:22:07Z).

Batch 37 (the two exactly-2-member single-far-row groups r8793==r1632
and r43784==r1033) was claimed by the parallel 0253z continuation at
03:21:13Z (00593845) and is NOT touched by this batch.

## Contents

- output/ - bank copy at completion: measure.log + 2 rows x 13 files
  (gate pp1-4 .out/.err @15M, .done, .gate.fields4-8, third A/B @30M,
  .third.done). 27 files.
- input/ - per-row input.csv (driver-written originals) + worklist
  lines for each far row.
- scripts/measure_pinhz38.sh - the driver (deterministic adaptation of
  the published b36 cross-cap driver, sha256
  edfd00cfe1c6ce370bb523e4a81c36818f5631d4f5bfa42a2015e0d38ebc1fa9:
  BANK/WORK constants, PINHZ38 tags, batch-38 row table; cross-cap
  protocol unchanged; sha256
  3e25e98ae733ae329cd29db8a0429e5c7ea1b123bd6fd4751be8c6ea64a47e25).
- scripts/verify_pinhz38.py - the verifier. Primary sources only
  (kit output, partner lane raws re-read from the knowledge mount,
  pinned worklist, driver). PINHZ38_OK checks=75 BAD=0, run 3x
  byte-identical, stderr empty.
- MANIFEST-sha256 - sha256 of every file above (MANIFEST itself
  excluded).

## Results (measure.log, partner ledger re-read from lane raws)

- r30418 == r740 (key 1152921505160503296:32768, legal 78): gate 4/4
  @15M node-exact result=1 nodes=13,844,050 (partner match); third
  pair @30M node-identical result=1 nodes=16,695,205 (partner match,
  fields 3-8,10-).
- r49628 == r740 (same key, legal 78): gate 4/4 @15M node-exact
  result=1 nodes=13,844,050 (partner match); third pair @30M
  node-identical result=1 nodes=16,695,205 (partner match).
- PINHZ38_CONFLICT 0; no NOT_NODE_EXACT / PAIR_MISMATCH / HARD_ERROR
  findings. PINHZ38_DONE (2 rows), single invocation rc=0, no
  resumes. Total wall time 03:22:07 - 03:29:22 UTC (7 min 15 s for
  both rows including 8 gate passes and 4 third runs).

## Protocol notes

- Cross-cap extension of the dup-pin standard (b36 precedent): the
  far row is measured at the partner's cap structure (gate @15M,
  third @30M). The verification standard is unchanged: node-exact
  agreement with the partner ledger on every compared field.
- The r740 group is a 3-member group (partner + two far rows); this
  batch closes the whole group (group-complete).
- Fleet pins: host_bin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
- Both far rows UNSTAGED (no lane directory for serving classes
  31584 / 31328; no markers anywhere on the mount before this batch,
  per the 03:15:18Z walk snapshot in the b36 xcheck evidence).

## Disclosure

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch. result=1/2 is a per-row df-pn gate result, not a board
  verdict. No win/loss claims are made.
- The 11x11 empty board remains UNKNOWN.
