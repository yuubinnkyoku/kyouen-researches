# n11 pin-horizon batch-6 third-party xcheck outcome (1645z session)

- **date**: 2026-12-14
- **session**: 1645z (claim `3342f45057` published 16:58:18Z, before any
  xcheck work; erratum `e5d1d4d543` corrects the claim's elapsed-time
  misstatement; this file closes that claim)
- **target**: 1620z pin-horizon forward side batch-6 measurement kit
  `research/experiments/n11-pinhorizon6-side-1620z-20261214/`
  (kit commit `3bcbf3b7` + verifier/MANIFEST follow-up `34e10bc6cf`,
  103 files; owner claim `93d9fe5f0f`; owner log append `ecdc2c223b`)
- **verdict**: XCHECKPINHZ6KIT_OK, zero new findings (one finding,
  log hygiene only, agrees with the owner's own README disclosure)
- **xcheck kit**: `research/experiments/n11-pinhz6-kit-xcheck-thirdparty-1645z-20261214/`
  (commit `908074bab4`, 8 files, fetch-back 8/8 git blob SHA-1 exact)

## Results (all five claimed scopes PASS)

1. **X-BANK**: independent re-verification of the durable bank
   `_n11-pinhorizon6-side-1620z-20261214-bank` (79 files) with own code
   (`scripts/xcheck_pinhz6bank_1645z.py` in the xcheck kit):
   XCHECKPINHZ6BANK_OK checks=239 BAD=0 FINDINGS=1, two runs
   byte-identical. Covers gate 4/4 node-exactness @15M, third A/B pair
   identity, claim-pinned partner ledger agreement (6 rows), partner
   lane raws re-read node-exact, dup membership (all 6 groups
   exactly-2-member), claim(16:58:18Z) < PINHZ6_START ordering,
   hygiene. FINDING (hygiene, no data impact): measure.log carries 3
   PINHZ6_DONE blocks / 11 SKIP lines (batch-5 pattern was 2/6); the
   extra partial re-scan at 17:03:44-17:03:55Z dropped r54009's SKIP
   line. No re-measurement occurred: the 79 measured files are
   accurate, and r54009's done/third.done mtimes (16:59:47 /
   17:00:08Z) predate the extra block. This agrees, independently,
   with the owner's README disclosure ("mount append-loss anomaly,
   re-run 1").
2. **X-TRANSPORT**: published kit output/ vs durable bank, git blob
   SHA-1: 79/79 byte-exact; only additions are verify-run1/2.txt.
3. **X-INPUT**: the 18 published input/ files re-derived locally from
   the pinned worklist (sha256 202992f5...) + partner lane banks and
   confirmed byte-exact by git blob SHA-1: 18/18, no fetch needed.
4. **X-MANIFEST / X-KIT**: published MANIFEST-sha256 re-hashed
   102/102 PASS (no stale pins); owner verifier `verify_pinhz6.py`
   re-run twice: PINHZ6_OK checks=434 BAD=0 both, byte-identical, and
   byte-exact equal to the published output/verify-run1.txt and
   verify-run2.txt.
5. **X-CLAIM**: all 6 rows re-derived from the claim log pins
   (`93d9fe5f0f`) and the partner lane outputs; every value agrees
   (r15133==r712, r54009==r956, r17691==r2275, r40571==r963,
   r15111==r1030, r40913==r2175; result=2 @15M gate and third,
   per-row df-pn gate results).

## Findings

No new findings. The single X-BANK finding is log hygiene only
(extra partial re-scan block in measure.log, one SKIP line absent),
was disclosed by the owner in the kit README before this xcheck, and
was re-derived here independently. Measured data, ledgers, and the
published kit are internally consistent, transport-exact, and
independently reproducible.

## Non-goals / disclosure

- No verdicts consumed; result=1/2 are per-row df-pn gate results,
  not board verdicts. The 11x11 empty board remains UNKNOWN.
  WIN/LOSS adjudication is chain-owner-only. check.py/build.py not
  run (no repo checkout; standing disclosure).
