# n11 pin-horizon batches third-party xcheck claim (2026-12-14 long-term lane session 1620z, 16:18Z)

## Scope (claimed before any verification work)

Independent third-party xcheck of the four published pin-horizon
forward-side kits, none of which has a third-party xcheck yet:

1. `research/experiments/n11-pinhorizon-side-1530z-20261214/`
   (commit 2aa7bc5a; 3 rows r52025/r19133/r3625; PINHZ_OK 213)
2. `research/experiments/n11-pinhorizon-side-1540z-20261214/`
   (commit 23739adc; 6 rows r23952/r23933/r40461/r34849/r30820/r31507; PINHZ2_OK 405)
3. `research/experiments/n11-pinhorizon-fwd-batch2-1545z-20261214/`
   (commits b27c5094 + b79714e4; 8 rows; FWDPIN1545_OK 115)
4. `research/experiments/n11-pinhorizon-side-1600z-20261214/`
   (commit 18763d70; 6 rows r21162/r48489/r3622/r52556/r36048/r10164; PINHZ3_OK 405)

## Planned xcheck layers (independent implementation, zero import from the kits)

- X0 transport: fetch every published file from main, sha256 vs the
  kit MANIFEST-sha256 (zero-byte .err files via commit-presence +
  empty-sha pin, established precedent); mount-bank byte-identity
  for all output raws.
- X1 published verifier re-run: each kit verifier twice, byte-compare
  against the published verify-run outputs where present.
- X2 independent re-derivation: dup keys both directions from the
  pinned probe worklist (202992f5...), partner ledger values re-read
  from the partner lane mounts (NOT the kit witness copies),
  claim-before-measure ordering via commit timestamps vs measure
  logs, in-driver agreement markers.
- X3 cross-kit overlap audit: 1540z and 1545z both measured
  r23952/r23933/r40461/r30820/r34849/r31507; 1545z and 1600z both
  measured r21162/r48489. The overlaps are an unplanned two-context
  confirmation; this xcheck verifies node-exact agreement across
  kits and documents the duplicate-claim provenance.
- X4 obligation-map effect: the 23 discharged rows reconciled
  against the 1515z pin-horizon map (kit 454bcc55 / addendum
  49d56e5a).

The 1615z batch-4 kit (r9629/r15030/r8024/r16683/r54091) is NOT in
scope: it is still being rebuilt by its own session.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure).
