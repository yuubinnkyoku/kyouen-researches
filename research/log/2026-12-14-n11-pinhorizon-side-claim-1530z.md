# n11 pin-horizon forward side measurement claim (2026-12-14 long-term lane session 1530z, ~15:33Z)

This session (same container as the 1505z session; lane5596 driver
observed alive at 15:31Z on r2397) claims a 3-row forward side
measurement batch that discharges, ahead of their class lanes, three
cheap future pin obligations selected from the 1515z dup-audit
pin-horizon decomposition (kit 454bcc55 / addendum 49d56e5a,
`output/pin-horizon.json`). Each target row is the UNMEASURED member
of an exactly-2-member duplicate-key group of the pinned probe
worklist whose partner is already measured; measuring the unmeasured
side now turns three "partial" dup groups into fully cross-checked
groups (verdict agreement AND node-exactness), without waiting for
the far-future class lanes 30563 / 16457 / 9211.

## Pre-claim verification (this session, machine-checked 15:29-15:32Z)

- Pinned worklist `probe-worklist.csv` sha256
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
  (copy in `_n11-230th-class5596-lane/input/`), 63,758 rows /
  59,962 unique keys — census totals reproduced.
- Dup groups re-derived by python csv STRING comparison (not awk
  numeric; 2^53 lesson), each exactly 2 members:
  - r52025 == r1065 — key `1152921505143718016:1081344`, s5_index
    903040, legal 81, serving classes 30563 / 30565
  - r19133 == r1029 — key `1153202980120428544:1081344`, s5_index
    552626, legal 82, serving classes 16457 / 30565
  - r3625 == r1416 — key `6341068344057135104:65536`, s5_index
    193734, legal 84, serving classes 9211 / 5160 (third backward
    pin of class 9211, first enumerated by the 1515z audit DOC-NOTE)
- Partner ledgers re-read from the knowledge mount this session:
  - r1065 (160th-class30565 lane): gate 4/4 node-exact
    `81,0,15000000,2,791879`; third pair-identical result=2
    nodes=915860 secondary=486031 ttOverwrites=0 @cap 15M
  - r1029 (160th-class30565 lane): gate 4/4 node-exact
    `82,0,15000000,2,546705`; third pair-identical result=2
    nodes=630003 secondary=342125 ttOverwrites=0 @cap 15M
  - r1416 (167th-class5160 lane): gate 4/4 node-exact
    `84,0,15000000,1,4005442`; third pair-identical result=1
    nodes=4619627 secondary=2659785 ttOverwrites=647428 @cap 15M
- Source lane binaries re-pinned from `_n11-160th-class30565-lane`
  (the partner lane itself): bin/host_bin
  `36542394eb3f7ab0...`, third/third_impl.js `08ea958f...`
  (fleet pins).

## Measurement design (claim-before-measure)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8; third = pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps exactly (15M / 15M). HARDENED (1215z lesson:
empty/short/corrupt output is a hard error, never INDET) and
RESUME-SAFE (done rows/passes/sides skipped). The expected partner
ledgers above are pinned verbatim in the driver; agreement is checked
IN-DRIVER (GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH) and any
disagreement is logged as PINHZ_CONFLICT (dup-pin conflict candidate;
WIN/LOSS conflict must be flagged at assembly) without aborting the
remaining rows. Bank: `_n11-pinhorizon-side-1530z-20261214-bank` on
the knowledge mount.

## CPU disclosure

Fleet at claim time: lane4725 / lane6239 / lane8247 (1455z container)
+ lane5596 (this container) = 4 single-threaded drivers, within the
~4-parallel guideline. This batch adds a 2nd single-threaded process
in THIS container for its duration; expected cost is small (partner
gate nodes 0.55M / 0.79M / 4.0M, third nodes 0.63M / 0.92M / 4.6M,
i.e. minutes, nice 19). Fleet-wide this is briefly 5 processes, back
to 4 at batch end; no lane is preempted or modified.

## Epistemic status (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; nodes are ledger
counts. All rows remain adoption-pending scratch; verdicts are NOT
consumed here; WIN/LOSS adjudication is chain-owner-only. Harvest,
kit publication and third-party xcheck follow in a later session per
the side-kit convention.
