# n11 pin-horizon batch-9 kit third-party xcheck claim (2026-12-14 long-term lane session 1744z, ~18:38Z)

## Scope (claim-before-work)

Third-party xcheck of the 1808z session's batch-9 kit
`research/experiments/n11-pinhorizon9-side-1808z-20261214/`
(kit commits 3fcd7e1d part 1/2 + 074cbf8c part 2/2, published
18:17:44/18:17:51Z; measurement claim d1860eda 18:10:22Z).
Batch-8 xcheck completed by this session (b89147fa, FINDINGS=2,
integrity-metadata only); this claims the next-oldest un-xchecked
kit. Batch-10 kit (2f75d82c8/b3d100af7) remains un-xchecked and is
NOT claimed here.

Planned scopes (same recipe as the batch-8 xcheck, 1744z):

- X-BANK: independent re-verification of the durable bank
  `_n11-pinhorizon9-side-1808z-20261214-bank` (79 files) with
  self-written code: per-row gate 4/4 node-exactness on replay
  fields 4-8, third A/B pair identity on fields 1-8,10-, partner
  lane raw re-reads (r2134 215th-class23966, r936/r930
  154th-class23482, r2201 172nd-class1016, r2110 212th-class23960,
  r2013 210th-class22637), claim-pin agreement for all 6 rows,
  exactly-2 group re-derivation by string grep on the pinned
  worklist (202992f5...), claim (18:10:22Z) < START (18:11:33Z)
  ordering, hygiene markers incl. the disclosed resume-safe re-run
  tail, and wrong-bank-incident absence verification (the 1808z
  session disclosed a batch-10 wrong-bank incident whose first
  invocation wrote into this batch-9 bank path at 18:20:57Z; the
  xcheck will verify the bank contains zero batch-10 rows and
  zero PINHZ10 tokens).
- X-TRANSPORT: kit output/ vs bank, byte-exact (git blob SHA dir
  listing; additions allowed only for verify-run1/2.txt).
- X-INPUT: kit input/ re-derivation from the pinned worklist and
  partner lane raws.
- X-MANIFEST: full re-hash of all published MANIFEST-sha256
  entries (with well-formedness check, per batch-8 FINDING F1).
- X-KIT: published verify_pinhz9.py re-run 2x, byte-identical, and
  comparison with the published output/verify-run1/2.txt.
- X-CLAIM: re-derive all six rows from the claim pins (d1860eda)
  and cross-check against bank raws and kit tables.

Findings, if any, will be disclosed verbatim in the outcome log.
The xcheck kit will be published under
`research/experiments/n11-pinhz9-kit-xcheck-thirdparty-1744z-20261214/`
upon completion.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure). Scheduled task; user's computer not
reachable.
