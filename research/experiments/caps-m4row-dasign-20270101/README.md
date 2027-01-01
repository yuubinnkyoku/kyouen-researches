# Kit: DA-SIGN-COMPLETE (K8402, fast lane)

Theorem (2-variable universal, caps-m4 row, t=0 leading differences):

> For all integers `a >= 6`, `v >= 2`:
> `d_a(0)|(a,v) < 0`  iff  `v <= v+(a)`,
> where `v+(6) = 7`, `v+(7) = 4`, `v+(a) = 3` for `a >= 8`.
>
> Equivalently the negative set is
> `{v in {2,3}, a >= 6} U {(6,4),(6,5),(6,6),(6,7),(7,4)}`,
> exactly the five exception boards of K8389/K8400 (where the t=0
> negative band extends beyond v in {2,3}).

Here `d_k(0)|(a,v)` is the k-th finite difference at `t=0` of the number
of legal moves `NumL_a(a,t,v)` on the (a,v) board (engine identical to the
K8400/K8401 kits).

## Proof architecture

1. **v in {2,3}, a >= 6: negative.** Universal by K8401 STAIR-T0, j=1
   (`d_a(0) < 0` for all `a >= 6`, `v in {2,3}`).
2. **a >= 8, v >= 4: positive (V4-DA-POS).** With
   `N := 2*v^2*(v+1)^5 * d_a(0)/a!` (an exact integer; N-form tied to the
   engine in G2 on a in [6,25] x v in [2,30] plus sparse points up to
   (100,50), (30,60)):
   `N = (v+1)^a * v^3 * R(a,v) - v^a * (v+1)^5 * W(a,v)` where
   - `R = a^2 v^3 - 3a^2 v^2 - 3a^2 v - a^2 + 3av^3 + 7av^2 + 3av + a
      + 4v^4 - 12v^3 - 16v^2 - 28v - 4`
   - `W = a^2 v - a^2 + av + 3a + 4v^2 - 2v - 2`
   - **R > 0** for `a >= 8, v >= 4`: shifted certificate at (8,4),
     all-nonneg, const 2612 (G3).
   - **Truncation** (hand, binomial theorem, all omitted terms positive):
     `(1+1/v)^a >= sum_{i<=4} C(a,i)/v^i`, and `C(a,i) >= 0` (G4 sanity).
   - `G' := sum_{i<=4} C(a,i) R v^(7-i) - v^4 (v+1)^5 W` is a polynomial
     with rational coefficients (C(a,4) carries 1/24); the kit pins the
     integer polynomial `24*G'`. Identity verified on the 8x12 grid
     a in [0,7] x v in [0,11] (degrees <= 6 in a, <= 11 in v, so grid
     agreement forces polynomial identity). **24*G' > 0** for
     `a >= 8, v >= 4`: shifted certificate at (8,4), all-nonneg,
     const 259,768,320 (G4).
   - Hand step: multiplying `N > 0` by `v^4 > 0` and substituting
     `(v+1)^a = v^a (1+1/v)^a >= v^a * sum_{i<=4} C(a,i)/v^i` (R > 0
     preserves the inequality direction):
     `v^4 * N >= v^a * G' > 0`, hence `N > 0`, hence `d_a(0) > 0`.
3. **a = 6, v >= 8: positive.** `d_6(0)|(6,v) = 360*v*T6(v)` with
   `T6 = 6v^4 - 20v^3 - 200v^2 - 152v - 34` (tied to the engine for
   v in [2,40], G5). `T6(v+8)` all-nonneg, const 286 > 0 (G5), and the
   prefactor `360*v > 0`, so `d_6(0) > 0` for `v >= 8`.
4. **a = 7, v >= 5: positive.** `d_7(0)|(7,v) = 2520*v*T7(v)` with
   `T7 = 12v^5 + 36v^4 - 324v^3 - 468v^2 - 246v - 46` (tied for v in
   [2,40], G5). `T7(v+5)` all-nonneg, const 6524 > 0 (G5).
5. **Finite boundary (G6).** Exact engine census on a in [6,25] x
   v in [2,20] plus sparse points (30,4),(30,10),(40,6),(60,4),(60,30),
   (100,4),(100,50): `d_a(0) < 0` exactly on `v <= v+(a)`. Exact value
   pins on all nine negative boards (6,2)..(6,7), (7,2)..(7,4).

Together: for a >= 8 the negative set is exactly v in {2,3} (step 1+2);
for a = 6 it is v in 2..7 (step 1 + step 3 + census); for a = 7 it is
v in 2..4 (step 1 + step 4 + census). This is the claimed classification.

## Verifier

`scripts/verify_dasign.py` (stdlib only, no sympy, no network):

- exact integer / Fraction arithmetic throughout; fail-closed (any
  mismatch raises, exit != 0);
- deterministic, byte-identical rerun (JSON output with sort_keys,
  no timestamps);
- runtime ~0.3 s;
- output: `output/dasign_verification.json` (status "ALL PASS").

Gates: G1-REG (engine regression, 348 checks), G2-NFORM (586), G3-RCERT,
G4-TRUNC (1600 + 96 + cert), G5-A67 (78 ties + 2 certs), G6-CENSUS (396).

Tamper tests (all fail-closed, observed):
coefficient of `24*G'` 48->47 => G4 FAIL; R const 2612->2613 => G3 FAIL;
pin (6,4) value => G6 FAIL; R coefficient -28->-27 => G2 FAIL.

## Notes

- The t=1 board identity `NumL_a(a,1,v)=0` holds only for the
  non-degenerate boards (v in {2,3}); it fails by degeneration at
  (6,4),(6,5),(7,5). Same convention as the K8401 kit. `NumL_a(a,a,v)=0`
  is false in general and is not asserted anywhere.
- The N-form identity of G2 was derived for the v >= 4 family but holds
  for all v >= 2 (tied on the full grid including v in {2,3}).

## Relations

- extends K8401 (STAIR-T0; supplies the universal v in {2,3} side and
  the engine);
- confirms the five exception boards of K8389/K8400 (exact pins in G6);
- same engine and kit conventions as
  `research/experiments/caps-m4row-leadt0-20270101` and
  `research/experiments/caps-m4row-stair-t0-20270101`.
