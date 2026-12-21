# e14 re-execution: primitive criterion fix (0535z, 2026-12-10)

- **What**: Re-execution of the s11 fast lane kit
  `research/experiments/e14-primitive-criterion-20261210` (K2038:
  e13CF far-field primitive criterion event-matrix alignment bug fix,
  never-primitive 0 classes, e13 SKIP 6 resolution, far firstPrimHit
  35-class independent verification), staged entirely from published
  main on the post-reset sandbox instance of the authoring
  conversation (the environment was reset at ~05:26Z, wiping all
  local state; zero local state carried over).
- **How**: 11/11 kit sha256 pins verified via fetch-back;
  provenance re-established by regenerating
  `e14_primitive_criterion.js` byte-identical (sha256 e1c9663e) from
  the pinned `e11_corelock.js` (41291ee2 OK) + `e13_block.js`
  (118281a6 OK) with the line-381 splice boundary asserted;
  9/9 input pins verified (e3/e10/e12 kits); two independent runs.
- **Result**: run1 == run2 == published run1 == published run2, all
  byte-identical (sha256 99319df3, 9,766 B), exit 0 x2,
  E11_TOTAL_BAD=0, E14_TOTAL_BAD=0. All gates reproduced: 57/57
  branch rows ALL MATCH vs pinned e12.log (principal-live 1,060,
  census 301/301/46/412, DEAD 580, nolock 89, j2t 0);
  never-primitive EMPTY; SKIP 6 resolved at firstPrimHit
  3,057..5,415 with constructive points 6/6 fully verified (all 56
  target classes with explicit points, published 50 unchanged,
  non-minimal 0); far 35 classes independently mod-walk verified;
  neither-orbit bound 412 + 20,020 = 20,432 CONFIRMED unchanged.
- **Host disclosure**: post-reset fresh instance of the authoring
  conversation (same-session continuation, not a cross-session second
  host; disclosed). Demonstrates kit self-containedness from main
  alone and determinism on a fresh instance; a cross-session re-exec
  remains available to any lane (duplicate handling per the usual
  cross-reference convention). git blob SHA-1 gates not used (git
  unavailable on this host); sha256 content pins used throughout.
- **Epistemic status**: Reproduction kit only; no claims changed; no
  verdicts consumed; the 11x11 empty board remains UNKNOWN.
  Kit: `research/experiments/e14-primitive-criterion-second-host-reexec-0535z-20261210`.
  check.py / build.py not run (no repo checkout; disclosed per
  convention). Mount unreachable this session.
