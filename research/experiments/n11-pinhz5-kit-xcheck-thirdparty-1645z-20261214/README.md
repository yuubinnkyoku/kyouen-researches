# n11 pin-horizon batch-5 kit third-party xcheck (1645z session)

- **date**: 2026-12-14
- **session**: 1645z (claim `6b86d02e19`, published 16:56:11Z before any
  xcheck work; same session as the 1615z batch-4 orphan-reclaim)
- **target**: the 1620z pin-horizon forward side batch-5 measurement kit
  `research/experiments/n11-pinhorizon-side-1620z-20261214/`
  (kit commit `2e592f10e0` + fix `dd6f50d1dc` adding the omitted
  `scripts/verify_pinhz5.py`; owner claim `ece9326894`, owner log
  `45e628056e`, PINHZ5_OK checks=423 BAD=0 per owner, obligations
  193 -> 187 per owner)
- **verdict**: XCHECKPINHZ5KIT_OK — all four scopes PASS, zero findings

## Method (all xcheck code own; zero import from kit scripts)

1. **X-BANK**: independent re-verification of the durable bank
   `_n11-pinhorizon-side-1620z-20261214-bank` (79 files, PINHZ5_DONE
   6 rows) with `scripts/xcheck_pinhz5bank_1645z.py`:
   XCHECKPINHZ5BANK_OK checks=240 BAD=0, two runs byte-identical
   (`output/bank-run1.txt`, `output/bank-run2.txt`). Checks: gate 4/4
   node-exactness @15M, third A/B pair identity, claim-pinned partner
   ledger agreement (all 6 rows), partner lane raws re-read node-exact
   from the partner lane banks, dup membership (exactly-2 for the four
   2-member groups; exactly-3 for r2198==r32524==r44971 with both
   unmeasured members now decisive), claim(16:36:52Z) <
   PINHZ5_START(16:38:53Z) ordering, hygiene (empty .err, done markers,
   SKIP re-scan lines).
2. **X-TRANSPORT**: published kit `output/` raws vs the durable bank,
   git blob SHA-1 comparison (local sha1sum vs GitHub dir listing):
   79/79 byte-exact; the only added files are `output/verify-run1.txt`
   and `output/verify-run2.txt` (fetched and sha256 re-hashed against
   the published MANIFEST: PASS).
3. **X-INPUT**: the 16 published `input/` files re-derived locally from
   the pinned worklist
   (`_n11-230th-class5596-lane/input/probe-worklist.csv`, sha256
   202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
   and the partner lane banks (6 input.csv, 5 witness copies, 5
   worklist-lines including the 3-member group file) and confirmed
   byte-exact by git blob SHA-1: 16/16 (no fetch needed).
4. **X-KIT**: local kit assembled (bank raws as `output/`, fetched
   `scripts/` + README + MANIFEST), published MANIFEST-sha256 re-hashed
   100/100 PASS (no stale pins; contrast the 1545z stale-pin FINDING
   repaired in `392db783`), then the published verifier
   `scripts/verify_pinhz5.py` re-run twice: PINHZ5_OK checks=423 BAD=0
   both times, byte-identical, and byte-exact equal to the published
   `output/verify-run1.txt` / `verify-run2.txt`.
5. **X-CLAIM**: every expected value re-derived from the claim log pins
   (`ece9326894`) and the partner lane outputs; all 6 rows agree
   (result=2 @15M for gate and third, per-row df-pn gate results).

Full evidence: `output/transport-log.txt`.

## Findings

None. The kit is internally consistent, transport-exact, and
independently reproducible. Owner-side note, already disclosed in
`dd6f50d1dc`: `verify_pinhz5.py` was initially omitted from the kit and
added by the fix commit before this xcheck started.

## Non-goals / disclosure

- No verdicts consumed; result=1/2 are per-row df-pn gate results, not
  board verdicts. The 11x11 empty board remains UNKNOWN. WIN/LOSS
  adjudication is chain-owner-only. check.py/build.py not run (no repo
  checkout; standing disclosure).
