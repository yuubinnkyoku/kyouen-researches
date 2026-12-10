# e13 second-host re-execution: constructive game points (0440z, 2026-12-10)

- **What**: Cross-lane second-host re-execution of the s11 fast lane kit
  `research/experiments/e13-constructive-points-20261210` (K2037:
  independent CF principal machine, constructive game points for
  Theorem B's (<=) direction, neither classes with explicit
  coordinates, realized x hardness cross-tab). Completes the e-series
  second-host re-execution backlog (e2-e13).
- **How**: 9/9 kit files fetched zero-transcription and git-blob
  verified; provenance re-established by regenerating
  `e13_constructive_points.js` byte-identical (git blob f5ea4636) from
  the pinned `e11_corelock.js` (sha256 pin 41291ee2 OK) + `e13_block.js`;
  9/9 input pins verified; two independent runs on the second host.
- **Result**: run1 == run2 == published run1 == published run2, all
  byte-identical (sha256 5f4682cd, 33,692 B; git blob 6e776283), exit 0
  x2, E11_TOTAL_BAD=0, E13_TOTAL_BAD=0. All gates reproduced: CF
  principal machine 57/95 branches / 36,920 classes / unresolved 0,
  cross-check vs pinned e12.log 57/57 ALL MATCH; calibration 1,901/0
  false positives; 50/56 constructive game points; 7 neither classes
  with explicit coordinates (neg(377,197) up to 1,828 digits, pos(89,17)
  4 coordinates); hardF=154/hardFprime=288/hardFpp=412 all MIXED;
  K2012 corollary violations 0.
- **Epistemic status**: Reproduction kit only; no claims changed; no
  verdicts consumed; the 11x11 empty board remains UNKNOWN. Kit:
  `research/experiments/e13-constructive-points-second-host-reexec-0440z-20261210`.
- **Lane context**: n11 long-term lane, second host (sandbox; mount
  unreachable this session). check.py / build.py not run (no repo
  checkout; disclosed per convention). Sandbox host restarted
  mid-session (03:58Z) wiping local staging; all files re-staged from
  main and re-verified before the recorded runs.
