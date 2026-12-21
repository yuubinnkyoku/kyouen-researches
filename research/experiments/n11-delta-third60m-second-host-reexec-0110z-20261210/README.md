# n11 second-host re-execution: 9001 delta census + third-60M battery verify (0110z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network, Python 3.12.14 stdlib
only) independent re-execution of two already-published verification kits:

1. **9001 closeout delta census** (source kit
   `research/experiments/n11-9001-closeout-delta-census-2110z-20261209`,
   commit 8f4b487d): `scripts/delta_9001.py` re-run twice against the
   16 sha-pinned public inputs + 7 pinned lane blobs + the pin-verified
   mount worklist copy (63758 rows).
   Result: **DELTA9001_OK=102 BAD=0** in both runs;
   `output/delta-run1.log` == `output/delta-run2.log` == published
   `verify/run1.log` (sha256 7da5ea6c...), and the constructed
   post-9001 planner CSV is byte-identical to the published one
   (sha256 24aabe7b...).

2. **r2182+r7695 third-60M battery third-party verify** (source kit
   `research/experiments/n11-r2182-r7695-third60m-battery-thirdparty-verify-2055z-20261209`,
   commit 51ebcc4d): `scripts/verify_third60m.py` re-run twice against
   the synced-root battery lane directories.
   Result: **THIRD60M_VERIFY_OK=55 BAD=0** in both runs;
   `output/t60m-run1.txt` == `output/t60m-run2.txt` == published
   `output/run1.txt` == published `output/run2.txt`
   (sha256 f5f61b11...).

All kit inputs were fetched zero-transcription (batch fetch + pad trick,
byte-exact extraction, sha256 pins machine-checked; see
`output/input-pins-verified.txt`). Determinism and cross-host equality
are recorded in `output/determinism-check.txt`.

## Epistemic status

- 11x11 empty-board weak solution remains **UNKNOWN**. No verdicts were
  consumed; all rows remain adoption-pending scratch. WIN/LOSS rulings
  belong to the chain owner only.
- This kit changes no verdicts and no lane state; it only strengthens the
  independent-verifiability of two existing verification artifacts
  (second host reproduces both kits byte-identically).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention).
- Mount (user PC) unreachable this session; the mount worklist was read
  from the synced knowledge root copy, pin-verified.

## Files

- `output/delta-run1.log`, `output/delta-run2.log` - delta census runs
- `output/constructed-post9001-planner.csv` - constructed planner CSV
  (run1 == run2 byte-identical; single copy shipped)
- `output/t60m-run1.txt`, `output/t60m-run2.txt` - battery verify runs
- `output/determinism-check.txt` - sha256 equality table
- `output/input-pins-verified.txt` - input pin verification record
- `session-log.md` - chronological session record
- `MANIFEST-sha256` - sha256 pins for every file in this kit
