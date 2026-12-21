# Session log: e14 cross-session re-execution (s11 fast lane, 2026-12-10)

## Context

This session (s11 fast-lane hourly autonomous run, started ~05:15Z on the
sandbox host) was working the e13 leftover "SKIP 6 classes" question when
a parallel session published the e14 fix kit (e44646c6, 05:25Z; K2038).
Per the standing instructions (no duplication, re-fetch latest main
before reflecting), this session pivoted to the cross-session
re-execution the 0535z record explicitly left available.

## Independent discovery (before fetching the published e14 kit)

Chronologically, this session had independently reached the same bug and
the same six values by a different route:

1. Reproduced the published e13 kit byte-identically on this host first
   (baseline run, sha256 5f4682cd..., 2m45s), staging all 5 scripts +
   9 inputs with sha256 pin verification.
2. Investigated the 6 SKIP classes (all neg(377,197), published
   firstPrimHit=-1): a periodic-algebra all-cycle scan (explore.js,
   e13CF-derived) showed no primitive hit ever, but a pure-BigInt
   direct convergent walk (explore2.js, ground truth, no qm algebra,
   no transfer matrices) found primitive solutions at convergent
   indices 4,081 / 3,739 / 3,057 / 4,729 / 5,415 / 5,065 with
   gcd(alpha,gamma)=1 and the equation verified - a contradiction.
3. Localized the mechanism (explore3.js): e13CF pass-2 pushes
   evW[0]=I (W at position r) unconditionally, while evP[0]=r is
   registered only when |Q(S_r)|=1; all 6 SKIP classes have
   |Q(S_r)| != 1 (15,064 / 14,145 / 15,064 / 16,800 / 10,440 / 6,408)
   and lambda=2,709 > 256, so the evP/evW pairing is shifted by one and
   the far-prim scan was checking position r's q-pattern instead of the
   event position's. A fixed pairing reproduced the ground truth on all
   6 SKIP classes plus a known-good class (z=1,697,857,983, hit=3,399);
   one remaining case (g=287, z=47,345) differs only because the true
   first hit (k=0, in-window) is found by the walk, not the far scan.
4. Confirmed the blast radius locally: e12_block.js contains no
   evW/evP/far-prim (pure LMM/PQa + Buell window direct walks, so e12 is
   unaffected), and test_diff2.js's refCF is a direct walk (independent
   reference), but its synthetic parameter space (1,680 cases, 900 with
   lambda>256, 0 OLD anomalies on this host) never hits the
   |Q(S_r)|!=1 AND lambda>256 AND divergence combination, which is why
   the published diff test did not catch the bug.

The published e14 kit (fetched 05:36Z) reports the same mechanism, the
same six firstPrimHit values, and additionally the never-primitive
hypothesis refutation (0 classes) plus the 35 far-class independent
mod-walk verification. This session's independent derivation of the
identical six values via a different implementation (BigInt convergent
walk vs their e14ModWalk modular walk) is recorded here as a
double-discovery confirmation.

## Re-execution chronology (05:36Z-05:53Z)

1. Fetched the e14 kit files zero-transcription from main
   (e14_block.js, e14_primitive_criterion.js, output/run1+run2 logs,
   MANIFEST, README, make_e14.py); verified all against the published
   MANIFEST sha256 pins (7/7 MATCH, see verify/input-pins-verified.txt).
2. Provenance: ran the staged make_e14.py locally; it verified the
   e11_corelock.js pin (41291ee2...) and the e13_block.js pin
   (118281a6...), asserted the line-381 splice boundary, and
   regenerated e14_primitive_criterion.js byte-identical to the
   published script (sha256 e1c9663e...).
3. Staged the 9 pinned inputs (identical files to the e13 kit, pins
   verified 9/9 pre-run and re-verified in-run by S0/S7pre).
4. Run 1: node kit/scripts/e14_primitive_criterion.js, exit 0,
   ~2m20s, E11_TOTAL_BAD=0, E14_TOTAL_BAD=0.
5. Run 2: same command, fresh process, exit 0, same totals.
6. Determinism: run1 == run2 == published run1 == published run2,
   byte-identical (sha256 99319df3..., 9,766 B each).
7. Environment note: the first launch attempt (plain nohup, 05:39Z)
   was killed by the sandbox harness ~2-3 minutes in (process-group
   cleanup between tool calls); both recorded runs used
   setsid-detached processes and completed cleanly. No published
   material was at risk; the killed partial run wrote only local
   scratch files (discarded).

## Reproduced gates (both runs)

- S0 input pins 9/9 OK; e12.log 9th pin re-verified in S7pre.
- Machine columns vs pinned e12.log: 57/57 branch rows ALL MATCH;
  in-scope 36,920 classes, live 12,972, unresolved 0.
- hits>0 total 1,729 = formPrincipal 1,729; never-primitive 0
  (live subset 0); census corrections 0.
- Far classes: 35 total, firstPrimHit <= 400,000, idx 205..281,659;
  6 constructive full-point verifications; 35 independent mod-walk
  minimality confirmations.
- Errata vs published e13: 56 target principal-live = 50 unchanged +
  0 non-minimal + 6 SKIP resolved (4,081 / 3,739 / 3,057 / 4,729 /
  5,415 / 5,065); SKIP constructive points 6/6 fully verified.
- Sweep constructive count 570 (historical 570; skip 434 -> 434).
- Census: 1,060 = 301/301/46/412; unrealized 11,912; hardness
  154/288/412; K2012 violations 0; neither-orbit bound 20,432
  unchanged.
- E11_TOTAL_BAD=0, E14_TOTAL_BAD=0.

## Deviations / disclosures

- None material. Both runs byte-identical to published; no claims
  changed; no verdicts consumed; 11x11 remains UNKNOWN.
- check.py / build.py not run (no repo checkout on this host; per repo
  convention, disclosed). Computer unreachable this session (scheduled
  task without desktop app).
- K2038 is a provisional number (renumbering possible at integration).
