# n11 pin-horizon batch 36 (cross-cap) kit (0250z, 2026-12-16)

First cross-cap closure batch: three exactly-2-member cross-cap groups
from the X5R36 open set, closed by measuring each far row at the
partner's exact cap structure. Produced by the 0145z long-lane session
continuation. Claim (before measure):
research/log/2026-12-16-n11-pinhorizon36-crosscap-claim-0250z.md
(commit a921473f, 2026-12-16T02:35:07Z; measurement START 02:35:30Z).

## Contents

- output/ - bank copy at completion: measure.log + 3 rows x 13 files
  (gate pp1-4 .out/.err @15M, .done, .gate.fields4-8, third A/B @30M,
  .third.done). 40 files.
- input/ - per-row input.csv (r16166 regenerated printf-style after an
  environment reset; r36032/r54199 are the driver-written originals) +
  worklist lines for each far row.
- scripts/measure_pinhz36.sh - the driver (deterministic adaptation of
  the published b34 reclaim driver: BANK/WORK constants, PINHZ36 tags,
  third stage moved to the partner third cap 30M, batch-36 row table;
  sha256
  edfd00cfe1c6ce370bb523e4a81c36818f5631d4f5bfa42a2015e0d38ebc1fa9).
- scripts/verify_pinhz36.py - the verifier. Primary sources only (kit
  output, partner lane raws re-read from the knowledge mount, pinned
  worklist, driver). PINHZ36_OK checks=107 BAD=0, run 3x byte-identical,
  stderr empty.
- MANIFEST-sha256 - sha256 of every file above (MANIFEST itself
  excluded).

## Results (measure.log, all partner ledgers re-read from lane raws)

- r16166 == r1020 (key 1152956688978936832:2267742732288, legal 88):
  gate 4/4 @15M node-exact result=1 nodes=13,472,132 (partner match);
  third pair @30M node-identical result=1 nodes=16,135,900 (partner
  match, fields 3-8,10-).
- r36032 == r2037 (key 1152925902921797632:16, legal 103): gate 4/4
  @15M result=2 nodes=13,531,166 (partner match); third pair @30M
  result=2 nodes=16,219,979 (partner match).
- r54199 == r2055 (key 1152921504675004416:34359739392, legal 108):
  gate 4/4 @15M result=2 nodes=13,664,306 (partner match); third pair
  @30M result=2 nodes=15,999,731 (partner match).
- PINHZ36_CONFLICT 0; no NOT_NODE_EXACT / PAIR_MISMATCH / HARD_ERROR
  findings. PINHZ36_DONE (3 rows), final invocation rc=0.

## Protocol notes

- Cross-cap extension of the dup-pin standard: the far row is measured
  at the partner's cap structure (gate @15M, third @30M). The
  verification standard is unchanged: node-exact agreement with the
  partner ledger on every compared field. The strict same-cap
  criterion (X5R35/X5R36) had excluded these groups from the cheap
  qualifying set only because the partner ledger spans two caps.
- Fleet pins: host_bin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
- Resume history (disclosed): the measurement spanned 4 driver
  invocations - (1) bash timeout at 295s mid-r36032 gate; (2) a Koyeb
  container death mid-r36032 third.A (r36032.third.A.30000000
  completed before the death and was accepted by the resume check,
  then verified node-identical against the fresh third.B of the next
  invocation, i.e. cross-run reproducibility); (3) a 265s-deadline
  invocation completing r36032; (4) final invocation completing r54199
  and PINHZ36_DONE, rc=0. The environment reset also destroyed the
  session WORK dir; the driver was reconstructed deterministically
  from the published b34 driver (blob SHA 854a254b) with the same
  patch pipeline and verified against the recorded sha256 pin before
  resuming.
- r16166.input.csv is a printf-style regeneration (the original was
  lost with the WORK dir; deterministic single line, verified by the
  verifier against the driver's row table).

## Disclosure

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch. result=1/2 is a per-row df-pn gate result, not a board
  verdict. No win/loss claims are made.
- The 11x11 empty board remains UNKNOWN.
