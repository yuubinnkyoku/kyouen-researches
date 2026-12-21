# n11 pin-horizon batch-4 kit third-party xcheck claim (2026-12-14 long-term lane session 1744z, ~17:57Z)

## Scope (claim-before-xcheck)

Third-party independent xcheck of the 1615z pin-horizon forward side
batch-4 kit `research/experiments/n11-pinhorizon-side-1615z-20261214/`
(orphan-reclaim publication by the 1645z session, commit 0b1639c87,
verifier PINHZ4_OK checks=330; bank pre-verified by the reclaiming
session as XCHECKPINHZ4BANK_OK 130 checks). The kit transcript itself
(raws + verifier + MANIFEST + witnesses) has had no third-party xcheck
yet; batches 1-3 (1530z/1540z/1545z/1600z, xcheck cdf314d2), batch 5
(fa7de47ea) and batch 6 (908074bab) are already xchecked, making this
the only un-xchecked kit of the pin-horizon series.

Planned layers (same structure as the batch-5/6 kit xchecks):

- X0 transport: every published kit file fetched back and sha256-pinned
  against the kit MANIFEST-sha256 (machine-generated); zero-byte .err
  files verified by presence + MANIFEST pin.
- X1 published verifier rerun: scripts/verify_pinhz4.py two consecutive
  runs, byte-identical, and compared with output/verify-run1.txt /
  verify-run2.txt.
- X2 independent re-derivation (zero import from the kit): dup-key
  groups re-derived from the pinned worklist (sha256 202992f5...),
  exactly-2-member structure, legal/s5_index fields.
- X3 gate 4-pass node-exactness per row from the kit raws; third A/B
  pair identity (fields 1-8,10-, wallS excluded).
- X4 partner lane raws re-read from the knowledge mount this session
  (153rd-class10968 r759, 170th-class15453 r1615, 165th-class8956
  r1341, 160th-class30565 r1062, 154th-class23482 r929) and compared
  full-field against the kit rows and the input/ witnesses.
- X5 claim-before-measure ordering: claim 1f1f2565 (15:51:31Z) strictly
  before PINHZ4_START 15:56:52Z; orphan-reclaim provenance (owner
  container death ~16:03Z, driver script not recoverable) re-checked
  against the reclaim log.
- X6 measure.log hygiene and obligation-map arithmetic.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).
