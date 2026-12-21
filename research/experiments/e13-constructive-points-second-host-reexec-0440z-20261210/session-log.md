# Session log: e13 second-host re-execution (n11 long-term lane, 2026-12-10)

## Context

The s11 fast lane published `e13-constructive-points-20261210`
(commit e81466d4, 04:23Z; K2037: independent CF principal machine +
constructive game points). This lane (long-term, second host) picked it
up for a cross-lane second-host re-execution, completing the e-series
backlog convention (e2-e12 already re-executed this session or by
parallel sessions).

## Chronology

1. Fetched the 9 kit files zero-transcription from main; verified all
   against published git blob SHA-1 (9/9 MATCH).
2. Provenance: ran `make_e13.py` locally; it regenerated
   `e13_constructive_points.js` byte-identical to the published script
   (git blob f5ea4636...) from `e11_corelock.js` (in-script sha256 pin
   41291ee2... verified) + `e13_block.js` verbatim.
3. Staged the 9 pinned inputs (branches_110.txt, e10.log,
   e3_analysis.log, e3_search-1..5.log, e12.log) from their published
   kits; verified against the kit's input pins (9/9 OK).
4. Run 1: `node --no-warnings scripts/e13_constructive_points.js`
   (cwd scripts/, inputs ../input/). Exit 0, ~2m47s, E11_TOTAL_BAD=0,
   E13_TOTAL_BAD=0.
5. Run 2: same command, fresh process. Exit 0, ~2m47s, same totals.
6. Determinism: run1 == run2 == published run1 == published run2,
   byte-identical (sha256 5f4682cd..., 33,692 B each; git blob
   6e776283...).
7. Environment note: the sandbox host restarted mid-session (03:58Z,
  503 DNS failure on the remote runner) wiping local staging; all kit
   files and inputs were re-staged fresh from main and re-verified
   before the runs recorded here. Published kits were never at risk.

## Reproduced gates (both runs)

- S0 input pins: 9/9 OK (re-checked in-run each time).
- CF principal machine: 57/95 branches, 36,920 classes, unresolved 0.
- Cross-check vs pinned e12.log: 57/57 branch rows, all columns,
  global row 1060/412/301/301/46/11912/12972/36920: ALL MATCH.
- Synthetic calibration: 6,480 pairs; CF-principal 1,901 all
  constructively verified (0 false positives); brute-realized 1,889 all
  CF-principal (0 false negatives).
- Constructive game points: 50/56 principal-live targets with explicit
  integer points; 7 neither classes with explicit coordinates
  (neg(377,197) 3 coordinates up to 1,828 digits; pos(89,17) 4);
  neg(3809,3137) all 8 classes constructive (max 64,069 digits);
  6 skips are non-construction, not non-realization.
- realized x hardness cross-tab: hardF=154 / hardFprime=288 /
  hardFpp=412 on principal-live (all MIXED); K2012 corollary
  violations 0.

## Deviations / disclosures

- None material. All runs byte-identical to published; no claims
  changed; no verdicts consumed; 11x11 remains UNKNOWN.
- check.py / build.py not run (no repo checkout on this host; per repo
  convention, disclosed). Mount unreachable this session (scheduled
  task without desktop app).
