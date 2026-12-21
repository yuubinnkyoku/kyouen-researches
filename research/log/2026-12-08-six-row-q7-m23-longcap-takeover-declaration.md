# 2026-12-08 Six-row q=7, 6x23: long-cap takeover of the orphaned SAT-side minpos sweep — declaration

## Status

Single-owner takeover declaration (publish-then-execute). The 6x23 (6,7)
SAT-side sweep was declared three times (2026-11-14 wave A `P=0..5,9..18`,
2026-11-27 minpos-rest, 2026-11-28 continuation + classes {0}/{1} first
coverage) at 262-272 s caps, but **no results were ever published** and the
lane has been silent since 2026-11-28. This session takes over the orphaned
scope with a strictly stronger protocol (long caps + leaf refinement).
Declaration-time HEAD `4b0a756a5016d65e18c52570f84b5dc17020e336`
(re-verified immediately before push; 2026-12-08T15:2xZ).

## Target

The (6,7) unresolved frontier width **6x23**. Published status: class {2}
krow=2:5 minpos 6/7/8 INDET at 262 s caps (4,968,075 / 5,055,896 /
4,935,522 conflicts, `six-row-q7-m22-class-split-20261127`); minpos
0..5, 9..18 and classes {0}/{1} declared but unpublished; the complete
two-edit surgery around the m=22 witness is NEGATIVE at both placements
(`six-row-q7-m23-two-edit-surgery-20261128`); the bounded 3-for-3 surgery
was declared and is likewise unpublished. M_{6,7} in [23, 402].

## Plan (stronger than the orphaned declarations)

1. **Long-cap first wave**: class {2} krow=2:5 minpos P = 7, 6, 8 (the
   m=22 family-geometry region; the m=22 witness itself sat at minpos=7)
   at **1500 s caps** — the (5,6) 5x22 precedent (220 s INDET -> SAT at
   194.87 s in a pinned sub-instance) and the (2,7,17) SA precedent
   (2M-budget INDET -> 4M-budget SAT) both show that cap-resistant
   frontiers can collapse under longer budgets.
2. **Rest of the sound split**: class {2} krow=2:5 minpos P = 0..5, 9..11
   (sound H-split bound floor((23-1)/2) = 11), 1500 s caps.
3. **Leaf refinement** for any 1500 s-INDET leaf: the registered
   `--maxpos=V` / `--pos2=C` / `--pos3=D` refinement encoder
   (`sat_rf3.js`, addendum registered 2026-11-28) splits a minpos leaf
   by the rightmost/2nd/3rd stone position of the pinned row —
   disjoint exhaustive partition, no symmetry argument, not combined
   with lex.
4. If class {2} finishes all-UNSAT and time remains: classes {0}/{1}
   krow=0:5 / 1:5 minpos=0 first coverage (H-mirror covers {5}/{4};
   V-mirror covers {3} via {2}).

## Decoding conventions (K0821-audit)

SAT in any deciding sub-instance => a 6x23 row-deficient maximal safe
witness exists => **M_{6,7} >= 24** (range becomes [24, 402], frontier
moves to 6x24). UNSAT at a sub-instance => absence for that sub-instance
only. INDET at cap => honest negative, not absence. Dual verification on
any SAT: sat.js verifyConfig (census-free) + a fresh Python exact-Fraction
verifier + negative controls (remove -> not maximal, add -> rejected) +
cold pair on the deciding CNF.

## Engine and calibration (disclosed preliminary work, both PASS bit-exact)

- Scripts byte-clones of the published m22 kit: sat.js `fcc0cfd8...`,
  sat2.js `14ceb854...`, sat3.js `e04581eb...` (sha256 verified against
  the kit MANIFEST before any run).
- kissat 4.0.4 official linux-amd64 binary, sha256
  `21da5d984e38b74f620f14c62442f834f27b9158decdb722540d97f98aac93a1`.
- **Pre-declaration calibrations (disclosed)**: (1) 6x20 q=7 class {2}
  positive control: SAT, **641,859 conflicts bit-exact** with the
  published control; (2) 6x22 q=7 class {2} krow=2:5 minpos=7 deciding
  instance: SAT, **2,050,424 conflicts bit-exact**, published witness
  geometry. All NEW measurements (6x23 sub-instances) run after this
  declaration commit.

## Scope and non-claims

- Witness existence search only. No absence claim beyond decided
  sub-instances; no claim about the M_{6,7} exact value; upper bound
  402 (K0806/K0318 substitution) unchanged.
- Standard 11x11 empty board, 19 central-reply roots, two-stone root
  {60,27}, third move {100,108}, S2, all closure classes: UNKNOWN at
  all times; verdicts not consumed; conflict counts are bookkeeping.
