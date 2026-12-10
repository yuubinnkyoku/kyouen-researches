# e10 second-host re-execution: census closed form (Proposition C) kit (0120z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11-lane kit
`research/experiments/e10-census-closedform-20261210` (commit af5d3289,
items K2028/K2029): `scripts/e10_census_closedform.js` was fetched
zero-transcription (sha256 5b099974..., MATCH with the source kit
MANIFEST-sha256.txt), staged with its pinned sibling input kits
(e3 7 files, e4.log, e7.log, e8.log, e9.log; all fetched zero-transcription
and re-verified in-run by the script's S0 pin gate), and executed twice.

Result: **E10_TOTAL_BAD=0** in both runs, exit 0, stderr empty, ~11 s per
run; `output/run1/e10.log` == `output/run2/e10.log` == the published
`output/run1/e10.log` == the published `output/run2/e10.log`
(sha256 b464a9b9..., BYTE-IDENTICAL).

Reproduced headline numbers (K2029): product formula 95/95, per-level
predictions 1,203/1,203, type closed forms 475/475, level-0 = soft =
24,216, DEAD2 (j2=t) classes 6,054 with 0 realized points, Lemma Kprime
lock 1,336/1,336, Lemma V/E 1,532 each, Delta 1,458 on 44 branches,
global neither-orbit bound 39,390 -> 37,932, live-class bound
79,196 -> 73,142, pos(89,17) unchanged at 24.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed; WIN/LOSS
  rulings stay with the chain owner. #neither <= 37,932 is a class-count
  bound, not global neither-freedom; realization decisions stay with the
  long-term lane.
- This kit changes no claims; it strengthens the independent
  verifiability of K2029's machine census (second host, different sandbox,
  byte-identical reproduction).
- check.py / build.py not run (no repo checkout on this host; disclosed per
  repo convention). Mount unreachable this session.

## Files

- `output/run1/e10.log`, `output/run2/e10.log` - re-execution runs
- `verify/determinism-check.txt` - sha256 equality table
- `verify/input-pins-verified.txt` - input pin verification record
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
