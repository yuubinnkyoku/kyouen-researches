# 2026-12-28 (0835z fast lane) — S3/S4 shape universality, DEF4-D4/DEF5-D3/DEF5-D6 laws, DEF4-D6 complete chain (K3630)

## Session context

- Continued from K3626 (5625ced8, DEF5-D7 law + V22, published 08:50Z) in
  the same lane. Parallel lanes published K3627/K3628/K3629 (0745z,
  shape universality D5..D9) and battery recoveries (0738z/0820z/1245z).
- This session's original plan (DEF5-D6, DEF4-D4, DEF5-D3 laws + DEF4-D6
  chain closure) was completed, then extended downward: the K3629
  merged-skeleton method applied to the DEF2-D4/DEF4-D4 pair produced S4,
  and the DEF5-D3 collapse law generalized to S3.

## Results

1. **DEF4-D4 law** (NEW): H(s-4,X,s-8), s>=8, parp. Identical skeleton to
   the DEF2-D4 canon (K3622) — no value flip at D4. 66,228 fams bad=0
   (census+OOS+far-OOS s=34), TAMPER 24/24, Py xcheck bad=0.
2. **DEF5-D3 law** (NEW, lowest D-level): H(s-5,X,s-8), s>=8. Complete
   collapse: ones->0, r=0->1, r>=1->par(s). Found by a sed slip (the
   DEF4-D4 census builder enumerated H(s-5,X,s-8); the Python xcheck
   returned bad=7284 against the intended points, exposing it). 66,228
   bad=0, TAMPER 13/13, Py xcheck bad=0.
3. **DEF5-D6 law**: H(s-5,X,s-11), s>=11, par. Cross-lane equivalence with
   K3628's S6 kappa=5 verified directly (28,490 bad=0; K3621 canon vs S6
   kappa=4: 28,532 bad=0). Envelope extended to s=34 (66,134 bad=0).
4. **CB23/CB24 chain batteries**: DEF4-D6 = mex{def4d5claim, def4d4claim,
   1^def5d6claim} matches engine and K3621 canon (28,532 fams, s=10..30,
   badEngine=0 badCanon=0) — DEF4-D6 is the 10th complete claim-only
   chain. Renamed from lane-local V23/V24 to CB23/CB24: the 0745z lane's
   shape batteries (K3627/K3628/K3629) use V23..V27 for different
   batteries.
5. **S4 shape law** (NEW): kappa=1..15, s<=30, 423,270 fams bad=0, zero
   exceptions (S4 is exact even at kappa=1, like S5; S6/S7 each have one
   kappa=1 exception). 14 new full-class laws; re-derives DEF2-D4/DEF4-D4.
6. **S3 shape law** (NEW): kappa=1..15, s<=30, 424,860 fams bad=0, zero
   exceptions. The collapse is universal at D3 with kappa-independent 0/1
   constants; only the parity layer alternates. All 15 DEFk-D3 laws first
   published here. The shape-universality program now covers D3..D9.

## Method notes

- Merged-skeleton extraction (K3629 method) at D4 was trivial in
  hindsight: the DEF2-D4/DEF4-D4 pair is branch-identical, so the only
  kappa degree of freedom is the parity layer; the census itself probed
  the never-in-domain regions at kappa=1,3 and found no exceptions.
- S3 was extracted from the DEF5-D3 collapse law by the same template
  (constants 0/1 kept kappa-independent, parity alternating), then
  confirmed by the full kappa=1..15 census with zero exceptions.
- Environment resets: the 16th-wave reset (~09:21Z, reported by the 0820z
  lane) and a further reset (~09:40Z) wiped this session's working
  directory after the first full verification pass. Recovery: canon files
  re-fetched from published kits and verified by git-blob (engine
  563e361faf, claims_def4d5 7e8741a10b, claims_def4d6 4b0b6e13a3,
  claims_def2d4 8f7a5c53711e); all laws, scripts and verifications were
  rebuilt and re-run to the same results. Lesson repeated from the
  parallel lanes: publish early, keep the canon on GitHub, not in the
  sandbox.
- The DEF5-D3 sed-slip lesson: a mis-point enumeration whose values are
  internally lawful is not noise. Identify the point, then verify.

## Verification summary (all rebuilt post-reset, outputs in kit)

- DEF5-D6: 66,134 bad=0; TAMPER 27/27; Py 7,199 bad=0; XLANE 28,490+28,532
  bad=0; CB23/CB24 28,532 bad=0 each.
- DEF4-D4: 66,228 bad=0; TAMPER 24/24; Py 7,293 bad=0.
- DEF5-D3: 66,228 bad=0; TAMPER 13/13; Py 7,293 bad=0.
- S4: 423,270 bad=0 (kappa=1..15, s<=30); TAMPER 24/24 at kappa=3 AND 4;
  Py 5,353 bad=0; non-vacuity 28,610+28,584 bad=0.
- S3: 424,860 bad=0; TAMPER 13/13 at kappa=3 AND 4; Py 5,379 bad=0;
  non-vacuity 28,584 bad=0.

## Next steps

- S2/S1 probes (does the collapse deepen below D3?).
- Far-OOS extension of S4/S3 beyond s=30 at kappa=1..5.
- Structural account of why D3 collapses and D4 does not.
