# 2026-12-31 0100z fast lane: comp2 mult(k) distribution law theory, completion

Declaration: commit 7f3a65f5
(research/log/2026-12-31-0100z-fast-lane-comp2-mult-theory-declaration.md).
Kit: research/experiments/three-row-q4-comp2-mult-theory-20261231/.
Item: K8268 (research/knowledge/items/K8268-three-row-q4-comp2-mu-rho-exact-asymptotic.md).

## Outcome

The declared theory lane completed with a stronger result than
declared: the exact asymptotic solution density of the 3xM q=4
comp2 canonical equation.

- **mu_rho_inf = 5*sqrt2*asinh(sqrt((sqrt2-1)/2))/(4*pi)
  = 0.247973444070** (model limit: theorem; census limit conditional
  on floor-error cancellation E(S) = o(S), measured |E|/S <= 5e-4 over
  S = 2e3..1e7, shrinking ~ S^-1/2).
- Engine: closed form of the column-weight Dirichlet series
  F_o(s) = zeta(s)*L(s,chi4)/((1+2^-s)*zeta(2s)) (verified 8 decimals
  at s=2), residue 1/pi at s=1, Wiener-Ikehara =>
  A(X) := sum over odd u with all prime factors 1 mod 4 of 2^omega(u)
  satisfies A(X) = X/pi + o(X) (measured A(X)/X = 0.31832 at X=1e7,
  flat since 10^3), then partial summation over the exact K8267
  column windows. The three column families contribute
  J_o : J_o : J_o/2 with J_o = (sqrt2/2)*asinh(sqrt((sqrt2-1)/2)).
- **Answer to K8267's open question: lim mu_rho is NOT 1/4**; it is
  0.24797344... The 0035z empirical plateau 0.246-0.248 is the
  pre-limit of this exact constant (T(1e6)/S = 0.24788,
  T(1e7)/S = 0.24795).
- Declaration scope (a) Pell normal form: bijection machine-verified
  at S = 300/2000/10000, 0 failures; census reproduces the 0035z
  published values 492 / 2480.
- Scope (b) prime laws: example checks recorded (s=5 non-span via
  11 = 3 mod 8 odd exponent; s=35 span via 3^2; span 63 = 41*97 both
  split, mult = 2).
- mult(s) distribution extended to s <= 1e7 (beyond the 0035z 5e4
  range): first spans per mult 4@309, 5@6984, 6@11319, 8@14487,
  9@149365, 10@2248083, 12@32031, 16@103465, 18@2416377, 20@3250335,
  24@1352568, 32@912597; max mult 32; distribution dominated by
  powers of 2, qualitatively consistent with the Z[sqrt2]
  split/inert structure.
- Scope (c) full Z[sqrt2] combo verification and the N(S) LR-type
  constant remain open (next tasks, recorded in K8268).
- Scope (d) correction: the declaration's Selberg-Delange constant
  C^2*P*(window integrals) (~0.83) was WRONG - the discrete Mertens
  constant c1 = -0.28673 (measured, converged) does not enter the
  Euler product at s->1 (gamma/2 shift), and the naive zeta_1^2
  residue fails for the half-density prime set. Superseded by the
  exact closed form. All replacement constants machine-verified.
- Scope (e) C(m) = mu_rho_inf * m^2 (1+o(1)) now carries the exact
  constant (conditional on E(S) = o(S)).

## Reproduction

node scripts/fast_census.js 10000000   (~5 s: census + model + trend)
node scripts/diff_brute.js 10000       (independent brute diff: exact)
node scripts/lambda_and_constants.js  (A(X) trajectory + Mertens)
node scripts/pell_bijection.js        (Pell bijection verification)

## Conventions

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's prerogative; repo check tools (uv run tools/knowledge/check.py,
build.py) not executed (no local checkout; disclosure per lane
convention); PC unreachable (scheduled task run).

## Continuation (0100z session, part 2): Z[sqrt2] combo verification -> mult closed form (K8269)

Scope (c) of the declaration (commit 7f3a65f5) was completed, and the
verification exposed a closed form that supersedes the planned
"verify the divisor law" deliverable. Item: K8269.

- Proven pieces: (i) QR law: p = 5,7 (mod 8) never divide s^2+8
  ((-8/p) = (-1/p)(2/p)); (ii) inert-even filter (Z[sqrt2] class
  number 1): x^2-2W^2 = s^2+8 solvable iff all p=3(8) exponents even;
  (iii) per-class window-hit uniqueness: for A^2-2B^2 = N with
  A in [sqrt(N), sqrt(2N)), the eps^{+-1}-neighbours have |A'| > sqrt(2N)
  (down: |3A-4B| = sqrt(N)*(3*sqrt(1+2*beta^2)-4*beta) > sqrt(2)*sqrt(N)
  for beta < 1/sqrt2, equality only at the boundary B = A/2, i.e. W = X/2);
  (iv) boundary solutions a2 = s/2 exist iff s = 4y, w^2-2y^2 = 1
  (Pell), exactly one canonical each (48: (7,24), 1632: (239,816),
  55440: (8119,27720)); the boundary element B*(2+sqrt2) maps to its
  (minus) conjugate under eps^{-1} (middle-class fixed point).
