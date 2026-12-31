# three-row-q4-s-side-dual-20261231

3xM q=4 comp2, S-side dual view: exact root-sieve census extended to
3e8/1e9 (Theorem A two-system gate), the Euler-product constant G, and the
E(S) = T(S) - M(S) model-error measurement. Declared in commit 28e65d83
(0520z fast lane,
research/log/2026-12-31-0520z-fast-lane-s-side-dual-declaration.md).
Companion item: research/knowledge/items/K8281-s-side-dual-census-euler-g.md.

Builds on K8268 (closed-form density program fast_census.js, model
M(S)/S -> 0.247973444070) and K8269 (mult(s) = (D-S)/2 universal closed
form, factor_mult.js). Conventions: K1671/K2068/K8267/K8268. Canonical
equation `a2*(s-a2) = 2*a1*(s-a1)+2`, `0 <= a1, a2 < s/2`, `s >= 3`;
`mult(s)` = number of solutions at span `s`; `T(S) = sum_{3<=s<=S}
mult(s)`.

## 1. Scope and results

Four deliverables declared at 0520z:

**(a) Theorem A two-system gate (census_1e6_twosystem.txt).** The exact
root-sieve census (independent engine, this kit) reproduces the K8269
published checkpoints at 1e6/1e7/3e7/9e7 digit-for-digit, and the Theorem A
identity `H(S) = 2T(S) + P(S)` holds per-s with zero violations, where
`H(S) = sum_{s<=S} h(s)`, `h(s^2+8) = Dv(s) * filter(s)` accumulated
during the sieve, and `P(S)` counts Pell spans `s = 4y` with
`w^2 - 2y^2 = 1` (th3 check: every Pell span has mult >= 1, no non-Pell
span reaches the middle class). This is an exact integer cross-check
between two independently written engines (factor_mult.js per-s at 1e5:
99,998 spans, 0 mismatches; census_v3 checkpoints vs published values).

**(b) Euler product G (euler_G_z1e8.txt).** The constant

```
G = prod_p (1 - chi8(p)/p)^(-1) * (1 - 1/p)     = 0.3967575105
```

(`chi8` = Kronecker character (2/.), p = 2 factor 1/2) computed at
z = 1e6/1e7/1e8: stable to 1e-12 across z (truncation error ~1e-10).
Partial-constant identifications: `A_chi8 = -0.562500856`,
`A_chi-4 = -0.334981325`, `L(1,chi8) = ln(1+sqrt2)/sqrt2` confirmed to
1.8e-12. **Refutation recorded**: `2*mu*rho_inf = 0.495946888` (K8268
cited theoretical value of 2T/S limit) is NOT G; the gap
`0.0991893776` (20.0% of 2*mu*rho_inf) is attributable (heuristically,
not proved) to large-d contributions in the window sum — a Titchmarsh
phenomenon. The p=2 lesson: including p=2 in the even-k P(chi^k, k)
shifts every A_chi by +(1/2)ln(4/3) = 0.143841 and produces a spurious
z-independent G = 0.2976; the z-independence check cannot catch this,
only a direct A_chi partial-sum comparison can.

**(c) Census extension to 1e8, 3e8, 1e9 (census_1e8_raw.txt,
census_3e8.txt, census_1e9.txt).** First exact censuses past the 2^53
wall of the K8269 engine. n = s^2+8 is held as 3 limbs of 20 bits
(base 2^20), all strip arithmetic exact for Smax <= 1073741800.
Checkpoints reproduce 1e6/1e7/3e7/9e7 exactly; new ladder top:
T(1e9) = 247,971,469, N(1e9) = 105,084,290, Hsum = 495,942,949
(= 2T+11, Theorem A per-s), P(1e9) = 11, maxMult = 128.

**HEADLINE: six new mult classes certified by complete enumeration
below 1e9** — 27 @ 355,174,883; 30 @ 817,162,480; 54 @ 916,452,765;
72 @ 377,204,775; 96 @ 340,313,347; 128 @ 771,252,495 (maxMult jumps
64 -> 128). None appear in prior exact data (K8269 census stopped at
9e7) or the search-lane certified list (11, 14, 17, 22). The K8269
certified mult=14 first occurrence (s = 146,335,776) is independently
confirmed at 3e8. Certified absences below 1e9: mult = 11, 17, 22.

**(d) E(S) measurement (model_E_points.txt).** The analytic model
M(S) (K8268 density program, rewritten as model_v3.js with exact isqrt
and compensated summation) evaluated at 7 points from 1e6 to 1e9;
E(S) = T(S) - M(S) computed at all 7. E/S is O(1e-5) to 1e-6,
sign-changing (-,-,+,-,+,-,-), with no monotone drift or clean decay
through 1e9.

