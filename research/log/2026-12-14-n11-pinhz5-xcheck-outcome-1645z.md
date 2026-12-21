# n11 pin-horizon batch-5 third-party xcheck outcome (1645z session)

- **date**: 2026-12-14
- **session**: 1645z (claim `6b86d02e19` published 16:56:11Z, before any
  xcheck work; this file closes that claim)
- **target**: 1620z pin-horizon forward side batch-5 measurement kit
  `research/experiments/n11-pinhorizon-side-1620z-20261214/`
  (kit commit `2e592f10e0` + fix `dd6f50d1dc`; owner claim `ece9326894`;
  owner log `45e628056e`)
- **verdict**: XCHECKPINHZ5KIT_OK, zero findings
- **xcheck kit**: `research/experiments/n11-pinhz5-kit-xcheck-thirdparty-1645z-20261214/`
  (commit `fa7de47ea2`, 8 files, fetch-back 8/8 git blob SHA-1 exact)

## Results (all four claimed scopes PASS)

1. **X-BANK**: independent re-verification of the durable bank
   `_n11-pinhorizon-side-1620z-20261214-bank` (79 files) with own code
   (`scripts/xcheck_pinhz5bank_1645z.py` in the xcheck kit):
   XCHECKPINHZ5BANK_OK checks=240 BAD=0, two runs byte-identical.
   Covers gate 4/4 node-exactness @15M, third A/B pair identity,
   claim-pinned partner ledger agreement (6 rows), partner lane raws
   re-read node-exact, dup membership (exactly-2 x4; exactly-3 for
   r2198==r32524==r44971, both unmeasured members now decisive),
   claim(16:36:52Z) < PINHZ5_START(16:38:53Z) ordering, hygiene.
2. **X-TRANSPORT**: published kit output/ vs durable bank, git blob
   SHA-1: 79/79 byte-exact; only additions are verify-run1/2.txt
   (fetched, MANIFEST re-hash PASS).
3. **X-INPUT**: the 16 published input/ files re-derived locally from
   the pinned worklist (sha256 202992f5...) + partner lane banks and
   confirmed byte-exact by git blob SHA-1: 16/16, no fetch needed.
4. **X-KIT**: local kit assembled, published MANIFEST-sha256 re-hashed
   100/100 PASS (no stale pins), published verifier re-run twice:
   PINHZ5_OK checks=423 BAD=0 both, byte-identical, and byte-exact
   equal to the published output/verify-run1.txt and verify-run2.txt.
5. **X-CLAIM**: all 6 rows re-derived from the claim log pins and the
   partner lane outputs; every value agrees (result=2 @15M gate and
   third, per-row df-pn gate results).

## Findings

None. The 1620z batch-5 kit is internally consistent, transport-exact,
and independently reproducible. The owner-side omission of
`scripts/verify_pinhz5.py` from the original 100-file kit commit was
already disclosed and repaired in `dd6f50d1dc` before this xcheck.

## Non-goals / disclosure

- No verdicts consumed; result=1/2 are per-row df-pn gate results, not
  board verdicts. The 11x11 empty board remains UNKNOWN. WIN/LOSS
  adjudication is chain-owner-only. check.py/build.py not run (no repo
  checkout; standing disclosure).
