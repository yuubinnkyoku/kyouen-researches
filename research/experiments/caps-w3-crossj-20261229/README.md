# caps-w3-crossj-20261229 — w=3 cross(j) theorem kit (fast lane)

**Theorem (full dichotomy, w=3, per j ∈ {5,…,12}).** Let
`t*_m = q*_m − 1` where `q*_1..q*_10 = 10/28/73/179/421/967/2186/4878/10770/23574`
are the K8062 rung thresholds, and define

```
tc(j)    := t*_{j−2} − 2^(j−1)          (crossing t-value)
cross(j) := tc(j) + 1 = q*_{j−2} − 2^(j−1)   (first q where the ladder wins)
Delta_j(3,t) := S(rung(j,1)) − S(2,2)
```

Then for every j ∈ {5,…,12}:

```
Delta_j(3,t) <= −2  for all t in [j, tc(j))
Delta_j(3,t) >=  2  for all t >= tc(j)
```

i.e. `B(j,1) < B(2,2)` strictly below the crossing and `B(j,1) > B(2,2)`
above it, with a **single** crossing. j = 4 (tc(4) = 19, cross(4) = 20) is
K8071 Lemma D4-3. The cross table:

```
j        : 4    5    6    7    8     9     10    11     12
cross(j) : 20   57   147  357  839   1930  4366  9746   21526
```

This upgrades K8061 observation D's cross family (finite scan
4/20/57/147) to theorem grade for j = 4..12 and extends it to j = 12.

**Corollary (w=3 winner map, blocks 3..10).** In block m
(q ∈ [q*_{m−1}, q*_m), ladder side B(m+2,1), j = m+2):

```
B(2,2) wins M      for q in [q*_{m−1}, q*_m − 2^(m+1))
ladder B(m+2,1)    for q in [q*_m − 2^(m+1), q*_m)
```

The B(2,2) sub-window is always nonempty (t*_{m−1} < tc(m+2), checked
exactly). Combined with K8071 (blocks 0–1, q < 28) and the K8062
thresholds, the **w=3 below-Φ(3) winner map is fully explicit for all
q ≤ 23573**.

## Proof (machine-checked per j)

`Delta_j = A·P_j(t)/Q_j(t) + (3−j)` with `A = C(2t−2, t−2) ≥ 1`;
`P_j` monic with integer coefficients, `Q_j` integer coefficients,
`deg P_j = ⌊j/2⌋+1`, `deg Q_j = ⌊j/2⌋` (coefficient tables in the
verifier; X2 verifies the identity against the engine exactly, X3
re-derives it from the closed form via falling-factorial ratios).

1. `Q_j > 0` and root-free on [j, ∞) (X4, Sturm).
2. `P_j` has exactly one real root in [j, ∞), located in (tc−1, tc);
   `P_j(j) < 0`, `P_j(tc) > 0` (X4).
3. Negative side (j ≥ 5): integer coefficients and no integer roots give
   `P_j ≤ −1` at integers on the negative stretch, so
   `Delta_j ≤ −A/Q_j + 3−j < 3−j ≤ −2`.
4. Positive side: `P_j ≥ 1` at integers, so `Delta_j ≥ A/Q_j + 3−j ≥ 2`
   because `A/Q_j ≥ j−1` on [tc, ∞): exact base value at tc (X5) plus
   strict monotonicity of `A/Q_j` on [tc, ∞), from
   `N_j = 2t(2t−1)Q_j(t) − (t−1)(t+1)Q_j(t+1)` root-free and positive
   on [tc, ∞) (X4).

The identity in step 4's first inequality needs `A/Q_j ≥ j−1` only from
t = tc on, which is exactly where `P_j ≥ 1` holds.

## Gates (all fail-closed; ALL GATES PASS)

- **X1** Δ_j closed form (2t−2 / 2t−j binomial basis) vs engine,
  j = 4..12, t ∈ [j, j+25]: 234 pts, 0 bad.
- **X2** rational identity `A·P_j/Q_j + (3−j)` == engine (exact
  Fractions), grid + decisive points: 161 pts, 0 bad.
- **X3** declared P/Q tables match the sympy derivation (monic,
  integer, degrees): j = 4..12, 0 bad.
- **X4** Sturm: P_j exactly 1 root in [j,∞), in (tc−1,tc); Q_j
  root-free positive on [j,∞); N_j root-free positive on [tc,∞);
  tc inside its block (t*_{j−3} < tc < t*_{j−2}): 0 bad.
- **X5** magnitude `A(tc)/Q_j(tc) ≥ j−1` exact, j = 5..12: 0 bad
  (min numerator bit length 92).
- **X6** engine sign regression: exhaustive t ∈ [j, tc] for j = 5..8
  (single sign flip each), decisive + block-edge points j = 9..12:
  1466 pts, 0 bad.
- **X7** K8062 threshold regression: rung (j+2,1) below Φ(3) at
  t = q*_j − 2 and above at t = q*_j − 1, j = 1..10: 20 pts, 0 bad.
- **X8** winner map full enumeration (w=3): below-Φ(3) tier max M and
  unique achiever == prediction at q ∈ {28, 56, 57, 73, 100, 147}
  (block 3 both sub-windows, block 4 start + both sub-windows):
  6 races, 0 bad, achievers unique.
- **X9** cross table: engine Δ_j ≤ −2 at t = cross(j)−2 and ≥ 2 at
  t = cross(j)−1 for j = 4..12; j = 5, 6 values (57, 147) match
  K8061's observations: 0 bad.

## Scope / not claimed

- j = 4 is cited from K8071 D4-3, not reproved here (X1/X2 cover its
  identity; the dichotomy itself is K8071's).
- **Not claimed**: j ≥ 13 (no q*_{j−2} threshold exists yet in K8062);
  a closed form for P_j/Q_j at general j (tables are per-j, derived
  symbolically each time); the reason the crossing offset is exactly
  2^(j−1) (recorded as an observation, not explained); w ≥ 4 analogues;
  d = 1 / d = 0 tiers; 11×11 adjudication (verdicts NOT consumed).
- Δ_j for j ≥ 5 is a below-Φ(3)-tier comparison only; the winner map
  corollary uses the K8062 block/threshold structure and K8071's
  blocks 0–1 assembly.

## Files

- `scripts/verify_w3_crossj.py` — verifier (all gates; writes JSON).
- `output/w3_crossj_verification.json` — gate report (all_pass: true).
- `MANIFEST.sha256` — checksums of the kit files.

## Reproduce

```
python scripts/verify_w3_crossj.py   # needs sympy; ~2 min, ALL GATES PASS
```

Kit: `caps-w3-crossj-20261229` (fast lane, K8073). Engine conventions
identical to the other caps kits (raw_S / B / Φ as in K8069/K8071).
