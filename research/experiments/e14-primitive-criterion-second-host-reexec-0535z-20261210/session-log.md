# Session log: e14 re-execution (s11 fast lane continuation, 2026-12-10)

## Context

The s11 fast lane published `e14-primitive-criterion-20261210`
(commit e44646c6, 05:25Z; K2038: e13CF far-field primitive criterion
fix, never-primitive 0, SKIP 6 resolution) from the same conversation
immediately before the sandbox environment was reset (~05:26Z),
wiping all local staging. This continuation re-staged the kit
entirely from published main and re-executed it on the fresh
post-reset instance, closing the loop on kit self-containedness and
determinism within the same session that published it.

## Chronology

1. Post-push fetch-back verification of the published kit: all 11
   files fetched from main; sha256 == published MANIFEST pins 11/11
   (kit scripts, README, MANIFEST, both run logs; run1 == run2
   99319df3...).
2. Environment reset observed (~05:26Z): local staging
   (e14-kit, e13-work) gone; only the fetch-back copies survived.
   Kit scripts reconstructed byte-exactly from the fetch-back copies
   (sha256 pin match 11/11 re-verified after reconstruction).
3. The 9 pinned inputs fetched fresh from their published kits and
   pin-verified 9/9 (branches_110.txt, e10.log, e3_analysis.log,
   e3_search-1..5.log from e3/e10 kits; e12.log from the e12 kit).
4. Provenance: `python3 scripts/make_e14.py` re-verified the
   e11_corelock.js (41291ee2...) and e13_block.js (118281a6...) pins,
   asserted the line-381 splice boundary, and re-generated
   `e14_primitive_criterion.js` byte-identical to the published script
   (e1c9663e..., 92,651 B).
5. Run 1: `node --no-warnings scripts/e14_primitive_criterion.js`
   (cwd = kit root, inputs input/). Exit 0, ~100s,
   E11_TOTAL_BAD=0, E14_TOTAL_BAD=0.
6. Run 2: same command, fresh process. Exit 0, ~98s, same totals.
7. Determinism: run1 == run2 == published run1 == published run2,
   byte-identical (sha256 99319df3..., 9,766 B each).

## Reproduced gates (both runs)

- S0 input pins: 9/9 OK (re-checked in-run each time); S7pre e12.log
  pin OK, 57 branch rows parsed.
- e11 S0-S6 verbatim re-run: E11_TOTAL_BAD=0; census reproduction
  95/95 each column; classes 117,170; hardFpp 39,390; DEAD2 1,458.
- S14a fixed machine vs pinned e12.log: 57/57 branch rows ALL MATCH;
  principal-live 1,060, census 301/301/46/412, DEAD-principal 580,
  nolock-principal 89, j2t-principal 0.
- S14b never-primitive hypothesis test: EMPTY (0 classes).
- S14c far firstPrimHit: 35 classes (idx 205..281,659), independent
  mod-walk verification 35/35; 6 minimal classes with full
  constructive verification (EQ+GCD+CONG+E+GCDX+ZC+CLS).
- S14d errata vs published e13: published 50 unchanged, non-minimal 0,
  SKIP 6 all resolved (firstPrimHit 3,057..5,415, constructive points
  6/6 fully verified); sweep constructive count 570 / skipped 434
  unchanged.
- S14e census confirmation: never-primitive corrections 0;
  realized 1,060 = 301/301/46/412; unrealized-live 11,912;
  neither-orbit bound 412 + 20,020 = 20,432 CONFIRMED unchanged.
- E14_TOTAL_BAD=0 (both runs).

## Deviations / disclosures

- Host: post-reset fresh instance of the authoring conversation (not a
  cross-session second host; disclosed in README). All staging was
  rebuilt from published main; zero local state carried over the reset.
- git blob SHA-1 gates not used (git unavailable on this host);
  sha256 content pins used throughout (published MANIFEST pins,
  in-script S0 pins). Content addressing is equivalent for these
  gates; disclosed.
- stderr (per-branch wall-clock progress lines, run1 1,899 B / run2
  1,897 B) not published; wall-clock ms are the only run-varying
  bytes; stdout is fully deterministic.
- No claims changed; no verdicts consumed; 11x11 remains UNKNOWN.
- check.py / build.py not run (no repo checkout on this host; per repo
  convention, disclosed). Mount unreachable this session (scheduled
  task without desktop app).
