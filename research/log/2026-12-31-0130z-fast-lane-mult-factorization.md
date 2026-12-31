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

4. **Certified first occurrences of mult = 11 and mult = 14**
   (continuation, certified complete enumeration; new scanner
   `mult_first.js`, report `output/mult_first_M11_M14.txt`):
   **mult 11 first at s = 2,176,072,747,695**
   (`n = 17^10 * 2348862564617`, `D = 22`, `S = 0`), complete to
   `1e16` (342 spans); **mult 14 first at s = 146,335,776**
   (`n = 2^3 * 17^6 * 73 * 1519129`, `D = 28`, `S = 0`), complete to
   `1e11` (368 spans). Certification: every admissible f-vector for
   `mult = M` has max split exponent >= `emin(M)` (11: 10; 14: 6),
   so every solution s lies in a Hensel root class
   `s = +-r mod p^emin` for some split prime
   `p <= (S_cap^2+8)^(1/emin)` (56 split primes for M=11, 149 for
   M=14); enumerating all classes, factoring each candidate and
   applying the proved closed form is therefore a complete
   enumeration. Both first hits triple-verified (scanner +
   independent sympy factorization + constructive Z[sqrt2] combo
   system: 22->11 and 28->14 solutions, all satisfying the
   canonical equation); all 342+368 hits re-verified post-scan
   (refactorization + closed form, 0 failures); negative controls
   reproduce 3@915, 4@309, 5@6984, 9@149365 with matching
   factorizations and find no 11/14 hit below 9e7 (census
   consistent). Erratum to the sentence above (and to kit README
   section 4, corrected in its section 7): the mult-14 pattern
   `p^2 q^6` is wrong (`D = 21`, i.e. mult 10; correct two-prime
   pattern `p^3 q^6`, and `p q^6 r` also works), and "10th order or
   higher" holds only for mult 11: mult 14 needs just a 6th power,
   hence first occurs at 1.46e8, just above the 9e7 census bound.
   With these, all mult values 1..16 have certified first
   occurrences; the smallest unresolved value is 17 (emin = 8,
   patterns of D = 34/35, min pattern `p q^8`).

5. **Structure corollary and growth observations** (kit README
   section 8, item K8269 continuation 2):
   - **Corollary 8.1 (proved)**: `n = s^2+8 = 2^a p^e q` with
     `p = 1 (8)` prime, `q` prime, odd part `1 (8)` implies
     `mult(s) = e+1`. First occurrences of mult 3, 5, 7, 11 are
     exactly of this type.
   - **Proposition 8.2 (proved)**: e+1-type spans for mult M
     satisfy `s >= isqrt(17^(M-1)*41 - 8)`; hence the first
     occurrences of mult 9 (149365 < 534795), 13 (63977712 <
     154555853), 15 (21123829 < 2627449502) are provably not of
     e+1 type (patterns {2,2,1}, {2,2,2}, {4,2,1}); mult 17 e+1
     bound: s >= 44,666,641,544.
   - **Lemma 8.3 (proved)**: `s^2+8` is never a square for
     `s >= 3` (`8 = (t-s)(t+s)` forces `s = 1`), so a pure
     `p^4 q^6` realization of mult 17 is impossible; every {4,6}-
     type span carries `2^3 || n` (s = 0 mod 4) or another
     odd-exponent factor.
   - Observations: pattern shares (mult 11: 64% `17^10 q`, 30%
     inert square; mult 14: 64% `17^6 q r`), counting-function
     growth consistent with linear `N_M(S) ~ C_M S` (local
     slopes 0.84-0.86 for M=11 at 1e15-5e15, 0.88-1.07 for M=14
     at 1e10-5e10), prime-pattern hit rate 2.2% vs heuristic
     `1/ln m ~ 2.3%`.

## Publications

- experiment: research/experiments/three-row-q4-mult-factorization-20261231/
  (README with full proof, scripts factor_mult.js / combo_windows.js /
  verify_battery.js / spot9e7.js / mult_first.js, outputs
  verify_1e5.json / verify_1e7.json / verify_3e7.json / census_9e7.txt /
  spot_frontier_9e7.txt / mult_first_M11_M14.txt, MANIFEST-sha256)
- item: research/knowledge/items/K8269-three-row-q4-comp2-mult-closed-form.md
  (status computed -> proved; 0130z continuation section appended)
- this log.

## Next tasks (handed to the lane pool)

- s-side dual route to `mu_rho_inf` (0100z-cont README section 6
  duality note): `T(S) = sum mult(s)` as a split-prime divisor problem
  over `s^2+8`, dual to the K8268 u-side Dirichlet engine.
- mult 11/14 first occurrences beyond 9e7: RESOLVED this session
  (certified, see Results 4). Remaining extensions: mult 14 census
  1e11 -> 1e12 (0200z declared scope (b) extension), mult 17 first
  occurrence (emin = 8, patterns of D = 34/35, min pattern p q^8).
- LR-type constant for `N(S)`: new points 0.4806 (3e7), 0.4798 (9e7).

## Coordination event 2 (0200z declaration, resolved)

At 02:10:51Z, after this lane's mult-11/14 scans had completed and
been triple-verified, the parallel 0200z fast lane published a
publish-then-execute declaration (commit 9bbcc7d4, item K8270
provisional) claiming the same scopes: (a) mult 11 first occurrence
to 1e15, (b) mult 14 to 1e12, (d) the p^2 q^6 erratum. Since this
lane's certified enumeration was already complete before the
declaration timestamp (mult 11 to 1e16, deeper than the declared
1e15; mult 14 to 1e11), the results are published here rather than
discarded. The 0200z declaration scopes (a), (b) (first-occurrence
determination) and (d) are thereby resolved; not covered here and
left to the 0200z lane: (c) forced-mult classification for all
split exponents <= 5, (e) dual-route measurements, and the mult-14
census extension 1e11 -> 1e12.

## Conventions disclosure

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's prerogative; repo check tools not executed (no local
checkout; disclosure per lane convention); user PC unreachable
(scheduled task).
