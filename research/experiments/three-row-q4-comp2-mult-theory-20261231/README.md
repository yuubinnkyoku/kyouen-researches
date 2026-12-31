# three-row-q4-comp2-mult-theory-20261231

3xM q=4 comp2 mult(k) distribution law theory lane (K8267 next task 1,
theory side). Declared in commit 7f3a65f5
(research/log/2026-12-31-0100z-fast-lane-comp2-mult-theory-declaration.md).
Companion item: research/knowledge/items/K8268-three-row-q4-comp2-mu-rho-exact-asymptotic.md.

Conventions: K1671/K2068/K8267. Canonical equation
`a2*(s-a2) = 2*a1*(s-a1)+2`, `0 <= a1, a2 < s/2`, `s >= 3`; solutions
`(a1,a2)` with span `s`; `mult(s)` = number of solutions at span `s`;
`T(S)` = total solutions with `s <= S`; `N(S)` = number of spans `<= S`;
`mu_rho(S) = T(S)/S`.

## Main results of this session

1. **Pell normal form (verified bijection).** Solutions correspond
   bijectively to `(X,W)` with `X^2-2W^2 = s^2+8`, `s < X < 2s`,
   `X-s <= W < X/2`, `W` even, `X = s (mod 2)`; explicitly
   `X = 2u+s`, `W = a2+u`, `a1 = (W-X+s)/2`, `u = (X-s)/2`.
   Machine-verified: exact bijection at S=300/2000/10000 with 0 failures
   (pell_bijection.js); the column census values 492 (S=2e3) and 2480
   (S=1e4) reproduce the 0035z lane's published values (b87995d0).

2. **Exact asymptotic density theorem (the headline).**
   - Let `V` be the set of odd `u` all of whose prime factors are
     `1 (mod 4)`, and `A(X) = sum_{u in V, u<=X} 2^omega(u)`.
     **Theorem (Wiener-Ikehara):** `A(X) = X/pi + o(X)`.
     Engine: the Dirichlet series has the closed form
     `F_o(s) = prod_{p=1(4)} (1+p^-s)/(1-p^-s)
     = zeta(s)*L(s,chi4)/((1+2^-s)*zeta(2s))`,
     whose residue at `s=1` is `L(1,chi4)/((3/2)zeta(2)) = 1/pi`.
     (Verified: `F_o(2) = 1.11368062` both by direct summation and by
     the closed form, 8 decimals; `A(X)/X = 0.31832` at `X=1e7`,
     flat since `X=1e3`; `1/pi = 0.31830989`.)
   - The K8267 column decomposition (odd columns `u`; even columns
     `d` odd-valid or `d = 2m`) gives the exact per-column model count
     `2^omega * (a2max - thr + 1)/(2u)` resp. `2^omega*(kmax-thr+1)/d`,
     `2^omega*(kmax-thr+1)/(2m)`; partial summation against
     `A(X) = X/pi` yields
     **`lim M(S)/S = 5*J_o/(2*pi)
     = 5*sqrt2*asinh(sqrt((sqrt2-1)/2))/(4*pi)
     = 0.247973444070`**,
     where `J_o = (sqrt2/2)*asinh(sqrt((sqrt2-1)/2)) = 0.311612620070`
     is the odd-column window integral, and the other two families
     contribute exactly `J_o` and `J_o/2` (proved by the substitutions
     `w -> sqrt(2)*w`, `w -> 2*w`).
   - **Census agreement:** the model `M(S)` matches the direct census
     `T(S)` to ratios 0.9992-1.0005 over `S = 1e4..1e7`; measured
     `mu_rho(1e7) = 0.24795`. The remaining gap `E(S) = T(S)-M(S)`
     is the per-root-class floor error (bounded by 1 per class;
     conjecturally `o(S)`, observed `|E|/S <= 5e-4`, shrinking like
     `S^-1/2`).
   - **Consequence:** the "is lim mu_rho = 1/4?" question
     (K8267, 0035z lane) resolves to **no**: the limit is
     `0.24797344...`, not `0.25`. Conditional on `E(S) = o(S)` the
     census limit exists and equals the model limit; the model limit
     itself is a theorem.

3. **Superseded heuristic (recorded honestly).** The declaration's
   Selberg-Delange sketch (`C^2*P` times window integrals, predicting
   ~0.83) was wrong: the discrete Mertens constant
   `c1 = -0.28673` (measured to 3e7) is not the constant entering
   the Euler product at `s -> 1`, and the naive `zeta_1(s)^2`
   residue analysis mishandles the half-density prime set. The exact
   closed form `F_o = zeta*L/(...)` replaces it; all constants are
   now machine-verified. (The measured Mertens data are kept in the
   output file for the record.)