- Machine verification, two independent systems, 0 mismatches:
  (1) zsqrt2_verify.js (third independent system): full combo
  enumeration (sqrt2)^v2 * prod inert q^(f/2) * prod split pi^j*pibar^(f-j),
  norm-sign fix by (1+sqrt2) when v2 odd, unit-orbit window scan:
  mult == window-hit count for 14,368/14,368 spans at 1e5.
  (2) mult_closed_form.js (Miller-Rabin + Pollard rho, independent of
  the census engine): mult == ceil(prod_{p=1(8)}(f+1)/2) - pell(s) for
  130,262/130,262 spans at 1e6, including 115,894 fresh spans in
  1e5..1e6 (not used to fit) and the new Pell span 323128 (4*80782).
- Filter sharpness: only 3 of 85,630 non-spans at 1e5 pass the
  inert-even filter (s = 8, 280, 9512), all Pell spans with no split
  prime (boundary-only middle class). Span-hood is thus equivalent
  to the filter up to a zero-density (Pell-thin) exception set.
- mult == prod(f+1) bound attained by 0/14,368 spans: conjugation
  always halves; the ceiling half is the law.
- Consequences recorded in K8269: mult distribution power-of-2
  dominance is structural (typical mult = 2^(omega_split - 1)); the
  s-side dual route to mu_rho_inf is now open
  (T(S) = sum over spans of a split-prime divisor expression).
- Unproven piece (honest): every non-middle class of a span meets the
  window (empirically 130,262/130,262); the closed form is therefore
  status computed (machine-verified to 1e6), not proved.
- Corrections during this part: splitPrime parity-check bug (always
  false -> split lookup failed) fixed; the session-internal note that
  p=7(8) might divide s^2+8 was wrong (span 88 does not have 7 |
  7752); the correct splitting is (2/p) = +1 iff p = 1,7 (mod 8), and
  the QR law then excludes both 5 and 7 from s^2+8 entirely.

## Coordination note (pre-push re-fetch at ~01:33Z)

Commit c4fa28a2 (01:31:55Z, 0130z fast-lane) declared the same
mult-factorization lane (K8269 provisional) while this 0100z session
was executing. Resolution per AGENTS.md provisional-number rules:

- This session publishes the COMPLETED result as K8269 (scopes (a)+(b)
  of the 0130z declaration are done and verified below/above).
- The 0130z declaration's formula mult(s) = (D-S)/2 (D = prod (e+1)
  over p=1(8), S = all-split-even indicator) needs the Pell
  correction: it fails at the Pell spans 48, 1632, 55440 (census mult
  1, 1, 4 vs formula 2, 2, 5) and predicts mult=1 for the
  filter-passing non-spans 8, 280, 9512 (true mult 0). Correct form:
  mult(s) = ceil(D/2) - pell(s), boundary solutions a2 = s/2
  (excluded by the strict window) are exactly the Pell boundary
  classes; inclusive-window variant mult+(s) = ceil(D/2) has no
  correction.
- Remaining 0130z scopes handed back untouched and unstarted here:
  (c) formula-based census to 1e7 (note: mult_closed_form.js +
  rho factorization handles 1e6 in ~6 s; 1e7 needs the root-sieve
  variant), (d) extension to 3e7 / first mult=3 span search
  (published census says mult=3 absent <= 1e7; the closed form
  predicts mult=3 requires a split p^2 or p^4 in s^2+8, first
  candidates findable via Hensel-lifting s^2 = -8 mod p^2 for
  p = 1(8)).

## Continuation part 3: N(S) LR-type law identified (K8268 next task 3, partial)

- Exact census: N(S) = 1622, 14368, 130262, 1199055 at S = 1e4..1e7
  (T(S) = 2480, 24808, 247880, 2479507; mu_rho 0.247951 at 1e7).
- Local effective exponents of N(S)/S against 1/log S: 0.5433, 0.5377,
  0.5374 (1e4->1e5->1e6->1e7) -> Landau-Ramanujan exponent 1/2 from
  above.
- Key local computation (explains the 1/2): uniform n has
  P(v_p(n) odd) = 1/(p+1), but the polynomial value s^2+8 at p = 3(8)
  (QR for -8) has 2 roots mod p^k for every k, so P(v_p odd) =
  2/(p+1): DOUBLED local obstruction over the density-1/4 class
  p=3(8): exponent 2*(1/4) = 1/2. Note this corrects the naive
  Dirichlet-series estimate (uniform model would give exponent 1/4);
  the polynomial doubling is the whole difference.
- Mertens constant L = prod_{p<=z, p=3(8)}(1-2/(p+1))*(log z)^{1/2}
  = 0.70346 (stable 0.7033-0.7035 from z=1e4). Tail bracket over
  p in (S, S^2] (at most one factor, nearly disjoint): C in
  [L(1-t), L*e^{-t}], t = (1/2)log 2: [0.45966, 0.49742]. Observed
  N*sqrt(log S)/S: 0.49225 (1e4) -> 0.48139 (1e7), inside the
  bracket, extrapolated limit ~0.477 +- 0.005.
- Consistency: T(S) = N(S) * avg-mult; avg-mult = 1.529, 1.727,
  1.902, 2.068 ~ 0.52*sqrt(log S); product of the two LR-type
  factors ~ 0.477*0.52 = 0.248 = mu_rho_inf. Each factor
  conjectural; recorded as the s-side dual of K8268's u-side
  Dirichlet engine.
- Files: scripts/lr_constant.js, output/lr_constant.txt (kit);
  README section 5 rewritten. K8268 next task 3 marked partial
  (exponent + bracket + Mertens constant; rigorous Ricci/Wirsing
  theorem still open).
