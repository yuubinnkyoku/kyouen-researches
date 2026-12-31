# three-row-q4-mult-first-occurrence-20261231 (K8270)

3xM q=4 comp2: exhaustive first-occurrence search for **forced** mult values
(mult values that cannot be realized with all split exponents f <= 5),
executed by the 2026-12-31 0200z fast lane under the declaration
`research/log/2026-12-31-0200z-fast-lane-mult-first-occurrence-declaration.md`
(commit 9bbcc7d4).

## Context

K8269 (proved): mult(s) = (D-S)/2 with D = prod_{p=1(8), p^e || s^2+8} (e+1),
S = 1 iff all split exponents are even. The 9e7 census left mult = 11 and 14
absent. The 0130z continuation (commit 25673f04) certified both first
occurrences (11 @ 2176072747695 to 1e16, 14 @ 146335776 to 1e11) and the
census erratum, and left declaration scopes (c), (e) and the mult=14
1e11->1e12 extension to this lane. This kit delivers those scopes.

## Results (see output/results_summary.txt for the full record)

1. **Achievability classification (exact)**: m is realizable with all
   split exponents f <= 5 iff (2m is 5-smooth) or (2m+1 = 3^a 5^b).
   60 of the mult values 1..100 are forced (need some f >= 6); 145 of 1..200.
2. **Exhaustive search** (every forced-mult span has some split p with
   p^6 | s^2+8, so enumerating all s <= Smax on the p^6 progressions of all
   split primes p <= (Smax^2+8)^(1/6) is complete):
   - search6 to Smax = 1e13: 295 split primes, 833003 candidates,
     172831 spans fully factored. Complete for every forced mult <= 1e13.
   - search11 to Smax = 1e15 (mult=11-specific, p^10 classes): 992
     candidates, 205 spans. Complete for mult=11 <= 1e15.
3. **First occurrences of forced mults** (all constructive-verified,
   canonical equation checked in BigInt per hit, solutions distinct):
   11@2176072747695 (0130z lane, reproduced here), 14@146335776 (ditto),
   21@14749565021, 28@1953632727, 42@158512925985, 44@4192066648144,
   56@9098353151, 63@1065169016901, 84@90831182509, 168@8082200976753.
4. **Absences**: 51 forced mults <= 100 (135 <= 200) proven absent <= 1e13.
   The smallest mult with no known occurrence remains 17 (absent <= 1e13).
5. **mult=14 extension**: 368 spans <= 1e11 (matches the 0130z count
   exactly), 3630 <= 1e12, 34006 <= 1e13; first occurrence unchanged.

## Verification gates (all PASS)

- G1 (`scripts/crosscheck.js`): this pipeline vs the independent K8269
  root-sieve census engine - all s <= 1e5 full factorization identical,
  3000 random s in [1e5, 1e6] mult identical, census aggregates at 1e6
  identical to published values.
- G2 (`first_occurrence.js validate`): Hensel progression sets vs direct
  scans for (p,k) = (17,3),(41,3),(17,4),(89,2) to 3e6: exact matches;
  Hensel roots r^2 = -8 mod p^k verified for 8 primes x k in {1,2,3,6,10}.
- G3 (`scripts/combo_verify.js selftest`): constructive window system on
  9 known spans (3, 63, 915, 48, 309, 14487, 2248083, 73923069, 63977712),
  including the published solution sets (e.g. 915 -> (58,126),(72,161),
  (128,369)).
- G4: all 10 winners constructive-verified (output/winners_constructive.txt):
  combos = D, hits = mult = (D-S)/2, selfConj = S, canonical equation
  a2*(s-a2) = 2*a1*(s-a1)+2 in BigInt, solutions pairwise distinct.
- Cross-engine agreement with the 0130z lane: all 8 published mult=11
  hits appear in this lane's search11 dump with identical factorizations.

## Scope (e): C_G exact constants + E[D] instrumentation (2026-12-31 0200z,
same session, delivered after the completion log)

### Exact constants (proved; verification in output/cg_verify_report.txt)

Let P1(s) = prod_{p=1(8)} (1-p^-s)^-1 and G(s) = P1(s)^2/P1(2s)
= prod_{p=1(8)} (1+p^-s)/(1-p^-s), with chi4 = (-4/.), chi8 = (8/.),
chi1chi8 = (-2/.) (all even, conductors 4, 8, 8).

1. **4-way identity** (proved, Re s > 1):
   zeta(s)L(s,chi4)L(s,chi8)L(s,chi1chi8)
     = (1-2^-s)^-1 * P1(s)^4 * [zeta(2s)(1-2^-2s)]^2 / P1(2s)^2.
   Proof: Euler factors - at p=2 only zeta contributes; at p=1(8) all four
   characters are 1; at p=3,5,7 (8) the four character values are
   {1,-1,-1,1} up to order, giving (1-p^-2s)^-2; then
   prod_{odd p}(1-p^-2s)^-1 = zeta(2s)(1-2^-2s). Numeric: log-diff
   1.4e-12 / 2.9e-13 / 4.1e-13 at s = 2 / 1.5 / 3 (products to 3e7).
2. **G closed form** (proved): G(s) = sqrt[(1-2^-s) zeta L4 L8 L48] /
   [zeta(2s)(1-2^-2s)]. Numeric: reldiff 2e-13..7e-13 at s=1.5,2,3.
