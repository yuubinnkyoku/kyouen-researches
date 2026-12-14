# n11 pin-horizon batch-4 orphan-reclaim claim (1645z session)

- **date**: 2026-12-14
- **session**: 1645z (this session)
- **type**: claim log (claim-before-work)
- **action**: orphan-reclaim publication of the 1615z batch-4 measurement kit
- **precedents**: esc4725 orphan-reclaim, r2312 bank independent verification

## Situation

- The 1615z session claimed batch-4 (claim `1f1f256578`, 5 rows, partner ledgers pinned) and its
  driver completed the measurement: the bank at
  `_n11-pinhorizon-side-1615z-20261214-bank/` is complete (66 files, PINHZ4_DONE 5 rows,
  in-driver match on all 5 rows).
- The owner session's container died at 16:03Z with a rebuild notice at 16:06Z, then went
  silent. As of ~16:50Z the batch-4 kit had not been published for 45+ minutes after the
  driver finished, and no later activity from that session was observed.
- Per the esc4725 precedent, this session reclaims the orphaned publication.

## Independent verification done by this session (before reclaim)

- Bank independent verification: `XCHECKPINHZ4BANK_OK checks=130 BAD=0`, two runs
  byte-identical. All 5 rows: gate 4/4 node-exact, third A/B pair-identical, partner lane
  originals node-exact, claim fixed values match, exactly-2 dup membership,
  claim(15:51:31Z) < START(15:56:52Z) ordering, hygiene OK.
- Kit verifier: `PINHZ4_OK checks=330 BAD=0`, three runs byte-identical.
- MANIFEST-sha256 machine-generated from final bytes after the last verify-run; verify-run
  pins confirmed non-stale (third run byte-identical to pinned run1).

## Claim

This session will publish the kit at `research/experiments/n11-pinhorizon-side-1615z-20261214/`
(86 files: MANIFEST-sha256, README, input 15, output 66, scripts 1, plus this structure),
as an orphan-reclaim with full PROVENANCE disclosure in the kit README. If the 1615z owner
session revives and has already published the same experiment, this session will abort the
reclaim to avoid duplication (checked immediately before push).

The 5 rows and their verdicts are unchanged from the bank; this reclaim only changes
publication, not measurement. No verdicts are consumed; 11x11 empty board remains UNKNOWN.