4. **mult(s) distribution extended to `s <= 1e7`** (census side data,
   new range beyond the 0035z lane's 5e4):
   first spans per mult value `4@309, 5@6984, 6@11319, 8@14487,
   9@149365, 10@2248083, 12@32031, 16@103465, 18@2416377, 20@3250335,
   24@1352568, 32@912597`; max mult 32 (20 spans). Distribution
   strongly dominated by powers of 2 (mult 2,4,8,16,32), consistent
   with the `Z[sqrt2]` divisor picture (split primes `1 mod 8`
   contribute freely; inert `3 mod 8` forced even). Full combo-level
   verification of the `Z[sqrt2]` law (declaration scope (c)) was
   completed in the continuation (part 2, section 6; item K8269).

5. **Span density decay (continuation, part 3: LR-type law identified).**
   - Exact census: N(1e4)=1622, N(1e5)=14368, N(1e6)=130262,
     N(1e7)=1199055. Local effective exponents of N(S)/S against
     1/log S: 0.5433, 0.5377, 0.5374 (1e4->1e5->1e6->1e7), approaching
     the Landau-Ramanujan exponent 1/2 from above.
   - **Why 1/2 (the key local computation):** for a uniform n,
     P(v_p(n) odd) = 1/(p+1), but for the polynomial value
     n = s^2+8 at p = 3 (mod 8) (where -8 is a QR), s^2 = -8 has
     2 roots mod p^k for every k (Hensel), so P(v_p(s^2+8) odd)
     = 2/(p+1) — a DOUBLED local obstruction density. CRT
     independence over the Dirichlet-density-1/4 class p=3(8)
     gives exponent 2*(1/4) = 1/2, hence
     **N(S) = Theta(S/sqrt(log S))** (conjectural asymptotic;
     the rigorous version is a Ricci/Wirsing-type theorem for
     polynomial values, not attempted here).
   - **Constant bracket:** L = lim_z prod_{p<=z, p=3(8)}(1-2/(p+1))*
     (log z)^{1/2} = 0.70346 (stable to 4+ digits by z=1e4). The
     tail (primes p in (S, S^2], at most one factor of s^2+8,
     nearly disjoint events) contributes between the disjoint
     bound 1-t and the Poisson bound e^{-t}, t = (1/2)log 2:
     **C in [L(1-t), L*e^{-t}] = [0.45966, 0.49742]**; observed
     N*sqrt(log S)/S = 0.48139 at 1e7 (0.49225 -> 0.48139 over
     1e4..1e7) lies inside the bracket, extrapolated limit
     ~ 0.477 +- 0.005.
   - **T(S) factorization check:** average mult over spans
     T(S)/N(S) = 1.529, 1.727, 1.902, 2.068 (1e4..1e7) ~
     0.52*sqrt(log S); the product of the two LR-type constants
     (span density ~ 0.477/sqrt(log S), average mult ~
     0.52*sqrt(log S)) reproduces mu_rho_inf = 0.247973...
     Consistency only — each factor's asymptotics is
     conjectural; the closed form of K8269 makes the mult factor
     a split-prime divisor statistic, the s-side dual of K8268's
     u-side Dirichlet engine.

6. **Closed form for mult(s) (continuation, part 2; item K8269).**
   Declared scope (c) completed and superseded by a stronger result:
   - **Proven (elementary QR):** odd primes dividing `s^2+8` are
     `1 or 3 (mod 8)` only — `(−8/p) = (−1/p)(2/p)` is `−1` for
     `p = 5, 7 (mod 8)`, so such p never divide `s^2+8`, for ANY s.
   - **Proven (Z[sqrt2] ideal theory, class number 1):**
     `x^2-2W^2 = s^2+8` solvable iff every `p = 3 (mod 8)` has even
     exponent in `s^2+8` (inert-even filter). Non-spans failing the
     filter: 85,627 of 85,630 at 1e5; the only 3 filter-passing
     non-spans `s = 8, 280, 9512` are all `s = 4y` with
     `x^2-2y^2 = 1` (Pell), with no split prime (single middle class,
     boundary-only).
   - **Proven:** each conjugate class of the norm equation meets the
     half-open window `[sqrt(N), sqrt(2N))` at most once (the
     `eps^{+-1} = 3∓4sqrt2`-neighbour computation; boundary fixed
     point = the middle class at `W = X/2`).
   - **Proven:** boundary solutions (`a2 = s/2`) exist iff
     `s = 4y`, `w^2-2y^2 = 1` (Pell); exactly one canonical
     boundary solution per Pell span (48: (7,24); 1632: (239,816);
     55440: (8119,27720)).
   - **Conjecture (machine-verified as below):**
     `mult(s) = ceil( prod_{p=1(8), p^f || s^2+8} (f+1) / 2 ) - pell(s)`,
     `pell(s) = 1` iff `s = 4y` (Pell). With the INCLUSIVE window
     (`W <= X/2`) the correction disappears:
     `mult+(s) = ceil(prod (f+1)/2)` for every filter-passing s.
   - **Machine verification, two independent systems:** (i)
     zsqrt2_verify.js enumerates all divisor combos
     `(sqrt2)^v2 * prod q^(f/2) * prod pi^j pibar^(f-j)` (+ norm-sign
     fix by the norm-1 unit `1+sqrt2` when `v2` odd), scans unit
     orbits `(3+2sqrt2)^k`, and counts window hits: exact match with
     the census mult for **14,368/14,368 spans at 1e5**. (ii)
     mult_closed_form.js (Miller-Rabin + Pollard-rho factorization,
     independent of the census engine): exact match for **130,262
     spans at 1e6, 0 FAIL** (including 115,894 spans in the fresh
     zone 1e5..1e6 not used to fit the formula, and the new Pell
     span 323128). Total 130,262/130,262.
- Conjectural (part 3): the N(S) = C*S/sqrt(log S) law with the
  doubled-local-density explanation (2/(p+1) vs 1/(p+1)) and the
  constant bracket [0.45966, 0.49742] around the observed 0.48139
  (1e7); the T = N*avg-mult factorization consistency with
  mu_rho_inf.
   - **Consequence:** the power-of-2 dominance of the mult
     distribution is now structural: typical `s^2+8` has all split
     exponents `f = 1`, so `mult(s) = 2^(omega_split - 1)`; odd
     mults come from higher split powers (`mult 3` needs `p^2` or
     `p^4`, etc.), explaining the census counts
     (`2:503338, 3:6359, 4:176036, ...` at 1e7).
   - **Duality note (next-task bridge):** the closed form opens an
     s-side route to mu_rho_inf: `T(S) = sum mult(s)` over spans,
     now a split-prime divisor problem over `s^2+8`, dual to the
     u-side Dirichlet engine of K8268. Not developed this session.

## Files

- {path: scripts/fast_census.js, role: root-class-census-and-model}
  (Tonelli-Shanks + Hensel + CRT root classes; census to 1e7 in 5 s;
  embeds the exact column model and the trend checkpoints)
- {path: scripts/pell_bijection.js, role: pell-bijection-verifier}
- {path: scripts/lambda_and_constants.js, role: lambda-trajectory-and-mertens}
- {path: scripts/diff_brute.js, role: brute-diff-verifier}
- {path: scripts/zsqrt2_verify.js, role: zsqrt2-combo-window-verifier}
  (full Z[sqrt2] divisor-combo enumeration + unit-orbit window scan,
  cross-checked against the census at 1e5)
- {path: scripts/mult_closed_form.js, role: mult-closed-form-verifier}
  (Miller-Rabin + Pollard-rho factorization of s^2+8; closed-form
  mult check against the census to 1e6)
- {path: scripts/lr_constant.js, role: lr-type-constant-analysis}
  (exact N(S) census 1e4..1e7, Mertens product over p=3(8), tail
  bracket, effective exponents)
- {path: output/trend_and_model.txt, role: all-results-report}
- {path: output/zsqrt2_window_verify_1e5.txt, role: zsqrt2-verification-output}
- {path: output/mult_closed_form_1e6.txt, role: closed-form-verification-output}
- {path: output/lr_constant.txt, role: lr-analysis-output}
- {path: MANIFEST-sha256, role: hashes}

## Verification status (honest)

- Proved here: F_o closed form (Euler product algebra), residue 1/pi,
  `A(X) ~ X/pi` (Wiener-Ikehara), window integral identities
  `J_e = J_o`, `J_e2 = J_o/2`, and `lim M(S)/S = 5*J_o/(2*pi)`
  (partial summation; the model-vs-census floor error is excluded
  from the theorem and measured instead).
- Machine-verified: Pell bijection (S<=1e4), fast census vs brute
  (S=1e4), census vs 0035z published values (S<=5e4), model vs census
  (S<=1e7), F_o(2) both ways, A(X)/X vs 1/pi (X<=1e7), closed form of
  J_o (12 decimals, two formulas). Continuation: Z[sqrt2] combo
  window-hit count == census mult (14,368 spans at 1e5), closed form
  mult(s) == ceil(prod(f+1)/2) - pell(s) (130,262 spans at 1e6, incl.
  115,894 fresh spans; 0 mismatches both systems).
- Conjectural: `E(S) = o(S)` (floor cancellation), hence the census
  limit claim; `N(S)` LR-type decay law; the universal (all-s) closed
  form for mult(s) — proven pieces: QR prime law, inert-even filter
  (class number 1), per-class window-hit uniqueness, Pell boundary
  equivalence; unproven piece: every non-middle class of a span
  meets the window (empirically 130,262/130,262).
- Not done: elementary bounds from the declaration scope (d)
  (superseded by the exact theorem); the s-side dual route to
  mu_rho_inf via the mult closed form (recorded as next task).

## Conventions disclosure

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's prerogative; repo check tools (uv run tools/knowledge/check.py,
build.py) not executed (no local checkout; disclosure per lane
convention); the user's PC is unreachable from this scheduled task.
