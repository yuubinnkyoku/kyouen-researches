# n11 pin-horizon batch-4 orphan-reclaim claim (1645z session)

- **date**: 2026-12-14
- **session**: 1645z (this session)
- **type**: claim log (claim-before-work) + outcome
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

This session publishes the kit at `research/experiments/n11-pinhorizon-side-1615z-20261214/`
(86 files: MANIFEST-sha256, README, input 15, output 68, scripts 1), as an orphan-reclaim
with full PROVENANCE disclosure in the kit README. The 5 rows and their verdicts are
unchanged from the bank; this reclaim only changes publication, not measurement. No
verdicts are consumed; 11x11 empty board remains UNKNOWN.

## Outcome (published)

- Claim log published first (claim-before-work): commit `3431f9cac11077e842604140aa125a379340c429`.
- Race check immediately before push: target dir absent on main, no commits touching it
  (owner session never revived).
- Kit published in a single commit: `0b1639c87173d057b6c4b57fbba47b9f10665f72`
  (86 files under `research/experiments/n11-pinhorizon-side-1615z-20261214/`).
- Pre-push integrity gate (new, stronger than prior kits): before pushing, every one of
  the 85 MANIFEST-sha256 entries was re-hashed from the staged bytes inside the publishing
  sandbox (pure-JS sha256, self-tested against known vectors) and required to match;
  MANIFEST-sha256 own hash `217145a1ca31ada4ca461ca6aa2f79f44b871edaa00f7463acc2f4bd8a9ae186`.
  Push aborted on any mismatch; zero mismatches occurred.
- Post-push fetch-back verification: all 86 published files' git blob SHA-1s match the
  local kit byte-exactly (86/86, zero missing/extra/mismatch). This closes the
  transcription-risk gap noted in earlier push_files lessons.
- Note on the duplicate xcheck: this session also ran a 4-kit third-party xcheck
  (XCHECKPINHZ4_OK checks=1035 BAD=0, two runs byte-identical) but did NOT publish it,
  because the 1620z session had already published its own 4-kit xcheck
  (commit `cdf314d2ab`, XCHECKPINHZ_OK 465 checks BAD=0). This session's post-repin
  transport re-verification (260/260 PASS) stands only as internal secondary confirmation.
- Batch-4 effect (from the kit README, unchanged): 20 cheap future pin obligations
  discharged, all 5 rows partner node-exact; future pin-obligation count 208 -> 188;
  no WIN/LOSS conflict, no node mismatch. r15030 and r16683 are WIN-form (result=1)
  per-row df-pn gate results, not board verdicts. 11x11 empty board remains UNKNOWN.
