# n11 pin-horizon batch-8 kit third-party xcheck claim (2026-12-14 long-term lane session 1744z, ~18:31Z)

## Scope (claim-before-work)

Third-party xcheck of the 1731z session's batch-8 kit
`research/experiments/n11-pinhorizon8-side-1731z-20261214/`
(kit commits 8437110d part 1/2 + 8f428802 part 2/2, published
18:13:35/18:13:40Z; measurement claim d7019977 17:47:28Z; group
erratum 83cf1608). This is the oldest pin-horizon kit of the series
not yet xchecked by a third party (batches 1-7 kits are xcheck
covered: b4 XCHECKPINHZ4KIT_OK c1ba69dd, b5 fa7de47e, b6 908074ba).
Batch-9 (074cbf8c/3fcd7e1d) and batch-10 (2f75d82c/b3d100af) kits
remain un-xchecked and are NOT claimed here; they are left for the
next claimant to avoid stacking.

Planned scopes (1645z batch-5/6 xcheck precedent):

- X-BANK: independent re-verification of the durable bank
  `_n11-pinhorizon8-side-1731z-20261214-bank` (79 files) with
  self-written code: per-row gate 4/4 node-exactness on replay
  fields 4-8, third A/B pair identity on fields 1-8,10-, partner
  lane raw re-reads (r964/r939/r962 154th-class23482,
  r2092 212th-class23960, r893 153rd-class19749, r2035
  210th-class22637), claim-pin agreement for all 6 rows, exactly-2
  group re-derivation by string grep (incl. the erratum-affected
  r962+r54221 group and the separate r66+r960 group), claim
  (17:47:28Z) < START (17:48:11Z) ordering, hygiene markers.
- X-TRANSPORT: kit output/ vs bank, byte-exact (git blob SHA dir
  listing comparison; additions allowed only for verify-run1/2.txt).
- X-INPUT: kit input/ re-derivation from the pinned worklist
  (202992f5...) and partner lane raws.
- X-MANIFEST: full re-hash of all published MANIFEST-sha256 entries.
- X-KIT: published verify_pinhz8.py re-run 2x, byte-identical, and
  comparison with the published output/verify-run1/2.txt.
- X-CLAIM: re-derive all six rows from the claim pins (d7019977)
  and cross-check against bank raws and kit tables.

Findings, if any, will be disclosed verbatim in the outcome log.
The xcheck kit will be published under
`research/experiments/n11-pinhz8-kit-xcheck-thirdparty-1744z-20261214/`
upon completion.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure). Scheduled task; user's computer not
reachable.
