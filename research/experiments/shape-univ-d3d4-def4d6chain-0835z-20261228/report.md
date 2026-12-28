# D3/D4 shape universality, DEF4-D4/DEF5-D3/DEF5-D6 laws, DEF4-D6 complete chain (0835z lane, 2026-12-28)

Kit: `research/experiments/shape-univ-d3d4-def4d6chain-0835z-20261228/`
Item: `research/knowledge/items/K3630-d3d4-shape-univ-def4d6chain.md`
Log: `research/log/2026-12-28-d3d4-shapes-def4d6chain.md`

Engine: pinned `engine.js` (sha256 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d, git-blob 563e361faf), byte-identical to the K3626 kit copy, re-fetched and re-verified after the environment reset.

Kit note: the per-law census/check/OOS/far-OOS scripts for the three laws
(def5d6, def4d4, def5d3) are deterministic templates; `gen_scripts.sh`
regenerates all 15 of them verbatim (single source of truth, following the
0745z lane's parameterized census.js convention), so only the generator is
kept in the kit. All other scripts are per-file as in K3626.

## Results

1. **DEF4-D4 full-class law (NEW).** H(s-4, X, s-8), s>=8, value function
   parp(s). Branch-by-branch IDENTICAL to the DEF2-D4 canon (K3622, kit
   `def2d4-law-v10cc-0735z-20261228/claims_def2d4.js`, git-blob 8f7a5c53711e):
   same skeleton, same constants, same parp — a cross-kappa same-skeleton
   pair at D4 with NO value-function flip (unlike the D7 pairs).
2. **DEF5-D3 full-class law (NEW, lowest D-level law so far).**
   H(s-5, X, s-8), s>=8. COMPLETE COLLAPSE: the whole class structure
   (m1/p2/p3/mu2/mu3/mu4/mu5) vanishes; ones -> 0 uniformly, non-ones r=0 -> 1
   uniformly (every class), r>=1 -> par(s) (no exceptions). Discovered by a
   sed slip while building the DEF4-D4 census (R argument left at s-5, z set
   to s-8): the mis-enumeration was exposed by the Python xcheck
   (bad=7284 vs the intended DEF4-D4 points), identified, and verified as
   the DEF5-D3 point.
3. **DEF5-D6 law (independent extraction, K3628-consistent, envelope
   extended).** H(s-5, X, s-11), s>=11, value par(s) (kappa=5 odd). Skeleton
   = DEF4-D6 (K3621) with the parp->par flip. Cross-lane equivalence with
   the 0745z lane's S6 shape law (K3628) verified directly: def5d6claim vs
   s6(s,X,par) on 28,490 families (s=11..30) bad=0; def4d6claim (K3621 canon)
   vs s6(s,X,parp) on 28,532 families (s=10..30) bad=0. This kit's
   verification envelope reaches s=34 (beyond K3628's s<=30 census).
4. **CB23/CB24 chain batteries: DEF4-D6 is a COMPLETE claim-only chain
   (10th).** CB24: def4d6 = mex{ A: def4d5claim (K3625, git-blob 7e8741a10b),
   B: def4d4claim (this kit), C: 1 ^ def5d6claim (this kit; gate s>=11) }
   reproduces the raw engine H(s-4,X,s-10) AND the K3621 canonical
   def4d6claim (git-blob 4b0b6e13a3) on 28,532 families (s=10..30),
   badEngine=0 badCanon=0. CB23 (B-child still raw-engine) passes equally.
   Complete claim-only chains so far: DEF2-D9/D8/D7, DEF3-D9/D8, DEF4-D9/D8/D7
   (K3626), DEF4-D6 (this kit).
   (CB = chain battery; renamed from the lane-local V23/V24 to avoid the
   0745z lane's shape-battery V-series V23..V27 of K3627/K3628/K3629.)
5. **S4 shape universality (NEW): D4, kappa=1..15, s<=30, 423,270 families,
   bad=0 — NO exceptions at any kappa** (cleaner than S6/S7, which each have
   one kappa=1 exception family; S4 joins S5 in being exact at kappa=1).
   S4(s,X;P): ones -> P(s); m1: m=2 -> 1, else r=0 -> 0, r=1 -> 1, r>=2 ->
   P(s); p2: r=1 -> 1 else P(s); mu>=3 (five-class unified): r=0 -> 0,
   r=1 -> 1, r>=2 -> P(s); mu2: r=1 -> 1 else P(s). P = par(s) kappa odd,
   parp(s) kappa even. Extracted by the K3629 merged-skeleton method: the
   DEF2-D4/DEF4-D4 pair is branch-identical, so the only kappa degree of
   freedom is the parity layer. New full-class laws first published here:
   DEF1-D4, DEF3-D4, DEF5-D4..DEF15-D4 (14 laws); re-derives DEF2-D4 (K3622)
   and DEF4-D4 (this kit).
6. **S3 shape universality (NEW): D3, kappa=1..15, s<=30, 424,860 families,
   bad=0 — NO exceptions at any kappa.** The complete collapse is universal
   at D3: S3(s,X;P): ones -> 0, non-ones r=0 -> 1, r>=1 -> P(s), with the
   0/1 constants kappa-INDEPENDENT and only the parity layer alternating.
   All 15 laws DEF1-D3..DEF15-D3 are first published here (D3 was
   unpublished before this kit). This extends the shape-universality program
   of K3627/K3628/K3629 downward to cover D3..D9; D3 is the first level
   where the class structure fully collapses.

## Verification layers

- DEF5-D6: census s=11..24 (7,199) + OOS s=25..30 (21,291) + far-OOS
  s=31..34 (37,644, 27/27 chunks) = 66,134 families bad=0; TAMPER 27/27
  single-branch mutations detected (s=11..28); independent Python
  raw-recursion xcheck 7,199 bad=0; cross-lane S6 equivalence 28,490 bad=0.
- DEF4-D4: census s=8..24 (7,293) + OOS 21,291 + far-OOS 37,644 = 66,228
  bad=0; TAMPER 24/24 (per-class splits for the five-class mu>=3
  unification); Python xcheck 7,293 bad=0.
- DEF5-D3: census s=8..24 (7,293) + OOS 21,291 + far-OOS 37,644 = 66,228
  bad=0; TAMPER 13/13 (class-conditional mutations prove the collapse
  uniformity per class); Python xcheck 7,293 bad=0.
- S4: full census kappa=1..15 s<=30 (423,270 bad=0, per-kappa outputs in
  output/shape_d4_k*.out); TAMPER 24/24 at kappa=3 AND at kappa=4 (every
  mutation detected at both parities); Python xcheck kappa=3,4 s<=20 (5,353
  bad=0); non-vacuity: S4(kappa=2) = def2d4claim canon (28,610 bad=0),
  S4(kappa=4) = def4d4claim (28,584 bad=0).
- S3: full census kappa=1..15 s<=30 (424,860 bad=0); TAMPER 13/13 at
  kappa=3 AND kappa=4; Python xcheck kappa=3,4 s<=20 (5,379 bad=0);
  non-vacuity: S3(kappa=5) = def5d3claim (28,584 bad=0).
- CB23/CB24: 28,532 families each, badEngine=0 badCanon=0.

## Method / incident notes

- 15th/16th-wave environment resets hit this session too: the first reset
  (~09:40Z) wiped the working directory after the first full verification
  pass had completed (all counts above were re-achieved after rebuild; the
  canon files were re-fetched from the published kits and verified by
  git-blob: engine 563e361faf, claims_def4d5 7e8741a10b, claims_def4d6
  4b0b6e13a3, claims_def2d4 8f7a5c53711e). The tamper scripts were rebuilt
  with equivalent mutation coverage (per-mutation DETECTED lines in the
  outputs).
- The DEF5-D3 discovery (sed slip) is retained as a lesson: a mis-point
  enumeration whose values are internally lawful is not noise; identify the
  point first, then verify.
- All laws are CLAIMs, not theorems. Envelopes: per-law s ranges above;
  shapes kappa=1..15, s<=30 per kappa. No universal statement over all
  s/kappa is made. 11x11 empty board UNKNOWN, untouched; verdicts NOT
  consumed; WIN/LOSS adjudication is the chain owner's exclusive right;
  check.py/build.py not run (scheduled task without desktop access).

## Next steps (candidates)

- S2/S1 probes: does the collapse deepen below D3? S3's class-free
  structure suggests D2/D1 may collapse to r-only or even constant laws.
  (DEF4-D3 = S3 kappa=4 and DEF5-D5 = S5 kappa=5 are already covered by the
  S3 census here and K3628's S5 census respectively.)
- Extend far-OOS for S4/S3 beyond s=30 at selected kappa (1..5).
- A structural account of WHY D3 collapses and D4 does not (D4 keeps the
  five-class mu>=3 unification and the m=2 singularity; D3 loses both).
