# K2369 kit: metallic mirror band upper edge, closed form (fast lane 0300z, 2026-12-15)

Settles K2366 next-task (a): the mirror band upper edge T_high, previously
scan-computed per instance, has a universal closed form. With the K2366
lower edge (origin binder, universal), the mirror band is now FULLY
closed-form: both edges, both binders, width, non-emptiness, and the
lambda0-witness criterion.

## Theorem MIR-THIGH (hand proof; identities and finite instances machine-checked here)

Setup as in K2364/K2366/K2367: mirror pair {q1, q2} =
{conv_n - conv_{n-1}, conv_n} (odd n >= 1, any c >= 1, conv_{-1} :=
(0,1)), H = {y >= alpha*x}, alpha = (sqrt(c^2+4)-c)/2, D = H ∩ Z^2,
mirror basis p(a,b) = a*conv_n + b*conv_{n-1} (q1 = (1,-1), q2 = (1,0)),
B_p = a-1 =: x, A_p = (p-q1).(p-q2), f_p = A_p/(2B_p),
T_high = min{f_p : p in D, B_p > 0}. With

    S := |conv_{n-2}|^2,   P := conv_{n-2}.conv_{n-1},

  * **T_high = (S - P)/2** for ALL c >= 1, odd n >= 1 (n = 1 included:
    S = 1, P = 0, T_high = 1/2).
  * Binder set: {q1 + conv_{n-2}} (unique) when P > 0, i.e. odd n >= 3;
    {q1 + conv_{n-2}, q2 + conv_{n-2}} (two-way tie) when P = 0, i.e.
    n = 1. In mirror coordinates: (2, -(c+1)), plus (2, -c) iff n = 1.
    The binder's b-coordinate -(c+1) is INDEPENDENT OF n (the striking
    pattern in the published amax_hi data, now explained).
  * n = 1 binders are exactly the vertical unit neighbours of q1, q2
    (consistent with K2368 UNIT-BAND: f = 1/2 is achieved exactly there).

Hand proof skeleton (each instance-level fact machine-checked):

  * (L1) Lagrange on consecutive convergents: S*d2 - P^2 = 1
    (d2 = |conv_{n-1}|^2), hence A* := S - P = 1/d2 - d2*rho*(1-rho),
    rho := P/d2.
  * (L2) Decomposition identity (Lagrange only):
    A(x,b) = x^2/d2 - d2/4 + d2*(x*tau/d2 + b + 1/2)^2, tau/d2 = c + rho.
  * (L3) Row x = 1: the b-differences 2*tau + 2*(b+1)*d2 satisfy
    tau - c*d2 = P >= 0 (= 0 iff n = 1), tau - (c+1)*d2 = P - d2 < 0,
    tau - (c-1)*d2 = P + d2 > 0, so the integer argmin over b is
    uniquely -(c+1) (n >= 3) or the pair {-(c+1), -c} (n = 1); the
    binder is feasible (-(c+1) <= floor(2*alpha)).
  * (L4) Rows x >= 2, c >= 2: 0 < rho < 1/2 by componentwise positivity
    (conv_{n-1} - 2*conv_{n-2} = (c-2)*conv_{n-2} + conv_{n-3} has
    x-component >= 1, components >= 0; conv_{n-1} has positive
    components). For any b in Z (feasibility not needed):
      - case A (x*rho*(1-rho) >= 1/4): A - x*A* >= x*(x-1)/d2 > 0;
      - case B (x*rho*(1-rho) < 1/4): then x*rho < 1/2, frac(x*rho) =
        x*rho, eps^2 = (1/2 - x*rho)^2, and
        A - x*A* >= x*(x-1)*S > 0.
    Both strict for x >= 2. Case A is permanent for x >= x1 :=
    ceil(1/(4*rho*(1-rho))) (monotone in x).
  * (L5) c = 1, odd n >= 3: golden relabel (K2366): the mirror band IS
    the fwd(n-1) band; its published closed edges give T_high =
    (T2' - tau')/2 with T2' = S, tau' = P: the SAME formula. n = 1 is
    covered by L3/L4 with rho = 0.

