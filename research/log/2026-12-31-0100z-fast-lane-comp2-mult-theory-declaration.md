# 2026-12-31 0100z fast lane: comp2 mult(k) distribution law theory declaration

Claiming the "3xM q=4 comp2 mult(k) distribution law theorization" lane
(K8267 next task 1, theory side; the empirical census side was published
by the 0035z lane in b87995d0 and is NOT re-done here). Planned item
K8268 (provisional number, confirmed free by search_code + list_commits
at 2026-12-31T01:00Z: no K8268 hits, latest main commit b87995d0),
kit three-row-q4-comp2-mult-theory-20261231.

Scope (K1671/K2068/K8267 conventions, canonical equation
a2(s-a2) = 2a1(s-a1)+2, solutions (a1,a2), span s, mult(s)):
(a) Pell normal form: solutions <-> (X,W) with X^2-2W^2 = s^2+8,
    s < X < 2s, X-s <= W < X/2, W even (paper proof + machine check);
(b) prime laws: odd p | a2^2+4 => p = 1 mod 4; s^2+8 has no prime
    factor 5,7 mod 8; primes 3 mod 8 occur to even exponent for any
    span with a solution (span-membership filter);
(c) Z[sqrt2] divisor law: mult(s) = #unit-orbit window hits among
    alpha with alpha*conj(alpha) = s^2+8; at most one hit per orbit
    (unit ratio 3+2sqrt2 > window ratio); mult(s) <= prod over
    p = 1 mod 8 of (f_p + 1) (machine-verified against the census
    values incl. mult(309)=4, mult(32031)=12);
(d) solution density: rigorous elementary bounds
    Omega(S/log^j S) <= T(S) <= O(S log S), and the
    Selberg-Delange-based limit constant mu_rho_inf = C^2 P
    (I_odd/sqrt2 + 2 I_even) with explicit window integrals,
    evaluated numerically and compared with the empirical
    mu*rho = 0.2478 (S=5e4); trend extended to S=1e6 as theory
    verification (complementary to, not replacing, the 0035z census);
(e) C(m) = mu_rho m^2 (1+o(1)) consequence statement (conditional on
    the limit), keeping K8267's delta3 coefficient 1930/m^4
    interpretation intact.

Not touching: mult census republication (0035z lane owns), comp0/comp1
f' extension, 4xm q=8, caps series, circle number theory, n11/11x11
lanes, delta3 m=31..40 full runs.

No verdicts consumed; 11x11 UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's prerogative.
