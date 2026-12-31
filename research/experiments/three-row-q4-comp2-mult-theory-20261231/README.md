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
   verification of the `Z[sqrt2]` law (declaration scope (c)) remains
   open (next task).

5. **Span density decay (observation).** `N(S)/S` decays
   `0.1622 (1e4) -> 0.1303 (1e6) -> 0.1199 (1e7)`; `N*sqrt(ln S)/S`
   decreases slowly (0.493 -> 0.4812). No theorem this session; the
   LR-type span constant needs inclusion-exclusion over window hits.

## Files

- {path: scripts/fast_census.js, role: root-class-census-and-model}
  (Tonelli-Shanks + Hensel + CRT root classes; census to 1e7 in 5 s;
  embeds the exact column model and the trend checkpoints)
- {path: scripts/pell_bijection.js, role: pell-bijection-verifier}
- {path: scripts/lambda_and_constants.js, role: lambda-trajectory-and-mertens}
- {path: scripts/diff_brute.js, role: brute-diff-verifier}
- {path: output/trend_and_model.txt, role: all-results-report}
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
  J_o (12 decimals, two formulas).
- Conjectural: `E(S) = o(S)` (floor cancellation), hence the census
  limit claim; `N(S)` LR-type decay law.
- Not done: Z[sqrt2] full combo verification (mult law at the
  divisor-combo level), elementary bounds from the declaration scope
  (d) (superseded by the exact theorem).

## Conventions disclosure

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's prerogative; repo check tools (uv run tools/knowledge/check.py,
build.py) not executed (no local checkout; disclosure per lane
convention); the user's PC is unreachable from this scheduled task.
