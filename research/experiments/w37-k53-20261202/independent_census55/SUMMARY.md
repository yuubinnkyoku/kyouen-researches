# Census of the 55-point double-pencil blocking sets of W(3,7)

**Scope.** `W(3,7) = GQ(7,7)` (symplectic polar space): 400 points / 400 lines, 8 points per
line, 8 lines per point, 56 collinear partners per point, 11200 collinear pairs. Input board:
`research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt` (first line `400 400`,
then 400 lines of 8 point ids). The board is rebuilt from scratch by a verbatim copy of the
field logic of that directory's `build_w37.py` (`points = sorted canonical reps of 1-dim
subspaces of F_7^4`, `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2 mod 7`, lines = spans of collinear
pairs, lines sorted) and matches the file **literally** (`board_txt_matches_rebuild: true`),
so board ids = coordinates ids and the coordinate checks below need no isomorphism search.
Nothing outside this directory is written; nothing is committed.

The construction is the q=7 instance of the double-pencil theorem (K1483, K1512). For
collinear `x != y` with `L = xy`, `D = perp(x) u perp(y)`, `U = perp(x)\L`, `W = perp(y)\L`:

```
S(T) = (L \ {x,y}) u (U_{t in T} U_t) u (U_{t not in T} W_t),   1 <= |T| <= 6,
```

126 = `2^7 - 2` sets of `q^2 + q - 1 = 55` points per pair.

## 1. Structural verification (`structure_check.py` → `structure_check.json`)

Board: `B(p,q) = 0` iff `p ~ q` for all 400·399/2 pairs (`0` mismatches), `|perp(x)| = 57` for
every point, 56-regular collinearity graph, `board.txt` equals the rebuild.

Verified for **all 11200 collinear pairs** (no sampling):

| claim | result |
|---|---|
| `perp(x) ^ perp(y) = L` | true for 11200/11200, `|.| = 8` |
| `|D| = |perp(x) u perp(y)|` | `{106}` only (= `2q^2+q+1`) |
| `U = perp(x)\L`, `W = perp(y)\L` | `|U| = |W| = 49` everywhere |
| `U`-`W` collinearity graph | 7 components per pair, all of type (7,7), 49 edges each, 7-regular on both sides ⟹ 7 disjoint `K_{7,7}` |
| the parts are the plane lines through the apex minus the apex | **two independent checks, both clean** |

The plane-line claim (the one geometric ingredient imported from the theorem) was checked twice:

* **(a) combinatorially, for all 11200 pairs.** For `y ~! u`, `perp(y) ^ perp(u)` is the polar
  2-space `span(y,u)^perp`, an 8-point cap (a non-isotropic line of PG(3,7)); taking any two of
  its points `w1,w2` gives `perp(w1) ^ perp(w2) = span(w1,w2)^perp = span(y,u)`. For every
  component `(U_t, W_t)` and `u in U_t` this returns exactly `U_t u {y}` (and symmetrically
  `W_t u {x}` from `W`): `0` failures in `11200 · 14` tests. Since a plane line through `y`
  other than `L` meets `U` in 7 points, the `U_t` *are* the plane lines of `perp(x)` through
  `y` minus `y`.
* **(b) with explicit F_7 coordinates**, for 3 pairs: `perp(x)` row-reduces to a 3-dim space
  whose 57 projective lines (zero sets of the 57 projective functionals) have 8 points each;
  exactly 8 of them are board lines (the ones through `x`); the 7 lines through `y` other than
  `L` are exactly the `U_t u {y}`.

Also verified: `L \ {x,y}` is forced (every board line `M != L` through `z in L\{x,y}` meets
`D` only in `z`, `7` such lines per `z`), and for 3 sample pairs all 126 sets have 55 points
and meet all 400 lines.

The construction is invariant under swapping `x` and `y` (`S_{y,x}(T) = S_{x,y}(T^c)`
componentwise, so the two ordered pairs give the *same* 126-set family; checked exactly for a
sample pair). The census therefore uses unordered pairs: `11200 = 400·56/2`.

## 2. Exact census (`census55.py` → `census55.json`)

All `11200 · 126 = 1,411,200` sets were built as 400-bit masks, checked for size, and
deduplicated globally; every distinct set was intersected with all 400 line masks:

```
triples built                                    1,411,200
bad sizes (|S| != 55)                                    0
per-pair family has 126 pairwise distinct sets    11200/11200
DISTINCT 55-point blocking sets of this type     1,274,000
sets meeting all 400 lines                       1,274,000   (non-blocking: 0)
```

* multiplicities (number of `(x,y,T)` giving the same set): `{1: 1,254,400, 8: 19,600}`;
  the number of distinct producing pairs per set is the same `{1: 1,254,400, 8: 19,600}`;
* `1,254,400·1 + 19,600·8 = 1,411,200` — the identity `sum of multiplicities = 11200·126`
  holds exactly (`identity_sum_mult_equals_11200x126: true`);
* no multiplicity 2..7 or > 8 occurs.

### Line histograms: exactly three classes

`E` = number of collinear pairs inside `S` = `sum_k C(k,2) h(k)`; `sum_k k·h(k) = 55·8 = 440`
and `sum_k h(k) = 400` hold for every class.

| class | #distinct sets | line histogram | `E` | multiplicity | per pair |
|---|---|---|---|---|---|
| A | 784,000 | `{1:385, 3:7, 4:7, 6:1}` | 78 | 1 | 70 |
| B | 470,400 | `{1:385, 2:7, 5:7, 6:1}` | 92 | 1 | 42 |
| C | 19,600 | `{1:392, 6:8}` | 120 | 8 | 14 |

`784,000 + 470,400 + 19,600 = 1,274,000`; `11200·70 = 784,000`, `11200·42 = 470,400`,
`11200·14/8 = 19,600`. Every set of class A/B arises from exactly one `(x,y,T)`; every class-C
set from exactly 8.

Class A is the **known 55-set profile** `{1:385,3:7,4:7,6:1}` (the `q^2+q-1` double-pencil
witness used for `tau(W(3,7)) <= 55`); it is the dominant class (61.5%). Class B has the same
multiplicity-1 status with the 7 lines of size 3 replaced by 7 lines of sizes 2 and 5. Class C
is the q=7 analogue of the q=5 "class B" star family (multiplicity `q+1 = 8`, one repeated
family, `400·49` sets).

## 3. The analogue of the q=5 numbers

| quantity | q=5 (W(3,5)) | q=7 (W(3,7)) |
|---|---|---|
| points / lines / points per line | 156 / 156 / 6 | 400 / 400 / 8 |
| collinear pairs | 2,340 | 11,200 |
| `T` per pair (`2^q - 2`) | 30 | 126 |
| triples `(x,y,T)` | 70,200 | 1,411,200 |
| **distinct sets** | **50,700** | **1,274,000** |
| multiplicities | `{1: 46,800, 6: 3,900}` | `{1: 1,254,400, 8: 19,600}` |
| `sum of multiplicities` | 70,200 ✓ | 1,411,200 ✓ |
| line-histogram classes | 2 | 3 |
| repeated family | `{1:150,4:6}`, `156·25 = 3,900` | `{1:392,6:8}`, `400·49 = 19,600` |
| share of repeated sets | 7.7 % | 1.5 % |

q=5 reference (this repo): `research/experiments/w35-tau28-20261202/independent_pencil_census/`
(50,700 distinct from 70,200 triples, multiplicities 1 and 6, classes
`{1:145,2:5,3:5,4:1}` = 46,800 and `{1:150,4:6}` = 3,900). At q=7 the multiplicity-1 family
splits into two profiles, and the repeated family has multiplicity `q+1` and size `q^2` per
point, exactly as at q=5.

## 4. Structure of the multiplicity-8 class (`class_c_analysis.py` → `class_c.json`)

Verified for **all 19,600** class-C sets (all checks 0 failures):

* the 8 lines meeting `S` in 6 points are **concurrent** in a point `p`, `p ∉ S`, and they are
  exactly the 8 board lines through `p`; their union is `perp(p)`; `|S ^ perp(p)| = 48 = 8·6`
  and the remaining `55 - 48 = 7` points of `S` lie outside `perp(p)`;
* on each heavy line `L_i` the single point `y_i` of `L_i \ (S u {p})` (the uncovered one) gives
  a producing pair `(p, y_i)`, and **all 8 of them produce `S`** (`156,800` verified pairs, 0
  failures). Since the census says every class-C set has exactly 8 distinct producing pairs,
  the producing pairs are exactly this star — the q=7 analogue of the q=5 class-B star;
* each of the 400 points is the apex of exactly `49 = q^2` class-C sets.

## 5. Files

| file | content |
|---|---|
| `w37_model.py` | board read + verbatim F_7 rebuild + collinearity/perp/line-mask model, component decomposition, coordinate plane lines, coordinate-free polar-line identity, `S(T)` builder |
| `structure_check.py` / `structure_check.json` | all-11200-pair structure table, the two plane-line checks, forced points, sample-pair 126-set check, orientation symmetry |
| `census55.py` / `census55.json` | the 1,411,200-set census, dedup, multiplicity and line-histogram distributions, examples, SHA-256 |
| `class_c_analysis.py` / `class_c.json` | the star structure of the multiplicity-8 class |
| `SUMMARY.md` | this file |

Reproduce (from the repo root, single machine; `census55.py` uses 4 worker processes):

```sh
python research/experiments/w37-k53-20261202/independent_census55/structure_check.py   # ~35 s
python research/experiments/w37-k53-20261202/independent_census55/census55.py          # ~3.5 min
python research/experiments/w37-k53-20261202/independent_census55/class_c_analysis.py  # ~1 min
```

`census55.json` stores counts, the multiplicity histogram, the class table, 3 examples (point
lists + producing records + masks) and

```
sha256(sorted distinct masks, each 50 bytes big-endian) =
7c348b6f28c99b58880fee5de466205c6798d29b36cfdae3e77372225c437dbe
```

(No raw list of the 1,274,000 sets is stored.)

## 6. What is computed, used, and NOT claimed

* **Computed (exhaustive, exact):** the structure table of §1 over all 11200 pairs, all
  1,411,200 constructed sets (size and full 400-line blocking check on every distinct set),
  the dedup and both distributions, and the class-C star invariants.
* **Used, not re-derived:** the double-pencil theorem (K1483) — minimum blocking sets inside
  `D = perp(x) u perp(y)` are exactly the `S(T)`, size `q^2+q-1`, `2^q-2` per pair. Both
  ingredients were checked numerically (the 7 disjoint `K_{7,7}` with the polar matching; the
  `q-1` points of `L\{x,y}` forced by private lines; the parts are plane-lines-minus-apex).
* **NOT claimed — the honest boundary:** this census covers **only** the 55-point blocking sets
  of *double-pencil type*, i.e. those lying in some `perp(x) u perp(y)` and equal to one of its
  `S(T)`. It says nothing about 55-point blocking sets of any other type; we do not know
  whether such sets exist. (For q=3 and q=5 the analogous census was later matched by an
  independent all-sets enumeration, but no such enumeration exists for q=7.) The value of
  `tau(W(3,7))` is untouched: this only re-confirms the upper bound 55 with 1,274,000 witnesses
  and the `{1:385,3:7,4:7,6:1}` shape of the known witness.
