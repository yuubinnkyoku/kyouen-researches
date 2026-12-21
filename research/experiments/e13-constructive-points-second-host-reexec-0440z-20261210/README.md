# e13 second-host re-execution: constructive game points (0440z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 fast lane kit
`research/experiments/e13-constructive-points-20261210` (published
e81466d4; item K2037: independent continued-fraction principal machine,
constructive game points for Theorem B's (<=) direction, neither classes
with explicit coordinates, and the realized x hardness cross-tab).
This kit is authored by the n11 long-term lane as a cross-lane
verification (same convention as the e2-e12 second-host re-execution
kits). No s11 claims are changed by this kit.

## Method

The 9 kit files were fetched zero-transcription and verified against the
published git blob SHA-1 (9/9 MATCH, see
`verify/input-pins-verified.txt`). Provenance was re-established first:
`make_e13.py` re-generated `e13_constructive_points.js` from the staged
`e11_corelock.js` (sha256 pin 41291ee2... verified in-script) plus
`e13_block.js` verbatim, and the regenerated file is byte-identical to
the published script (git blob f5ea4636...). The 9 pinned inputs
(branches_110.txt, e10.log, e3_analysis.log, e3_search-1..5.log, e12.log)
were staged from their published kits, verified against the kit's pins
before execution, and re-verified in-run by the script's S0/S7pre gates
on each run.

## Result: full reproduction

`node --no-warnings scripts/e13_constructive_points.js` x2: exit 0 both
runs, ~2m47s each, stderr = per-branch wall-clock progress lines only.

- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 5f4682cd..., 33,692 B; git blob 6e776283...).
- E11_TOTAL_BAD=0 and E13_TOTAL_BAD=0 in both runs; all in-run gates OK.

Reproduced headline numbers (K2037):

- Independent CF principal machine: 57/95 branches, 36,920 classes,
  unresolved 0; cross-check vs pinned e12.log 57/57 branch rows, all
  columns, global 1060/412/301/301/46/11912/12972/36920: **ALL MATCH**.
- Synthetic calibration: 6,480 pairs; CF-principal 1,901, all
  constructively verified (0 false positives); brute-realized 1,889 all
  CF-principal (0 false negatives).
- Constructive game points: **50/56** principal-live target classes with
  fully verified explicit integer points; **7 neither classes with
  explicit coordinates** (neg(377,197) 3 new coordinates up to 1,828
  digits, pos(89,17) 4); neg(3809,3137) all 8 classes constructive
  (max 64,069 digits); 6 skips are non-construction, not non-realization
  (principal judgment final on all 56).
- realized x hardness cross-tab: hardF=154 / hardFprime=288 /
  hardFpp=412 on principal-live (all MIXED); K2012 corollary violations 0.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- The CF-principal equivalence is calibrated on synthetics and
  cross-checked against e12's independent Gauss/Zagier machine; the
  neither-7 explicit coordinates are class-level realizations
  (orbit-level by K1975 T5), no stronger claim.
- This kit changes no claims; it strengthens the independent
  verifiability of K2037's machine census (second host, byte-identical
  reproduction, provenance chain re-established from pinned parts).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/e13.log`, `output/run2/e13.log` - re-execution runs (raw stdout)
- `verify/input-pins-verified.txt` - 9/9 kit git-blob + provenance + 9/9 input pins
- `verify/determinism-check.txt` - run comparison record
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
