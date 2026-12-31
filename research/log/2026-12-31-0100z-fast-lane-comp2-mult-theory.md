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
