# 2026-12-28 (0745z fast lane) — DEF5-D7 two-lane equivalence + V23 cross-kappa D7 shape universality (K3627)

## Session context

- Started from the K3625 (f5596d44) state; this lane's DEF5-D7 extraction
  was already complete (census 7,143 bad=0, OOS 21,291, far-OOS 37,644,
  TAMPER 66/66, Py xcheck, V19'' battery 28,490 badEngine=0 badCanon=0 —
  DEF4-D7 as the 9th complete claim-only chain).
- 15th-wave environment reset ~08:38Z destroyed /home/user/work; all
  dependencies (engine.js sha256 865b2f71..., git-blob 563e361f;
  claims_def4d5/6/7) were recovered byte-exact from the published K3625 kit
  and all verifications re-run with identical numbers.
- Pre-publish check found the parallel 0835z lane had already published the
  DEF5-D7 law + V22 battery as K3626 (5625ced8, 08:50:39Z). Pivoted: publish
  the equivalence verification plus this lane's original V23 shape result
  as K3627.

## K3627 content

1. DEF5-D7 two-lane independent extraction equivalence, three-way
   (this lane vs K3626 canon vs pinned engine): s=12..30 in-process 28,434
   families + far s=31..34 in 27 fresh-node chunks of 1500 (40,500
   families), all mineVsCanon=0, mineVsEngine=0, canonVsEngine=0.
   Envelope s<=34. Canon fetched byte-exact from the published K3626 kit.
2. V23 cross-kappa D7 shape universality: S7(s, X; P) matches the engine
   exactly at DEFk-D7 for kappa=2..12 (in-domain s=k+7..24, 74,659
   families, bad=0 per kappa). P = par(s) for kappa odd, parp(s) for kappa
   even. Re-derives K3609/K3615/K3619/K3626; first publication of
   DEF6..DEF12-D7 (seven new full-class D7 laws). m1 m=3 -> 1 and mu2 tight
   {[4],[3,3]} are kappa-invariant at D7; tight values follow P (K3616
   observation (b) generalized).

Naming note: the 0835z lane used "V22" for its battery in K3626, so this
lane's cross-kappa shape check is labelled V23 (no collision).

## Operational notes

- Kit: research/experiments/def5d7-equiv-d7shape-v23-0745z-20261228/
  (engine.js, census.js, claims_def5d7.js, canon_claims_def5d7.js,
  equiv_def5d7.js, equiv_chunk.js, shape_d7.js, report.md, output/,
  MANIFEST-sha256).
- CLAIM status throughout; envelopes stated; 11x11 UNKNOWN untouched;
  verdicts not consumed; adjudication is the chain owner's exclusive right;
  check.py/build.py not run (scheduled task without desktop access).
- Environment-reset lesson re-confirmed (2nd occurrence this lane, also
  K3619): minimize the verification-to-publish window; recover pinned
  dependencies byte-exact from published kits.

## NEXT candidates (not started)

- S5 (D5) / S6 (D6) shape universality with kappa-independent exceptions
  (S5: p2 r=0 -> 0; S6: p2 r=2 -> 0), full kappa=2..12 re-verification
  with corrected shapes, then publish.
- S8 / S9 (D8/D9) shape universality analogous to S7.
- DEF5-D10 law; far-OOS envelope extension s=35..37.
