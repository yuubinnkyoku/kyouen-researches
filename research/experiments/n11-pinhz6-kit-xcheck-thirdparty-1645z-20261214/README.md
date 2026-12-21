# n11 pin-horizon batch-6 kit third-party xcheck (1645z session)

- **date**: 2026-12-14
- **session**: 1645z (claim `3342f45057` + erratum `e5d1d4d5`,
  published 17:08:43Z / 17:1xZ before the kit-dependent scopes)
- **target**: the 1620z pin-horizon forward side batch-6 measurement
  kit `research/experiments/n11-pinhorizon6-side-1620z-20261214/`
  (kit commit `3bcbf3b7` + verifier/MANIFEST follow-up `34e10bc6cf`;
  owner claim `93d9fe5f0f`, owner log append `ecdc2c223b`,
  PINHZ6_OK checks=434 BAD=0 per owner)
- **verdict**: XCHECKPINHZ6KIT_OK — all four scopes PASS, zero new
  findings

## Method (all xcheck code own; zero import from kit scripts)

1. **X-BANK**: independent re-verification of the durable bank
   `_n11-pinhorizon6-side-1620z-20261214-bank` (79 files, PINHZ6_DONE
   6 rows) with `scripts/xcheck_pinhz6bank_1645z.py`:
   XCHECKPINHZ6BANK_OK checks=239 BAD=0 FINDINGS=1, two runs
   byte-identical (`output/bank6-run1.txt`, `output/bank6-run2.txt`).
   Checks: bank file set exact, worklist sha256 pin, dup membership
   exactly-2 for all 6 keys, PINHZ6_START pins, claim(16:58:18Z) <
   PINHZ6_START(16:58:44Z) ordering, gate 4/4 node-exactness @15M,
   gate fields4-8 == claim-pinned partner ledgers (6/6), third A/B
   pair node-identical (6/6), third fields == claim pins (6/6),
   partner lane raws re-read node-exact (r712 150th-class31600,
   r956/r963 154th-class23482, r2275 173rd-class6203, r1030
   160th-class30565, r2175 172nd-class1016), done markers, per-row
   measure.log lines with in-driver GATE_PARTNER_MATCH /
   THIRD_PARTNER_MATCH confirmations, no forbidden tokens, and the
   final resume-safe block = complete 6-row SKIP scan + DONE.
2. **X-TRANSPORT**: published kit `output/` vs the durable bank, git
   blob SHA-1 comparison: 79/79 byte-exact; the only added files are
   `output/verify-run1.txt` and `output/verify-run2.txt` (fetched and
   sha256 re-hashed against the published MANIFEST: PASS).
3. **X-INPUT**: the 18 published `input/` files re-derived locally
   from the pinned worklist (sha256 202992f5...) + partner lane banks
   (6 input.csv, 6 witness copies, 6 worklist-lines, all
   exactly-2-member) and confirmed byte-exact by git blob SHA-1:
   18/18 (no fetch needed).
4. **X-KIT**: local kit assembled (bank raws as `output/`, fetched
   `scripts/` + README + MANIFEST), published MANIFEST-sha256 re-hashed
   102/102 PASS (no stale pins), then the published verifier
   `scripts/verify_pinhz6.py` re-run twice: PINHZ6_OK checks=434 BAD=0
   both times, byte-identical, and byte-exact equal to the published
   `output/verify-run1.txt` / `verify-run2.txt`.
5. **X-CLAIM**: all 6 rows re-derived from the claim log pins
   (`93d9fe5f0f`) and the partner lane outputs; every value agrees.

Full evidence: `output/transport-log.txt`.

## FINDING agreement (no new findings)

The xcheck FINDING (extra partial re-scan block 17:03:44-17:03:55
with the r54009 SKIP line absent; no re-measurement; data unaffected)
was published in the claim `3342f45057` BEFORE the owner's kit, and
matches the owner's own README disclosure ("mount append-loss
anomaly, re-run 1"). Independent arrival at the same diagnosis from
the bank bytes alone.

## Non-goals / disclosure

- No verdicts consumed; result=1/2 are per-row df-pn gate results, not
  board verdicts. The 11x11 empty board remains UNKNOWN. WIN/LOSS
  adjudication is chain-owner-only. check.py/build.py not run (no repo
  checkout; standing disclosure).