3. **C_G residue** (proved): C_G := lim_{s->1+} sqrt(s-1) G(s)
   = sqrt(2 asinh(1))/pi = 0.422615227051542...
   via L(1,chi4)=pi/4, L(1,chi8)=asinh(1)/sqrt(2), L(1,chi1chi8)=pi/(2 sqrt2)
   (all three re-verified to 4e-13 by digamma summation). Numeric: EM
   L-values give sqrt(s-1)G(s) -> 0.423351 (s=1.001) approaching the target.
4. **Selberg-Delange average order** (standard theorem, hypotheses hold
   unconditionally for these conductors; numerically confirmed):
   with g(n) = 2^Omega(n) * 1[all prime factors of n are 1 mod 8],
   sum_{n<=x} g(n) ~ C_G x / sqrt(pi log x).
   Numeric: ratio 0.9769 (1e5) -> 0.9856 (1e7), O(1/log x) approach.
5. **Mertens constant** (proved; NOT a plain s->1 substitution):
   prod_{p<=X, p=1(8)} (1+p^-1)/(1-p^-1) ~ C_M sqrt(log X),
   C_M = exp(C3 + (1/2)[B1 - 1/2 + log(pi^2 asinh(1)/16) - K(chi4)
          - K(chi8) - K(chi1chi8)]) = 0.564010293737...
   with B1 the Meissel-Mertens constant, K(chi) = sum_p sum_{k>=2}
   chi(p)^k/(k p^k), C3 = sum_{p=1(8)}[log((1+1/p)/(1-1/p)) - 2/p].
   Numeric: partial products match to 2.4e-5 relative at X=3e7;
   M(1,8) direct vs formula agree to 1.2e-5.
   Note: the scratch constant 9 sqrt(asinh 1)/(8 sqrt2 pi) = (9/16) C_G
   = 0.237721... that circulated in the 0200z session notes is an
   intermediate of the residue computation and is NOT the Mertens constant.

### E[D] instrumentation (measurements; no universal claims)

`scripts/census_ed.js` (instrumented K8269 root-sieve census; N,T at 1e6
match the published census exactly) run to Smax = 9e7
(output/ed_instrumentation_report.txt):

- mu_rho = T/S is stable at 0.2480 (0.24797 at 9e7) from S=1e4 onward.
- **Exact identity verified at every checkpoint**:
  sum_{spans}(D - S_flag) = 2T, i.e. SDspan - A = 2T (column 0), where
  A(S) = #spans with all split exponents even. Hence
  2 mu_rho = E[D|span] N(S)/S - A/S; the A/S correction (A=7 at 9e7,
  Pell-type spans s^2+8 = 2 w^2, e.g. s=48) was missing from the
  session-note form of the duality.
- E[D](S): 2.077 (1e4) -> 2.905 (9e7). The independence heuristic
  E[D] ~ C_M sqrt(2 log S) overshoots by a stable ~15% (ratio 0.8578 ->
  0.8510 over 1e4..9e7, still drifting down slowly).
- E[D|span](S): 3.059 -> 4.423; E[D*1_span](S) ~ 0.496 = 2 mu_rho (exact
  identity above); N(S)/S decays LR-type (0.1303 at 1e6 -> 0.1121 at 9e7).

## Files

- `scripts/first_occurrence.js` - classifier + search engine + validator
  (modes: classify / search6 / search11 / validate)
- `scripts/combo_verify.js` - constructive Z[sqrt2] verification
  (BigInt-native prime entries; adapted from the K8269 combo_windows.js)
- `scripts/crosscheck.js` - G1 gate against the K8269 census engine
- `output/results_summary.txt` - consolidated record (this README in full)
- `output/forced_mults_200.txt` - forced mult classification m <= 200
- `output/search6_1e12_report.txt`, `search6_1e13_report.txt`,
  `search11_1e15_report.txt` - run reports (first occurrences, histograms)
- `output/search11_1000000000000000.txt` - all 205 p^10-class spans <= 1e15
  with full factorizations
- `output/search6_1000000000.txt` - the 1e9 candidate dump (20 spans)
- `output/winners_constructive.txt` - per-winner constructive verification
  (all solutions listed)
- `scripts/cg_closed_form.js` - scope (e) exact constants verification
  (4-way identity, G closed form, C_G residue, Mertens constant, SD sums)
- `scripts/census_ed.js` - instrumented census (E[D], E[D|span], A(S))
- `output/cg_verify_report.txt` - full verification record for constants
- `output/cg_mertens_constant.txt` - C_M and its components
- `output/ed_instrumentation_report.txt` - E[D] measurements 1e4..9e7

Reproduction: `node scripts/first_occurrence.js search6 10000000000000`
(~2 min at 1e13), `node scripts/first_occurrence.js search11 1000000000000000`,
`node scripts/combo_verify.js selftest`, `node scripts/crosscheck.js`,
`node scripts/cg_closed_form.js`, `node scripts/census_ed.js 90000000`.

## Conventions disclosure

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain owner's
prerogative; repo check tools not executed (no local checkout; disclosure
per lane convention); user PC unreachable (scheduled task). K number is
provisional (K8270); renumber at integration per AGENTS.md.