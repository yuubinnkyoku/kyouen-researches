# Kit: T2-EXACT (K8409, fast lane)

Theorem (universal, hand proof; exact zero set of the k=2 slice of
the t=0 column):

> For all integers `a >= 6`, `v >= 0`:
> `d_2(0)|(a,v) = 0` iff `0 <= v <= (a-3)//2`,
> and `d_2(0)|(a,v) > 0` outside that band.

This upgrades the finite observation T2-ZERO-SET-EXACT (this
session's starting point: zero set exactly the band on
`a in [6,30] x v in [0,50]`) to a universal theorem, and supplies
the converse direction that DK-ZEROS (K8406) leaves open for k=2:
K8406 proves `d_k(0) = 0` for `v <= (a-1-k)//k` (band zeros); T2-EXACT
shows there are NO further zeros for k=2.

Structural consequence for Conjecture LOW-DIAG-NONNEG-V4 (K8400):
its k=2 slice is NOT strictly positive on the `v >= 4` side — boards
with `a >= 2v+3` (e.g. (11,4), (12,4), (13,4), (13,5), ...) have
`d_2(0) = 0` structurally. Nonnegativity survives; strict positivity
must be qualified exactly by the T2-EXACT band (and, for general k,
conjecturally by the DK-ZEROS bands).

## Proof (hand; three regimes)

`d_2(0)|(a,v) = NumL_a(a,2,v) - 2 NumL_a(a,1,v) + NumL_a(a,0,v)`
with `NumL_a(a,0,v) = 0` identically (board identity).

1. **Band, `v <= (a-3)//2`**: `v <= a-2`, so `NumL(1) = 0` by
   T1-CLOSED-FORM (K8404) and `d_2 = NumL(2)`. Each of the six
   summands of `NumL(2)` vanishes: at `v = 0` via the `tv` factors;
   at `v >= 1` via `j = 2v+2 in [4,a-1]` (kills t1..t4 through the
   `N-j` products, `N = 2(v+1)`) and `i = 2v in [0,a-1]` (kills t5,
   t6 through the `tv-i` products). So `d_2 = 0`. (k=2 case of
   DK-ZEROS, K8406.)
2. **Mid, `(a-3)//2 < v <= a-2`**: `NumL(1) = 0` (T1), so
   `d_2 = NumL(2) > 0` by T2-THRESHOLD (K8406):
   `NumL_a(a,2,v) = prod_{m=0}^{a-3}(2v-m) * Q_2(v)`,
   `Q_2(v) = 12(a-5)v - 2a^2 + 10a + 4` with its only root
   `v_0 = a/6 - 1/(3(a-5)) < (a-1)/2`; outside the band all factors
   `2v-m` and `Q_2(v)` are strictly positive.
3. **Tail, `v >= a-1`** (new): the exact forms of T-FACTOR (K8406)
   and T1 (K8404) give
   `NumL(2) = prod_{m=0}^{a-3}(2v-m) * Q_2(v)` and
   `NumL(1) = 3(a-5) * prod_{m=0}^{a-2}(v-m)`.
   Pairing `2v-m >= 2(v-m)` over `m in [0,a-3]`:
   `prod(2v-m) >= 2^{a-2} prod(v-m)`; multiplying by `Q_2(v) > 0`
   (`Q_2` increasing, `Q_2(a-1) = 2(5a^2-31a+32) > 0` for `a >= 6`),
   `d_2 >= prod_{m=0}^{a-3}(v-m) * B(v)` with
   `B(v) = 2^{a-2} Q_2(v) - 6(a-5)(v-a+2)`.
   `B` is linear in `v` with slope `(a-5)(12*2^{a-2}-6) > 0`, so
   `B(v) >= B(a-1) = 2^{a-2}*2(5a^2-31a+32) - 6(a-5)`;
   `5a^2-31a+32 >= 26` (increasing for `a >= 4`, value 26 at a=6)
   and `2^{a-2} >= a` (a >= 6) give `B(a-1) >= 52a - 6(a-5) =
   46a+30 > 0`. Hence `d_2 > 0`.

## Verifier

`scripts/verify_t2exact.py` (stdlib only, no sympy, no network):

- exact integer / Fraction arithmetic; fail-closed; deterministic,
  byte-identical rerun (md5 confirmed); runtime ~0.5 s;
- output: `output/t2exact_verification.json` (status "ALL PASS").

Gates: G1-REG (NumL(0) identity 315; T1 closed form 779; T2 product
form as a per-a polynomial identity in v, a+1 points vs degree <= a,
a in [6,40]: 840; Q_2 root position v_0 < (a-1)/2, Fractions,
a in [6,200]: 195), G2-BAND (376 band zeros + 2,256 six-summand
vanishing checks, a in [6,40]), G3-MID (394, a in [6,40]), G4-TAIL
(3,465 + 295 pins: a in [6,40], v in [a-1,120], exact forms,
per-factor pairing identities, product bound `d_2 >= prod*B(v)`,
B slope pin, B(a-1) form + positivity, quadratic pins a in [6,300]),
G5-CENSUS (zero-set exactness, 1,377 checks, 279 band zeros,
a in [6,30] and {50,100} x v in [0,50]), G6-DKX (DK-ZEROS cross-tie
k in {1,2,3}: 764).

Tamper tests (8, all fail-closed, observed): band edge +1 => G5 FAIL;
Q_2 coeff 12→13 => G1 FAIL; T1 const 3→4 => G1 FAIL; pairing factor
identity m→m+1 => G4 FAIL; B slope −6→−7 => G4 FAIL; engine t3
coeff −2→−1 => G1 FAIL; G6 band formula +1 => G6 FAIL; quadratic
pin 26→27 => G4 FAIL.

## Relations

- extends K8406 (T-FACTOR: T2-THRESHOLD, DK-ZEROS) and K8404
  (T1-CLOSED-FORM); both are load-bearing in regimes 1-3;
- the k=2 slice structural-zero prediction for
  LOW-DIAG-NONNEG-V4 (K8400); consumed by the v4low kit's unified
  census (G5 k=2 rule) and G7-T2CENSUS;
- same engine as `caps-m4row-leadt0-20270101` .. `caps-m4row-tfactor-20270101`.

## Open follow-ups

- T3-EXACT (`d_3(0)` zero set vs the DK-ZEROS band
  `v <= (a-4)//3`): K8406's T3-CLOSED gives `Q_3` positive definite,
  so the band/mid regimes are the same argument; the tail regime
  needs a `NumL(2)`-vs-`NumL(3)`-style bound with the cubic `Q_3`.
- General-k EXACT (no extra zeros beyond the DK-ZEROS band for
  k >= 3): open.
