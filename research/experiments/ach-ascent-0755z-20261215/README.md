# ach-ascent-0755z-20261215 — ASCENT (SHIFT-APEX) theorem kit [fast lane s11]

## What this is

Machine verification of the witnesses for the **ASCENT (SHIFT-APEX)
theorem**, a new elementary closure rule for achievable on-set sizes:

> **Theorem (ASCENT).** Let `n >= 2`, `L0` a rank-(n-1) lattice in
> `R^(n-1)`, `h` a point with on-set `B = S_{L0}(h)` (nonempty, empty
> sphere, radius `r > 0`; note `h` not in `L0`). Let `0 < s < t` with
> `(t-s)^2 = r^2 + s^2`. Then `L = L0 + Z*(h,t)` (rank n) has on-set at
> `c = (h,s)`:
> `S_L(c) = (B x {0}) U {(h,t)}`, size `|B| + 1`.
>
> **Proof.** Points of `L` are `(f + k*h, k*t)`, `f in L0`, `k in Z`;
> `dist^2(c, (f+kh, kt)) = |(1-k)h - f|^2 + (s-kt)^2`.
> `k=0`: `|h-f|^2 + s^2 = R^2` iff `f in B` (base emptiness/exactness).
> `k=1`: `|f|^2 + (t-s)^2 = R^2` iff `f = 0` (the apex).
> `k=-1`: `>= (s+t)^2 > R^2` (s,t>0). `k>=2`: `>= (2t-s)^2 > R^2` (t>s).
> `k<=-2`: `>= (s+2t)^2 > R^2`. QED
>
> **Rational parametrisation:** for rational `r^2` and rational
> `u in (0,r)`: `s = (r^2-u^2)/(2u)`, `t = r^2/u` are rational,
> `0 < s < t`, and satisfy `(t-s)^2 = r^2 + s^2`.
>
> **Corollary (ACH-ASCENT):** `r in ach(n-1)` (rational witness)
> implies `r+1 in ach(n)`.

The shift `s > 0` is the key trick: the naive apex `c = (h,0)` (s=0)
forces the reflected apex onto the sphere (bipyramid), because
`2h in L0` whenever the base cell is centrally symmetric about `h`;
`k=-1` above shows how `s > 0` escapes this.

## New results (all machine-verified here; theorem hand-proved in item)

- **7 in ach(4)** — base: FCC octahedron (6 points). Closes the first
  open rank-4 value; rank-4 open shrinks `{7,11,13,14,15} -> {11,13,14,15}`.
  Witness `A4-7`/`W4-7`: `L = Z(1,1,0,0)+Z(1,0,1,0)+Z(0,1,1,0)+Z(1,0,0,2)`,
  `c = (1,0,0,3/4)`, `R^2 = 25/16`, on-set = 6 octahedron points + apex,
  affdim 4 (a genuine 4D Delaunay cell: pyramid over octahedron).
- **9 in ach(4) via a new direct route** — `W4-9`: cube-pyramid cell of
  `Z^3 + Z(1/2,1/2,1/2,2)` at `c = (1/2,1/2,1/2,13/16)`, `R^2 = 361/256`
  (previously 9 was only known as the product 3*3).
- **11, 13, 17 in ach(5)** — `A5-11` (base: PYR+Z 10-cell),
  `A5-13` (base: FCC+Z 12-cell), `A5-17` (base: Z^4 16-cell).
- **14, 19, 21, 33 in ach(6)** — `A6-14` (base: the new 13-witness),
  `A6-19` (18+1), `A6-21` (20+1), `A6-33` (32+1).
- Cross-checks: 3,4,5,6,9 in ach(4) and 8,10 in ach(5) re-derived by
  ascent, agreeing with the known product/monotone values (in
  particular 9 = 8+1 agrees with 9 = 3*3).

## Verification performed per witness (exact, Fraction/int only)

1. every claimed on-set point is a lattice member;
2. all at distance^2 exactly `R^2` from the center;
3. certified-box sweep (bound `|alpha_i - gamma_i| <= sqrt(Ginv_ii * R^2)`,
   proved via the dual basis): no lattice point strictly closer than
   `R^2`, and the points at `R^2` equal the claim exactly;
4. PARITY: on-set points pairwise distinct mod `2L`;
5. NONNEG-PAIRS: `<q1-p, q2-p> >= 0` for all distinct `p,q1,q2`;
6. affine span dimension recorded (ascent witnesses from full-dim bases
   give genuine Delaunay cells);
7. ascent structure: on-set `== (B_base x {0}) U {(h_base, t)}`;
8. ascent hypotheses: `0 < s < t`, `(t-s)^2 = r^2 + s^2`, `h_base not in L0`.

29 witnesses total; `ASCENTACH_OK checks=109070 failures=0`;
3 runs byte-identical, stderr empty.

## Files

- `scripts/ascent_ach.py` — the kit (stdlib only, no floats, no
  randomness, no timestamps, deterministic).
- `output/ascent-log.json` — structured log of all witnesses.
- `output/run{1,2,3}.{log,err}` — three runs, byte-identical logs,
  empty stderr.

## Reproduce

```
python3 scripts/ascent_ach.py   # ~2 s; prints ASCENTACH_OK line
```
