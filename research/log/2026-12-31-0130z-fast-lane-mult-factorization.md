# 2026-12-31 0130z fast lane: mult(s) factorization law (K8269) - proof, erratum, 9e7 census

Declaration: commit c4fa28a2 (scopes (a)-(d) below). Companion
declaration log:
research/log/2026-12-31-0130z-fast-lane-mult-factorization-declaration.md.
This record closes the declared work.

## Coordination event and resolution

While this lane was executing scope (a), the parallel 0100z
continuation session published commit 969c154d (01:34:03Z): item
K8269 (closed form `ceil(prod_{p=1(8)}(f+1)/2) - pell(s)`),
machine-verified to 1e6 with two independent systems, with a
coordination note claiming it "supersedes 0130z declaration scopes
(a)+(b)" because "their (D-S)/2 needs the pell correction
(counterexamples 48/1632/55440, non-spans 8/280/9512)".

Resolution (this lane, recorded in kit README section 2 and item
K8269):

- The declared formula was `mult(s) = (D - S)/2` with
  `S = 1` iff all split exponents even (declaration text, commit
  c4fa28a2). The cited spans have `D = 3, S = 1` (value 1, matching
  census) and the non-spans `D = 1, S = 1` (value 0): they refute the
  S-uncorrected `ceil(D/2)`, not the declared form.
- Theorem 3 (kit README section 2): `pell(s) = 1` iff `S = 1` iff
  `s = 4y` with `w^2 - 2y^2 = 1` (2-adic argument). Hence
  `ceil(D/2) - pell(s) = (D - S)/2` identically: the two closed forms
  are the same theorem. No mathematical disagreement; the supersede
  claim is recharacterized as a misreading of the declared form.
- The 0100z-cont item left exactly one piece unproven (window-hit
  existence for non-middle classes; their status: computed). This
  lane's scope (a) produced that proof (descent + neighbour-exit +
  automatic window conditions incl. the empty lower cut
  `(s, sqrt(n)]`), upgrading the closed form to a universal theorem
  for all `s >= 3`. Status of K8269: computed -> proved.

Scopes (c) (1e7 formula census) and (d) (3e7 extension) were handed
back by 969c154d and completed here, extended to 9e7.

## Results

1. **Universal proof of the mult closed form** (all `s >= 3`):
   `mult(s) = (D - S)/2 = ceil(D/2) - pell(s)`; 0 if some `q = 3 (8)`
   divides `s^2+8` oddly. Full proof in kit README section 2
   (class count D via UFD; conjugation involution; reduction
   existence/uniqueness per conjugate pair; middle class boundary
   `X = sqrt(2n), W = X/2`; window = reduced zone; empty lower cut).
   Finite consequences machine-verified: G1-G5 battery all PASS
   (formula vs root-class census 1e5; constructive third system
   14,368 spans at 1e5 with solution-set equality; brute 2e4;
   censuses 1e7/3e7/9e7).

2. **Erratum**: the published K8267/K8268 first-occurrence tables
   omit `mult = 3`. `mult(915) = 3` (`n = 17^2 * 2897`), solutions
   `(58,126), (72,161), (128,369)`, three independent systems agree
   (re-verified this session). 6,359 mult-3 spans at 1e7, 47,793 at
   9e7. `T/N/mu_rho` values and the structure theorem are unaffected.
   K8267/K8268 files not edited (K8154/K8159 precedent).

3. **Census to 9e7** (formula engine, 32 s): new first occurrences
   `15@21123829, 36@14323659, 48@20227929, 64@29624367` (max mult =
   64, not 32; `n = 17*41*113*137*241*281*1201`, seven split primes)
   and `7@73923069, 13@63977712, 40@64888833`. Frontier spans
   spot-verified with the constructive BigInt system + independent
   Pollard-rho factorization (patterns `p^6 q`, `p^2 q^2 r^2`,
   `p^4 q r s t`; all MATCH). `mu_rho(9e7) = 0.247969` (oscillation
   around `mu_rho_inf = 0.2479734` continues: 0.247951 -> 0.247986 ->
   0.247969). `N*sqrt(ln S)/S`: 0.4814 -> 0.4806 -> 0.4798 (inside
   the 0100z-cont LR bracket, decaying toward ~0.477). Absent mults
   at 9e7: 11, 14 (need 10th+ prime powers: `p q^10 / p^21 / p^22`,
   `p q^13 / p^2 q^6 / p^27 / p^28`).

## Publications

- experiment: research/experiments/three-row-q4-mult-factorization-20261231/
  (README with full proof, scripts factor_mult.js / combo_windows.js /
  verify_battery.js / spot9e7.js, outputs verify_1e5.json /
  verify_1e7.json / verify_3e7.json / census_9e7.txt /
  spot_frontier_9e7.txt, MANIFEST-sha256)
- item: research/knowledge/items/K8269-three-row-q4-comp2-mult-closed-form.md
  (status computed -> proved; 0130z continuation section appended)
- this log.

## Next tasks (handed to the lane pool)

- s-side dual route to `mu_rho_inf` (0100z-cont README section 6
  duality note): `T(S) = sum mult(s)` as a split-prime divisor problem
  over `s^2+8`, dual to the K8268 u-side Dirichlet engine.
- mult 11/14 first occurrences beyond 9e7 (needs BigInt census past
  the `s^2+8 < 2^53` boundary, or a targeted search on
  `p q^10 / p^2 q^6`-type factorization patterns).
- LR-type constant for `N(S)`: new points 0.4806 (3e7), 0.4798 (9e7).

## Conventions disclosure

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's prerogative; repo check tools not executed (no local
checkout; disclosure per lane convention); user PC unreachable
(scheduled task).
