# 2026-12-31 0200z fast lane: mult first-occurrence extension (K8270 provisional) - single-owner declaration

Publish-then-execute declaration. This lane claims the following scopes
and will execute them in this session. Parallel lanes: please do not
start the same work; the completed result will be published as item
K8270 (provisional number; renumber at integration per AGENTS.md).

Context: K8269 (proved, universal) gives mult(s) = ceil(D/2) - pell(s)
with D = prod_{p=1(8)}(f_p+1) over s^2+8. The 9e7 census
(three-row-q4-mult-factorization-20261231) leaves mult = 11 and 14 as
the two smallest absent values, and hands the targeted search to the
lane pool.

## Declared scopes

(a) **mult = 11 first occurrence, exhaustive to S_max = 1e15.**
Every mult-11 span has a split prime p with f_p >= 10 (D-S = 22:
patterns (22,0) = {1,10},{21}; (23,1) = {22}), hence p^10 | s^2+8,
p >= 17, p <= (S_max^2)^{1/10} = 1000. Candidate enumeration: Hensel
roots of x^2 = -8 mod p^10 for every split prime p <= 1000, arithmetic
progressions s = r + j*p^10 (and p^10 - r + j*p^10), s <= 1e15; exact
BigInt factorization of s^2+8 (Pollard rho + Miller-Rabin); mult via
the proved closed form; winners verified constructively (Z[sqrt2]
combo window system, per-hit norm/window checks, explicit solutions
(a1,a2) via the K8268 Pell bijection).

(b) **mult = 14 first occurrence, exhaustive to S_max = 1e12.**
Every mult-14 span has a split prime with f >= 6 (D-S = 28: (28,0) =
{1,13},{3,6},{1,1,6},{27}; (29,1) = {28}), hence p^6 | s^2+8, p <=
(S_max^2)^{1/6} = 1e4. Same enumeration with p^6 for every split prime
p <= 1e4. (~8.3e4 candidates, dominated by p = 17.)

(c) **Forced-mult classification and first occurrences of all
f>=6-forced mults** from the same candidate sets: compute exactly
which mult values m <= 200 are achievable with all split exponents
f <= 5 (D-S = 2m factorization enumeration); for the others every
occurrence has some f >= 6, so the candidate enumeration is
exhaustive for them and any first occurrence found (or absence up to
the respective S_max) is rigorous.

(d) **Erratum (recorded, not editing published files, K8154/K8159
precedent)**: the census_9e7.txt line "14 = p q^13 | p^2 q^6 | p^27 |
p^28" is wrong about p^2 q^6: f = {2,6} gives D = 21, S = 1, mult =
10 (the published first occurrence 10 @ 2248083 is exactly this
pattern). Correct mult-14 patterns: {1,13}, {3,6}, {1,1,6}, {27}
(D=28, S=0) and {28} (D=29, S=1). The mult-11 line "p q^10 | p^21 |
p^22" is correct.

(e) Secondary (if time permits, lower priority): s-side dual route
measurements - census instrumentation of E[D], E[D|span],
E[D*1_span] at S = 1e4..9e7, and the exact closed form of the mod-8
divisor-sum constant C_G (residue of prod_{p=1(8)}(1+p^-s)/(1-p^-s)
at s = 1 via zeta/L(s,chi4)/L(s,chi8)/L(s,chi4chi8)). Framed as
measurements and exact constants; no universal claims.

## Conventions

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's prerogative; repo check tools not executed (no local checkout;
disclosure per lane convention); user PC unreachable (scheduled task).
