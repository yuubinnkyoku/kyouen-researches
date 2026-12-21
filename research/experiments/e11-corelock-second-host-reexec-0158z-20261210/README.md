# e11 second-host re-execution: core-lock (DEAD3) kit (0158z, 2026-12-10)

Second-host (sandbox host, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11-lane kit
`research/experiments/e11-corelock-realization-20261210` (commit 71cdb006,
items K2030/K2031): `scripts/e11_corelock.js` was fetched
zero-transcription (sha256 41291ee2..., MATCH with the source kit
MANIFEST-sha256.txt), staged with its pinned inputs (branches_110.txt,
e10.log, e3_analysis.log, e3_search-1..5.log; all fetched
zero-transcription from their published repo paths and re-verified
in-run by the script's S0 pin gate), and executed twice.

Result: **E11_TOTAL_BAD=0** in both runs, exit 0 (stderr carries only the
benign UNDICI-EHPA node runtime warning, not script output), <1 s per
run; `output/run1/e11.log` == `output/run2/e11.log` == the published
`output/run1/e11.log` == the published `output/run2/e11.log`
(sha256 c3e86188..., BYTE-IDENTICAL).

Reproduced headline numbers (K2031): core-lock (DEAD3) violation classes
Delta3 = 13,190 with DEAD2-intersection 310 excluded per-branch (net
12,880), neither-orbit bound 37,932 -> **25,052**, live-class bound
73,142 -> **45,692**, heavy-core branches 20/95, 412 window points with
core-lock violations 0, neither ⟹ MIXED ∧ hardFpp 4/4, e10 census
reproduction 95/95 (bound/DEAD/MIXED/hardF/hardFprime/hardFpp), total
classes 117,170.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed; WIN/LOSS
  rulings stay with the chain owner. #neither <= 25,052 is a class-count
  bound, not global neither-freedom; realization decisions stay with the
  long-term lane.
- This kit changes no claims; it strengthens the independent
  verifiability of K2031's machine census (second host, different sandbox,
  byte-identical reproduction from published blobs only).
- check.py / build.py not run (no repo checkout on this host; disclosed per
  repo convention). Mount unreachable this session.

## Files

- `output/run1/e11.log`, `output/run2/e11.log` - re-execution runs
- `verify/determinism-check.txt` - sha256 equality table
- `verify/input-pins-verified.txt` - input pin verification record
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
