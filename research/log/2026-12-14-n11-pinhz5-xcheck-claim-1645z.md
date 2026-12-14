# n11 pin-horizon batch-5 third-party xcheck claim (1645z session, post-reclaim)

- **date**: 2026-12-14
- **session**: 1645z (same session as the 1615z batch-4 orphan-reclaim: commits 3431f9ca / 0b1639c8 / 704362d1)
- **type**: claim log (claim-before-work)
- **target**: the 1620z pin-horizon forward side batch-5 measurement kit
  (kit commit `2e592f10e0` + fix commit `dd6f50d1dc` adding the omitted
  `scripts/verify_pinhz5.py`; owner claim `ece9326894`, published 16:47-16:51Z,
  PINHZ5_OK checks=423 BAD=0 per owner, obligations 193 -> 187 per owner log 45e628056e)
- **precedents**: r2312 bank independent verification, 1620z 4-kit xcheck (cdf314d2)

## Scope (all checks own code, zero import from kit scripts)

1. **X-BANK**: independent verification of the durable bank
   `_n11-pinhorizon-side-1620z-20261214-bank` (79 files, PINHZ5_DONE 6 rows):
   gate 4/4 node-exactness, third A/B pair identity, claim-pinned partner ledger
   agreement (all 6 rows), partner lane raw re-read from the partner lane banks
   (node-exact), dup membership (exactly-2 for the four 2-member groups; the
   disclosed 3-member group r2198==r32524==r44971 checked as exactly-3 with both
   unmeasured members now decisive), claim(16:36:52Z) < PINHZ5_START(16:38:53Z)
   ordering, hygiene (empty .err, done markers, SKIP re-scan lines).
2. **X-TRANSPORT**: published kit `research/experiments/n11-pinhorizon-side-1620z-20261214/`
   output/ raws vs the durable bank, byte-exact via git blob SHA-1 comparison
   (local sha1sum vs GitHub dir listing), plus MANIFEST-sha256 re-hash of the
   fetched non-output files.
3. **X-KIT**: fetch the published input/ + scripts/ + README + MANIFEST, assemble a
   local kit with bank raws as output/, re-run the published verifier
   (verify_pinhz5.py) twice, require byte-identical PINHZ5_OK.
4. **X-CLAIM**: re-derive every expected value from the claim log's pinned partner
   ledgers and the partner lane outputs on the knowledge mount.

## Non-goals / disclosure

- No verdicts consumed; result=1/2 are per-row df-pn gate results, not board
  verdicts. 11x11 empty board remains UNKNOWN. WIN/LOSS adjudication is
  chain-owner-only. check.py/build.py not run (no repo checkout; standing
  disclosure).
- The sibling 1645z claim (81cc2a355d, 4 new s0 kits xcheck) and the 1650z claim
  (7e7093e8a9, dup-audit re-audit + esc4725 reconfirm xcheck) are different
  sessions' scopes; no overlap with this claim.
- If a parallel session publishes a same-scope batch-5 xcheck first, this session
  will record agreement and not publish a duplicate kit (collision protocol).
