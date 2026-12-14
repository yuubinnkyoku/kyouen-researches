# n11 pin-horizon batch-8 kit third-party xcheck outcome (2026-12-14 session 1744z, ~18:4xZ)

Outcome of xcheck claim 9cce3b7b. Kit published at
`research/experiments/n11-pinhz8-kit-xcheck-thirdparty-1744z-20261214/`
(8 files incl. 7-entry MANIFEST-sha256).

## Verdict

**XCHECKPINHZ8KIT_OK, FINDINGS=2 (integrity-metadata only, zero
data impact).**

- X-BANK: XCHECKPINHZ8BANK_OK checks=416 BAD=0, 2 runs
  byte-identical (self-written xcheck_pinhz8bank_1744z.py, zero
  import from the owner's verifier; gate 4/4 node-exact, third A/B
  pair identity, partner lane re-reads for r964/r939/r962 (154th),
  r2092 (212th), r893 (153rd), r2035 (210th), claim-pin agreement,
  exactly-2 group string-grep re-derivation incl. the erratum
  r962+r54221 group and the separate r66+r960 group, claim-before-
  START ordering, hygiene, input/witness byte checks).
- X-TRANSPORT: 79/79 shared kit output files byte-exact vs the
  durable bank (git blob SHA-1); additions only verify-run1/2.txt;
  kit scripts byte-identical to bank copies.
- X-MANIFEST: 101/101 well-formed pins re-hash PASS.
- X-KIT: published verify_pinhz8.py re-run 2x PINHZ8_OK checks=433
  BAD=0, byte-identical and byte-exact vs the published verify runs.
- X-CLAIM: all six rows re-derived from claim pins, matched bank,
  kit, and partner lanes.

## FINDINGS (verbatim, also in the kit README)

- F1: published MANIFEST-sha256 README.md pin is 47 hex chars (the
  true sha256 with its first 17 hex chars lost). Not machine-
  matchable as published; README bytes independently confirmed
  correct via git blob SHA + re-fetch. No data impact.
- F2: verify_pinhz8.py S0 checks presence only, never re-hashes
  MANIFEST pins, so F1 is undetectable by the published verifier.
  Recommendation: series verifiers should re-hash all MANIFEST
  pins in S0 (1545z stale-pin lesson; already implemented in the
  1744z batch-7 verifier).

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure). Scheduled task; user's
computer not reachable.
