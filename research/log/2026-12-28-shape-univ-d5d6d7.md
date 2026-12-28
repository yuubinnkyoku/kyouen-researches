# 2026-12-28 (0745z fast lane) — D5/D6/D7 shape universality kappa=1..15 (K3628)

## Session context

- Continued from K3627 (published 09:0xZ, commit 75186051): DEF5-D7
  two-lane equivalence + V23 S7 D7 shape universality kappa=2..12.
- The K3627 session had tentative (unverified) S5/S6 shapes with
  kappa-independent p2 exceptions; this session implemented, corrected,
  and fully verified them, then extended all three shapes to kappa=1..15
  with envelope s<=30 per kappa.

## K3628 content

1. **V24 S5 (D5)**: exact for kappa=1..15, 421,195 families bad=0
   (kappa=1 via probe: 28,610 fams bad=0; kappa=2..12: 311,594;
   kappa=13..15: 80,991). No exceptions anywhere.
2. **V25 S6 (D6)**: kappa=2..15 exact (389,901 fams bad=0); kappa=1 has
   exactly one exception family (s=8, X=[2,2,2,1,1], engine 2 vs 0).
3. **V23-ext S7 (D7)**: kappa=2..15 exact at s<=30 (386,440 fams bad=0);
   kappa=1 has exactly one exception family (s=8, X=[3,3,2], engine 0 vs
   par(8)=2), outside the published DEF1-D7 domain (s>=11); S7 holds at
   kappa=1 for s=9,10.
4. New full-class laws first published: 13 D5 laws (DEF1/3/5..15-D5),
   12 D6 laws (DEF1/5..15-D6), 3 D7 laws (DEF13/14/15-D7). Re-derives
   DEF2-D5 (K3612), DEF4-D5 (K3625), DEF2/3/4-D6, DEF2..12-D7
   (K3609/K3615/K3619/K3626/K3627).
5. Structural: p2 exceptions kappa-independent for kappa>=2, witnessed
   only at odd kappa (parp(even s)=0 coincidence — tamper mut1 invisible
   at kappa=4, detected at kappa=3); kappa=1 boundary sharp (S5 exact,
   S6/S7 one family each, both at s=8).
6. Verification: pinned engine (sha256 865b2f71, git-blob 563e361f);
   9-mutation tamper suite (all detected, mut1/even-kappa coincidence
   explained); independent Python raw-recursion xcheck 8 runs bad=0;
   kappa=1 probe lists ALL bads.

## Operational notes

- Kit: research/experiments/shape-univ-d5d6d7-k1-15-0745z-20261228/
  (engine.js, census.js, shape_d5.js, shape_d6.js, shape_d7.js,
  probe_k1.js, tamper_shape.js, xcheck_shape.py, xcheck_shape_s7.py,
  report.md, MANIFEST-sha256, output/ 10 files).
- SMAX=30 runs need --max-old-space-size=4000 (default heap OOMs at
  s>=25 for small kappa; s<=24 runs are fine at default).
- shape_d7.js here is the K3627 code plus an SMAX env extension; the
  kappa=2..12 s<=24 numbers re-derive K3627's published outputs.
- CLAIM status throughout; envelopes stated; 11x11 UNKNOWN untouched;
  verdicts not consumed; adjudication is the chain owner's exclusive
  right; check.py/build.py not run (scheduled task without desktop
  access).

## NEXT candidates (not started)

- S8/S9 (D8/D9) shape universality (DEF1..5-D8/D9 extraction kits exist:
  def1-d8/d9, def2-d8/d9, def3-d8/d9, def4-d8/d9, def5d8-d9).
- kappa=16..20 thin-range confirmation; far-OOS s=31..34 chunks.
- Proof attempt: par/parp alternation and p2 exceptions from the engine
  recursion (move C is the only z-dependent move; parity structure may be
  inducible on s).
