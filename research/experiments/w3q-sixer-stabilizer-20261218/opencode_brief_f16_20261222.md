# Brief (2026-12-22, round 7): F_2 -> F_16 base change of the 36 cubic-surface classes

State: 36 F2-isomorphism classes (K2950); F4: 25 classes (K2953); F8: exactly 30
classes (K2954/K2955); F4 and F8 isomorphism relations are incomparable.

New this round: F_16 base change (same 0/1 coefficients); F16-Frobenius = g^4;
PG(3,16) has 4369 points and 70161 lines.  Facts computed:
* F16-Frobenius classes: 7 (C1:5, C3:6, C6:9, C9:4, C11:6, C14:2, C15:4).
* An F16-rational line on X is fixed by g^4, so there are only 0,2,3,9 or 27 of
  them (formula c1+2c2+4c4 of the 27-line cycle type); enumerated by testing
  pairs P,Q of X(F16) via the 4-point test P,Q,P+Q,P+2Q (degree-3 restriction)
  with point normalisation before deduplication (without normalisation: 72
  "lines" instead of 9 over F4).  #X(F16)=257+16 t4 verified.
* F16 tangent profile: 21 distinct values on the 36 reps (10 collision groups);
  F16 two-point tangent invariant: 22 values (it splits {73248,73250}).
* F4-isomorphism persists (F4 subset F16): the 25 F4 classes.  F16 profile gives
  21 values on these 25 classes (4 merges of F4 classes), the 2-point invariant
  22 values (splits 73248/73250) -> 3 candidate merge pairs remain:
     ({66880,66881}, {66882,66891}), ({67176}, {67194,67195}), ({69968}, {69969}).
  Hence 22 <= #F16-isomorphism classes among the 36 <= 25.
* F16-Eckardt histogram {0:19, 1:6, 4:4, 5:1, 6:2, 45:4}; F16-line histogram
  {0:12, 2:4, 3:6, 9:9, 27:5}.  The four 45-Eckardt reps are 66880,66881,66882,66891.
* All 5 F8-merged groups split at F16 (F8 not a subfield of F16).
* The pair 73248/73250 is non-isomorphic over F4 (2-point), F8 (different
  Frobenius classes C15/C25) and F16 (2-point separates; F16 profile equal).
  Simple matrices (perms, diagonals, single transvections) do not give F16
  isomorphisms for the 3 candidate pairs.

QUESTIONS:
1. Red flags: is the F16 line enumeration argument sound (4-point test +
   normalisation)?  Are the bounds 22 <= N <= 25 correct?  Any pitfall with
   "F4-iso persists over F16" (F4 subset F16) or with F8/F16 incomparability?
2. Is there a cheap invariant that could separate the 3 candidate F16 merge
   pairs (they share F16 profile, 2-point invariant and line-incidence profile)?
   Or a structured search idea for F16 (e.g. 45-Eckardt split case, 9-line case)?
3. Best next step: settle F16 classes, or F32, or Aut/twist, or something else?
Be critical and concise.
