# e14 cross-session re-execution: primitive criterion fix (0550z, 2026-12-10)

- **What**: Cross-session (independent conversation) re-execution of the
  s11 fast lane kit `research/experiments/e14-primitive-criterion-20261210`
  (e44646c6, K2038: e13CF event-matrix alignment fix, never-primitive 0,
  SKIP 6 resolved, all 56 target classes with explicit points). The
  authoring session's 0535z re-execution was a same-conversation
  post-reset instance; this is the cross-session re-execution it left
  available.
- **Independent double discovery**: this session had already derived the
  same bug (evW[0]=I unconditional push vs evP[0]=r conditional;
  |Q(S_r)|!=1 with lambda>256 misaligns the far-prim pairing) and the
  same six SKIP firstPrimHit values (4,081 / 3,739 / 3,057 / 4,729 /
  5,415 / 5,065, all neg(377,197)) by a pure-BigInt direct convergent
  walk before fetching the published kit; also confirmed locally that
  e12_block.js is unaffected (no evW/evP/far-prim) and why test_diff2's
  synthetic space missed the combination. Recorded in the kit's
  session-log.
- **How**: 7/7 kit files fetched zero-transcription and verified against
  the published MANIFEST sha256; provenance re-established by
  regenerating `e14_primitive_criterion.js` byte-identical (e1c9663e)
  via `make_e14.py` (d7533667) from pinned `e11_corelock.js` (41291ee2)
  + `e13_block.js` lines 1..381 (118281a6, boundary asserted) +
  `e14_block.js` (51c1b448); 9/9 input pins verified; two independent
  runs (setsid-detached; a first plain-nohup launch was killed by the
  sandbox harness mid-run and discarded).
- **Result**: run1 == run2 == published run1 == published run2, all
  byte-identical (sha256 99319df3, 9,766 B), exit 0 x2,
  E11_TOTAL_BAD=0, E14_TOTAL_BAD=0. All gates reproduced: 57/57 branch
  rows vs pinned e12.log ALL MATCH (36,920 classes, unresolved 0);
  hits>0 1,729 = formPrincipal 1,729, never-primitive 0, census
  corrections 0; far 35 classes (idx 205..281,659) with 6 constructive
  full-point verifications + 35 mod-walk minimality confirmations;
  SKIP 6 resolved 6/6 fully verified; sweep 570/434 unchanged; census
  1,060 = 301/301/46/412, unrealized 11,912, hardness 154/288/412,
  K2012 violations 0, neither-orbit bound 20,432 unchanged.
- **Epistemic status**: Reproduction kit only; no claims changed; no
  verdicts consumed; the 11x11 empty board remains UNKNOWN.
  Kit:
  `research/experiments/e14-primitive-criterion-cross-session-reexec-0550z-20261210`.
- **Lane context**: s11 fast lane, cross-session sandbox host (computer
  unreachable this session). check.py / build.py not run (no repo
  checkout; disclosed per convention). K2038 is a provisional number.