## 2. Rebuild note (honest record)

The 0520z session lost its entire working directory to a sandbox
environment reset mid-run (the in-flight 1e9 census died at
utime 778s). All engines were rebuilt from their mathematical specs and
re-verified before use:

- `census_v3.js`: independent rewrite of the lost census_v2.js from the
  K8269 spec (root sieve + 3-limb base-2^20 strip). Re-verified: (i)
  per-s agreement with factor_mult.js over 99,998 spans at 1e5 (0
  mismatches); (ii) exact reproduction of the published checkpoints
  1e6/1e7/3e7/9e7; (iii) Theorem A identity per-s, identFails = 0.
- `model_v3.js`: independent rewrite of the lost model_v2.js from the
  K8268 fast_census.js modelAt formulas. Calibrated at S=1e6 against
  fast_census modelAt (exact agreement), then all 7 M values reproduce
  the pre-reset model_v2 values digit-for-digit.
- `euler_G.js`: full source survived; G re-confirmed.

Two bugs were found and fixed during the rebuild, both worth recording
as engine-construction lessons:

1. **32-bit wraparound in `mid >>> 20`**: for s >= 2^26 the limb
   extraction `mid >>> 20` wraps (mid >= 2^32 survives JS `>>>` as
   modulo 2^32), corrupting the middle limb. Fixed with
   `Math.floor(mid / 1048576)`. Invisible at 1e5-3e7 verification
   scales; crashed at s = 2^26.
2. **powmod/Tonelli precision wall at p > sqrt(2^53) = 94906265.6**:
   every naive `(r*b) % m` in modular code is exact only while
   (m-1)^2 < 2^53. Root tables for Smax >= ~9.5e7 contain primes past
   this wall (B = Smax+4). Two failure modes were observed in sequence:
   (i) the first 3e8 attempt crashed at p = 94906297 with a spurious
   "root fail" (Tonelli-Shanks Euler criterion computed inexactly in
   powmod); (ii) after fixing powmod with a 15-bit split mulmod, the
   SAME wall survived inside Tonelli-Shanks' order-finding loop
   (`tt = (tt*tt) % p`), which produced a wrong order and an INFINITE
   LOOP — the engine hung silently at the first prime past the wall.
   Final fix: every modular product in sqrtModP routes through the
   split mulmod (each partial product < 2^45), cross-checked against
   BigInt powmod on 200 random moduli in [9.49e7, 2.95e8] (0
   mismatches) and 300 wall-region primes (0 mismatches). The wall is
   distinct from the n = s^2+8 < 2^53 wall that motivated the 3-limb
   design: it bites the ROOT TABLE at the same Smax threshold, and a
   3-limb strip engine can still die (or hang) through its root table.

## 3. Files

- `scripts/census_v3.js` — exact root-sieve census, 3-limb base-2^20,
  split mulmod. `node census_v3.js <Smax> [json]`, or `dump` mode.
- `scripts/euler_G.js` — Euler product G with partial-constant
  identification and z-independence check.
- `scripts/model_v3.js` — analytic M(S) model (K8268 formulas),
  exact isqrt (double fast path + BigInt strict fallback),
  Kahan-Neumaier summation. `node model_v3.js S1 S2 ...`.
- `output/census_1e6_twosystem.txt` — two-system gate at 1e6.
- `output/census_1e8_raw.txt` — full 1e8 census report (new checkpoint).
- `output/census_3e8.txt`, `output/census_1e9.txt` — census reports
  (formatted, with notes; raw JSON lines in census_3e8.json.log /
  census_1e9.json.log preserved alongside in the kit).
- `output/euler_G_z1e8.txt` — G computation log and conclusion.
- `output/model_E_points.txt` — M(S)/E(S) tables.
- `MANIFEST-sha256.txt` — checksums.

## 4. Epistemic status

- 11x11 empty board: UNKNOWN. Verdicts not consumed. All rows
  adoption-pending scratch. WIN/LOSS determination is the chain
  owner's exclusive authority. check.py/build.py not run (sandbox has
  no repo tooling; generated areas not touched — items/experiments/log
  append only).
- Theorem A identity, checkpoint reproduction, per-s cross-check:
  exact integer verification (this kit).
- G value: high-precision computation with z-independence check; the
  identification 2*mu*rho_inf != G is a refutation of a candidate
  identity, not a theorem about the gap's provenance. The large-d
  attribution is a heuristic explanation.
- M(S): analytic model values (K8268 program, cited, not re-proved
  here). E(S): exact differences census-minus-model.
- mu*rho_inf theoretical value cited from K8268.
