# Fast lane declaration: K8300 — caps m=4 row L(6)=(6,1): first non-polynomial exit, corridor theorem 3v-13 <= e(v) <= 3v

- Timestamp: 2026-12-31 13:30Z (1100z fast-lane session, continuation)
- Lane: fast lane. Prior state at declaration: HEAD 7373fc1b (K8299 EXIT27 published). K8300 confirmed free.

## Claim to be proven (universal theorem, caps model, m=4, row L(6)=(6,1), d=2)

Conventions: t >= 4, w >= 4, v := w-2, N = t(w-1), below ⟺ V >= 1, e(v) := max{t >= 4: V >= 1}.

1. **Raw closed form (first 3-base-level shape)**:
   V(L6) = 17 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-6)C(N-1,t-1)
           - 2C(N-6,t) - (t-1)C(N-6,t-1)
   (terms sit at THREE base levels N-1, N-4, N-6 — unlike (2,6)/(2,7) single-basis shapes).
2. **Rational Pascal form (basis C(N-6,t-1))**:
   V·D* = C(N-6,t-1)·NumL6 + 17·D*,  D* = t(tv)(tv-1)(tv-2)(tv-3)(tv-4) > 0 (tv >= 5),
   NumL6 = -(v^4+8v^3+10v^2+5v+1)t^7 + (3v^5+11v^4+68v^3+134v^2+88v+21)t^6
         - (40v^4+196v^3+607v^2+581v+175)t^5 + (241v^3+1121v^2+1770v+735)t^4
         - (788v^2+2456v+1624)t^3 + (1256v+1764)t^2 - 720t   (degree 7 in t).
3. **Theorem EXITL6-C (corridor, universal)**:
   (i) UPPER: V(t,v) <= 0 for every t >= 3v+1, v >= 2.
       Proof: 8-level NEGATIVE CASCADE at base 3v+1: D7 NumL6 = -5040(v^4+8v^3+10v^2+5v+1) < 0,
       and E_k(v) := D^k NumL6(3v+1, v) < 0 for k=0..7, all v >= 2 (each a polynomial in v,
       negative_forall_ge from v=2, nb <= 356). Descending induction (D^k(t+1) = D^k(t) + D^{k+1}(t))
       gives D NumL6 < 0 on [3v+1,inf) hence NumL6 < 0 on [3v+1,inf). Sign transfer:
       Num <= -1 and C(N-6,t-1) > 17·D* ⟹ V·D* <= -C+17D* < 0. Chain: base checks
       (v in [6,60]: exact at t=3v+1; v >= 61: C(n,k) >= (n/k)^k >= (v+1/2)^{t-1} >= v^{3v}
       > 69632·v^11 >= 17·D*; v in [2,6): direct V-scan on [3v+1,25] + exact base at t=25)
       + step (2t-5)t^5 >= (t+1)(t+2)^5 for t >= 25 (degree-6 scale bound).
   (ii) LOWER: V(3v-13, v) >= 17 >= 1 for every v >= 6.
       Proof: P(v) := NumL6(3v-13, v) >= 0 for all v >= 6 (degree-9 polynomial in v,
       positive_forall_ge from v=6, nb = 24991); then V·D* = C·P + 17D* >= 17D* ⟹ V >= 17.
   (iii) COROLLARY: e(v) is finite for every v >= 2, and 3v-13 <= e(v) <= 3v for all v >= 6.
       Both corridor edges are ATTAINED: e(2) = 6 = 3v, e(200) = 587 = 3v-13 (exact).
4. **Structure (first non-polynomial exit)**: the t-leading O(v^5) terms cancel exactly at every
   base level (2-1-1 = 0 pattern in each level's main balance), leaving O(1/v) residue —
   the main-balance rule cannot predict e(v); the exit is 3v - delta(v) with BOUNDED delta
   instead of a polynomial law. delta(v) = 3v - e(v) in [0,13] for v <= 1000 (exact),
   delta = 13 at v in {200,500,1000} (stabilization candidate, observation grade).
   Below-set is a single interval [4, e(v)] for v <= 60, t <= 1200 (finite verification grade).

## Gates (verify_exitL6_corridor.py)
G1 engine regression + raw form; G2 Pascal identity + closed forms + D7 constant;
G3 negative cascade (E_k identities + universal signs + grid corroboration);
G4 sign-transfer chain (Pascal step, D* step bound, h(t) step, bases, crude bound v>=61,
small-v scans); G5 lower endpoint P(v) + V(3v-13) grid; G6 assembly (exact exits v=2..200
via NumL6 bisection, corridor assertions, tightness, engine end-to-end, B-level).

## Publication plan
research/experiments/caps-m4row-exitL6-20261231/ (README.md, scripts/verify_exitL6_corridor.py,
output/exitL6_verification.json, MANIFEST.sha256), knowledge item K8300-caps-m4-exitl6-corridor.md
(kind: proposition, status: proved upon ALL GATES PASS), session log. Main direct. On conflict: record and defer.
