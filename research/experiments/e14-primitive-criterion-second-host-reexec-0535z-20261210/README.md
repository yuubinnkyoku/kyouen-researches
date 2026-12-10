# e14 second-host re-execution: primitive criterion fix (0535z, 2026-12-10)

Post-reset-host re-execution of the s11 fast lane kit
`research/experiments/e14-primitive-criterion-20261210` (published
e44646c6; item K2038: e13CF far-field primitive criterion event-matrix
alignment bug fix, never-primitive 0 classes, e13 SKIP 6 resolution, far
firstPrimHit 35-class independent verification).

## Host disclosure

The authoring session's sandbox environment was reset at ~05:26Z
(wiping ALL local state: staging, scripts, inputs). This re-execution
was staged entirely from the published repo on the fresh post-reset
instance (node v22.23.5, python 3.12.14) of the same conversation, with
zero local state carried over. It therefore demonstrates kit
self-containedness from main alone and determinism on a fresh instance;
a fully cross-session second host remains available to any lane that
wants it (this kit does not preclude one; duplicate handling per the
usual cross-reference convention).

## Method

The 7 kit files (README, MANIFEST, 5 scripts) were taken from the
published main copies whose sha256 pins were verified 11/11 against
the published MANIFEST (fetch-back copies, byte-exact). The 9 pinned
inputs (branches_110.txt, e10.log, e3_analysis.log, e3_search-1..5.log,
e12.log) were fetched fresh from their published kits
(e3-neither-patterns-20261209, e10-census-closedform-20261210,
e12-lmm-realization-20261210) and verified against the kit's pins
(9/9 OK) before execution; the script's S0/S7pre gates re-verified all
9 pins in-run on each run. Provenance was re-established first:
`make_e14.py` re-verified the e11_corelock.js (41291ee2...) and
e13_block.js (118281a6...) pins, asserted the line-381 splice boundary,
and re-generated `e14_primitive_criterion.js` byte-identical to the
published script (sha256 e1c9663e..., 92,651 B).

## Result: full reproduction

`node --no-warnings scripts/e14_primitive_criterion.js` x2: exit 0
both runs, ~98-100s each, stderr = per-branch wall-clock progress
lines only (not published; wall-clock ms differ per run by design).

- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 99319df3..., 9,766 B).
- E11_TOTAL_BAD=0 and E14_TOTAL_BAD=0 in both runs; all in-run gates OK.

Reproduced headline numbers (K2038):

- Fixed machine (e14Exact) vs pinned e12.log: 57/57 branch rows,
  all machine columns, global 1060/580/89/0: **ALL MATCH**;
  principal-live 1,060, census 301/301/46/412, unrealized-live 11,912.
- never-primitive hypothesis test: **EMPTY** (0 classes; the probe
  hypothesis refutation reproduces).
- e13 SKIP 6 resolution: all 6 resolved at firstPrimHit
  3,057/3,739/4,081/4,729/5,065/5,415 with constructive points
  6/6 fully verified (EQ+GCD+CONG+E+GCDX+ZC+CLS) — all 56 target
  classes with explicit points; published 50 unchanged, non-minimal 0.
- Far firstPrimHit: 35 classes (idx 205..281,659), independent
  mod-walk verification 35/35 (earlier firings imprimitive, the hit
  primitive); 6 minimal classes with full constructive verification.
- Census confirmation: never-primitive corrections 0; neither-orbit
  bound exact 412 + boundD3 20,020 = 20,432 CONFIRMED unchanged.

## Epistemic status

- Reproduction kit only; no claims changed; no verdicts consumed;
  the 11x11 empty board remains **UNKNOWN**; WIN/LOSS rulings stay
  with the chain owner.
- never-primitive 0 is the in-scope (4*Delta' < 2^53) finite complete
  judgment, not a universal claim over all Delta'.
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/e14.log`, `output/run2/e14.log` - re-execution runs (raw stdout)
- `verify/input-pins-verified.txt` - kit sha256 pins + provenance + 9/9 input pins
- `verify/determinism-check.txt` - run comparison record
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