## Corollaries (machine-checked on grids)

  * (C1) The mirror band is non-empty for ALL c >= 1, odd n >= 3, with
    width = (2S + (c-1)*(c*d2 + 2P))/2 > 0. This upgrades K2366's
    per-instance machine check (4d2(T2-tau)+4 > d2^2) to a universal
    corollary of the two closed edges.
  * (C2) lambda0 < T_high always: 4*P*(d2-P) <= d2^2 (AM-GM), so
    lambda0 in band <=> margin' > 0 (K2366 law) with BOTH edges closed.
  * (C3) T_high < 0 for n >= 3 (P*(d2-P) > 1), and |T_high| grows like
    d2*rho*(1-rho)/2 (exponential in n, ratio per step ~ gamma^2).

## Parts

  A conventions + core identities: B_p = x, A_of, feasibility
    equivalence (exact Z[sqrt(D)] signs), binder identities
    (p* = q1 + conv_{n-2} = 2*conv_n - (c+1)*conv_{n-1}, A_p* = S - P,
    p* - q1 = conv_{n-2}, p* - q2 = conv_{n-2} - conv_{n-1}), the
    decomposition identity (L2), the disk identity, binder ON the circle
    at lambda = T_high (3-tie), n = 1 second binder.
  B sign lemmas, c in 1..40 x odd n in 1..13: S*d2 - P^2 = 1,
    det(conv_{n-2}, conv_{n-1}) = +-1, recurrence identities,
    P >= 0 (= 0 iff n = 1), rho in (0, 1/2) for c >= 2, componentwise
    positivity facts, A* < 0 and P*(d2-P) > 1 for n >= 3, AM-GM.
  C row-2 (x = 1) argmin: exact scan over a wide b window (c in 1..12,
    odd n in 1..11), difference signs, binder feasibility, runner-up
    gap = 2P.
  D rows x >= 2: exact row minima vs x*A* (c in 1..12, odd n in 1..11,
    x = 2..64 with x1+8 extension), case A/B classification, certified
    gap bounds x*(x-1)/d2 (case A) and x*(x-1)*S (case B), permanence of
    case A beyond x1.
  E independent band-engine scan (K2366 method ported: per-row vertex
    candidates + phi_+ termination), c in 1..12, odd n in 1..11:
    t_high == (S-P)/2, amax_hi == the predicted binder set, t_high >=
    phi_+(2), non-empty.
  F cross-walk: the 44 published mirror rows (K2367 expected_metallic
    .json and K2366 band-log.json, embedded verbatim in data/) vs the
    closed form: t_high, t_low = -(T2-tau)/2, amax_hi, width formula,
    margin law (lambda0 - t_low = margin/2, lam0_in <=> margin > 0),
    lambda0 < t_high.
  G corollaries: c = 1 golden relabel (mirror band == fwd(n-1) band,
    both edges, amax (2,0) in fwd coords = (2,-2) in mirror coords),
    n = 1 UNIT-BAND window consistency (f >= 1/2 with equality exactly
    at the two binders), non-emptiness via width on c in 1..40 x
    n in {3,..,13}, K2366 integer nonemptiness fact re-checked,
    lambda0 < T_high via AM-GM.

## Results

MIRTHIGH_OK checks=52522 failures=0, 3 runs byte-identical (logs and
JSON sha256-equal), stderr empty, ~0.4 s/run, no float (Fraction +
Z[sqrt(D)] only). All 44 published mirror rows reproduced by the closed
form (t_high, t_low, amax_hi) and by the independent scan; both data
files agree with each other row-by-row.

Development bugs disclosed: none at publication time (one test-side
arithmetic slip during local pre-verification of the width formula was
caught before the kit was written; the kit itself never failed).

Epistemic status: 11x11 empty board remains UNKNOWN (unchanged); no
verdicts consumed. check.py/build.py not run (no repo checkout, fast
lane convention, disclosed). The user's computer is unreachable
(scheduled task run).
