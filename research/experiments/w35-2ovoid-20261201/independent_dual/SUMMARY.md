# W(3,5) 2-ovoid in the dual language of Q(4,5): a verified 2-cover

**Status:** duality established, 2-cover verified. Runtime **0.65 s**.
Reproduce with

```sh
python research/experiments/w35-2ovoid-20261201/independent_dual/dual_translate.py
python research/experiments/w35-2ovoid-20261201/independent_dual/verify_result.py   # read-back audit
```

`result.json` is written by the first command; the second command re-checks it
from a freshly built board model only.

## 1. Board models (both built from scratch)

| board | points | lines | 6 points/line | 6 lines/point | collinear pairs |
|---|---:|---:|---|---|---:|
| W(3,5) | 156 | 156 | yes | yes | 2340 |
| Q(4,5) | 156 | 156 | yes | yes | 2340 |

* **W(3,5)**: `V = F_5^4`, `B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2`; points =
  1-spaces (canonical rep: first nonzero coordinate 1, sorted lexicographically);
  lines = totally isotropic 2-spaces.
* **Q(4,5)**: `PG(4,5)` with `Q(x) = x0*x1 + x2*x3 + x4^2`
  (polar form `beta(x,y) = x0*y1+x1*y0+x2*y3+x3*y2+2*x4*y4`);
  points = isotropic 1-spaces (156), lines = totally singular 2-spaces (156).

Point and line counts agree with the standard formulas
`(q^2+1)(q+1) = 156` on both sides.

## 2. The duality (Klein correspondence, explicit)

Work in `Lambda^2 V = PG(5)` with Plücker coordinates
`(p01,p02,p03,p12,p13,p23)` and the Klein quadric
`K : p01*p23 - p02*p13 + p03*p12 = 0`.
The alternating form is the point `B = e0*^e1* + e2*^e3*`, which is **not** on
`K`, so

```
H = { p01 + p23 = 0 }
```

is a non-tangent hyperplane and `K cap H` is a non-singular parabolic
`Q(4,5)`.

* **W-point `A = <a>`  ->  Q-line `L_A = P(A ^ A^perp) = { <a^s> : B(a,s)=0 }`**
  inside `K cap H` (the 6 projective points of `A ^ A^perp`, a projective line).
* **W-line `pi = <u,v>`  ->  Q-point `P(pi) = <u^v>`**.

Both maps are injective (156 distinct images on each side). Incidence is
preserved:

```
A in pi   <=>   P(pi) in L_A       (checked on all 156*156 = 24336 pairs, 0 mismatches)
```

*Proof:* if `A ⊂ pi = <u,v>` with `pi` totally isotropic, then `u,v ∈ A^perp`,
so `u^v ∈ A ^ A^perp`. Conversely `u^v ∈ A ^ A^perp` forces
`pi = <u,v> = <a,w>` with `B(a,w)=0`, hence `A ⊂ pi`.

**Isometry to the board model.** On `H` the Klein form restricts to
`q = -c01^2 - c02*c13 + c03*c12`. The projective map

```
T(c01,c02,c03,c12,c13) = (c02, c13, c03, -c12, c01)
```

satisfies `Q(T(y)) = -q(y)` identically (verified exhaustively on all
`5^5 = 3125` vectors of `H`), so `T` is an isomorphism `(H, K cap H) -> (Q=0)`.
Composing `T` with the two maps above gives the explicit incidence-preserving
bijections

```
W-points (156) <-> Q-lines (156),      W-lines (156) <-> Q-points (156).
```

The duality maps points to **lines**, so it is a duality, not an isomorphism of
point-line geometries (indeed for odd `q`, `W(3,q)` and `Q(4,q)` are not
isomorphic).

**Concrete example:** the W-point `0` (`<e3>`) maps to the Q-line

```
{ (0,0,1,0,0) } ∪ { (0,1,t,0,0) : t in F_5 }  =  board point indices [1,6,11,16,21,26].
```

## 3. The 2-ovoid and its translation

`research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json`
contains 52 point indices in the natural lexicographic canonical ordering used
above. Re-verified independently: every one of the 156 W-lines meets the set in
**exactly 2** points (`{2: 156}`), so it is a genuine 2-ovoid
(`m = 2`, `|S| = m*(st+1) = 2*26 = 52`).

Translating the 52 W-points through the duality gives **52 distinct lines of
Q(4,5)** (`translated_lines` in `result.json`; the corresponding line indices
are in `translated_line_indices`, the source points in `w_source_points`).

## 4. The translated object is a 2-cover

For all 156 points of the board-model `Q(4,5)`:

```
point cover histogram = { 2 : 156 }
```

i.e. **every Q-point lies on exactly 2 of the 52 chosen lines**, and every
chosen line is a genuine totally singular line (its 6 declared points are
exactly the projective line, all 25 linear combinations isotropic). The
translation is injective, so 52 distinct lines.

Complement cross-check: `Q(4,5)` has 6 lines through each point, so the other
104 lines must form a **4-cover**; this is verified (`{4: 156}`), mirroring the
complement 4-ovoid of the 2-ovoid in `W(3,5)`.

## 5. Structure of the 52 translated lines

* **Concurrency:** point-cover histogram `{2: 156}` means **no three chosen
  lines are concurrent**; each of the 156 Q-points lies on exactly one *pair*
  of chosen lines. The number of chosen lines through a Q-point is `2` at every
  point, so concurrency values `0`, `1` and `>=3` never occur.
* **Pairwise intersections:** among the `C(52,2) = 1326` pairs,
  **156 meet in one point** and **1170 are skew**; no two are identical. The
  intersection-size distribution is `{0: 1170, 1: 156}`.
* Each line has 6 points, each point is on exactly one other chosen line, so
  **each chosen line meets exactly 6 of the other 51 and is skew to 45**.
* **Meet graph** (vertices = the 52 lines, edge = the two lines meet):
  6-regular, 156 edges, **0 triangles**, **1 connected component** on all 52
  vertices, not bipartite. This graph is exactly the collinearity graph induced
  on the 52-point 2-ovoid of `W(3,5)` (`L_p` meets `L_q` iff `p,q` are collinear
  in `W`), matching the independent earlier computation
  (`independent_verify/result.json`: 52 vertices, 156 edges, 6-regular,
  0 triangles, connected, not bipartite).
* The 156 meeting pairs are in bijection with the 156 Q-points (each point
  hosts exactly one pair), so the "intersection points" of the 52 lines are all
  of `Q(4,5)`.

## 6. Files

| file | content |
|---|---|
| `dual_translate.py` | builds both geometries, constructs the duality, verifies it, translates the ovoid, verifies the 2-cover and the structure, writes `result.json` |
| `verify_result.py` | independent read-back audit: rebuilds `Q(4,5)` only, re-checks every declared line, the 2-cover, the pairwise statistics and the 4-cover complement |
| `result.json` | machine-readable result (all requested keys + checks) |

## 7. Notes / honesty of the claims

* All statements above are **finite computations** with assertions, not proofs;
  the only non-computational ingredients are the standard Klein-correspondence
  identification and the algebraic identity `Q(T(y)) = -q(y)`, which was checked
  exhaustively on `H` rather than symbolically.
* The duality used is the classical one; the point of this experiment is the
  explicit, auditable instantiation and the independent verification of the
  translated 2-cover, including its intersection statistics.
* Non-isomorphism caveat: the map sends W-points to Q-lines, so it cannot be an
  isomorphism of point-line geometries; it is an incidence-preserving duality
  (equivalently, an isomorphism `W(3,5) -> dual Q(4,5)`).
