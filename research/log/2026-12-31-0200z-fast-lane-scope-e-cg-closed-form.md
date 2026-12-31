# 2026-12-31 0200z fast lane: scope (e) completion (K8271)

Declaration: 9bbcc7d4, scope (e) ("s-side dual route measurements - census
instrumentation of E[D], E[D|span], E[D*1_span] at S = 1e4..9e7, and the
exact closed form of the mod-8 divisor-sum constant C_G (residue of
prod_{p=1(8)}(1+p^-s)/(1-p^-s) at s = 1 via zeta/L(s,chi4)/L(s,chi8)/
L(s,chi4chi8)). Framed as measurements and exact constants; no universal
claims."). Delivered after the 0200z completion log (eccc167d) in the same
session, as K8270 kit part 5 (dee0e704) + this item/log.

## Exact constants (all proved; output/cg_verify_report.txt)

1. 4-way identity: zeta(s)L4(s)L8(s)L48(s) = (1-2^-s)^-1 P1(s)^4
   [zeta(2s)(1-2^-2s)]^2 / P1(2s)^2 (Euler-factor proof; numeric log-diff
   <= 1.4e-12 at s=1.5,2,3 with products to 3e7).
2. G(s) = sqrt[(1-2^-s) zeta L4 L8 L48]/[zeta(2s)(1-2^-2s)] (reldiff
   <= 7e-13 vs direct product).
3. C_G = lim sqrt(s-1) G(s) = sqrt(2 asinh(1))/pi = 0.422615227051542,
   via L(1,chi4)=pi/4, L(1,chi8)=asinh(1)/sqrt2, L(1,chi4chi8)=pi/(2 sqrt2)
   (each re-verified to 4e-13 by digamma summation; EM limit check
   converges: 0.423351 at s=1.001).
4. Mertens constant (NOT a plain s->1 substitution): prod_{p<=X,p=1(8)}
   (1+p^-1)/(1-p^-1) ~ C_M sqrt(log X), C_M = exp(C3 + (1/2)[B1 - 1/2 +
   log(pi^2 asinh(1)/16) - K(chi4) - K(chi8) - K(chi4chi8)])
   = 0.564010293737 (partial products match to 2.4e-5 rel at 3e7; M(1,8)
   direct check 1.2e-5). The session-note scratch constant
   9 sqrt(asinh 1)/(8 sqrt2 pi) = (9/16) C_G = 0.237721 is an intermediate
   of the residue computation, not the Mertens constant (scratch was never
   published; recorded here as an internal correction. Its decimal 0.237798
   was also off: correct is 0.237721.)
5. Selberg-Delange: sum_{n<=x} 2^Omega(n) 1[1(8)-smooth] ~ C_G x/sqrt(pi
   log x); ratios 0.9769 (1e5) -> 0.9856 (1e7). Independent numerical
   confirmation of the C_G value.

## Measurements (census_ed.js to Smax=9e7, 17.6 s; N,T at 1e6 match the
published census exactly; output/ed_instrumentation_report.txt)

- Exact identity verified at every checkpoint: SDspan - A = 2T, where
  A(S) = #spans with all split exponents even (Pell-type s^2+8 = 2w^2,
  e.g. s=48; A = 2,2,2,3,3,4,5,5,6,7 at the ten checkpoints). Hence
  2 mu_rho = E[D|span] N(S)/S - A/S; the session-note form of the
  duality was missing the A/S term.
- mu_rho = T/S stable at 0.2480 (0.24797 at 9e7; N=10090622 spans,
  T=22317248).
- E[D](S): 2.077 (1e4) -> 2.905 (9e7); the independence heuristic
  E[D] ~ C_M sqrt(2 log S) overshoots by a stable ~15% (ratio 0.8578 ->
  0.8510, slowly drifting down).
- E[D|span](S): 3.059 -> 4.423; E[D*1_span](S) ~ 0.496 (= 2 mu_rho by
  the identity); N(S)/S LR-type decay 0.1303 (1e6) -> 0.1121 (9e7).

## Next tasks

1. Asymptotics of the E[D]/heuristic ratio (-> 1 or a constant; exact
   average-order constant for E[D]); how E[D|span] growth, N(S) LR decay
   and the mu_rho limit close up.
2. A(S) (Pell-type spans) precise growth law.
3. mult=17 first occurrence (K8270 item next tasks).

## Conventions disclosure

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain owner's
prerogative; repo check tools (check.py/build.py) not executed (no local
checkout; disclosure per lane convention); user PC unreachable (scheduled
task). K8271 provisional; renumber at integration per AGENTS.md.