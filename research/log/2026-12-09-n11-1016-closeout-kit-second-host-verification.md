# 2026-12-09: n11 1016 closeout kit second-host verification (SHV)

Vibe long-lane session (mount unreachable, repo-data only).
Second-host verification of the published 1016 closeout kit
`research/experiments/n11-1016-closeout-kit-1850z-20261209` at
pinned commit `4f9416365a0e2c6f802fad5c0f9201188963a448`.

## Result

- SHV_OK=89 / SHV_BAD=0; run1/run2 byte-identical (both sha256
  6fb55049e83cb5a4f5425c7e10bb3fb28d321084e22befe918390fd5b0f0c64b).
  All gate/third transcript values, node counts, pins, log lines,
  CSV fields, census stage-1 arithmetic and published verification
  log counts re-derived independently and confirmed.
- 3 FINDINGS + 1 NOTE against the 1850Z kit, all
  provenance/documentation-level:
  - F1: 3 of 15 kit files differ from MANIFEST-sha256 by exactly one
    trailing LF (assemble-run1/2.txt, raw-k18cal.txt).
  - F2: hashes-manifest.txt has 451 entries (446 unique), not the
    677 claimed in the C6 commit message; 233 snapshot files
    unhashed.
  - F3: k18cal.third.txt hashed twice with conflicting values
    (c5a23853... vs 26531151...); final state unidentified.
  - N1: gen-6 relaunch timestamp is 18:23:38 in lane1016.log, not
    18:23:41Z as the README/session-log state.
- None of F1/F2/F3/N1 affects a verdict, node count, transcript
  value, or the closeout decision logic.

## Artifacts

- Kit: `research/experiments/n11-1016-closeout-kit-shv-1940z-20261209/`
  (README.md with the re-run wrapper, session-log.md,
  shv_closeout_1016.ts reference implementation, output/run1.txt,
  output/run2.txt, MANIFEST-sha256).
- The verifier self-tested its SHA-256/SHA-1 against canonical
  vectors; two earlier buggy verifier runs (SHA-1 rotl/rotr mixup,
  pin-assignment swap) are recorded in the kit session-log as
  verifier defects, not kit defects.

## Epistemic state

11x11 empty board UNKNOWN. Class 1016 UNKNOWN; 55/55 rows measured
(54 two-impl row-closed, r2182 two-impl-open), all verdicts
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn bookkeeping. The 13 forward-dup node-exact
reproduction obligations remain open (partners unmeasured). Census
stage-1 values remain arithmetic expectations pending the mount
session's fresh census gather. K-item updates deferred to the
chain owner (parallel-write avoidance).
