# All 29-point blocking sets of W(3,5) are double pencils: the exact total is 50,700

**Answer to the closing question for q = 5: YES.** Every 29-point blocking set of
`W(3,5) = GQ(5,5)` is of double-pencil form `perp(x) u perp(y)` with `x ~ y`, and the
exact total number of distinct 29-point blocking sets is

```
   50,700  =  46,800 (class A)  +  3,900 (class B)
```

matching the double-pencil census (`w35-tau28-20261202/independent_pencil_census`) exactly,
with no extra sets. This is an exhaustive computation over all 620,620 point triples
(reduced to **76** triple orbits), not a sample.

Board: `research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt`
(156 points / 156 lines, 6 per line, 6 per point); point ids agree with the algebraic
rebuild from `B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2 mod 5` (checked: every board line is a
totally isotropic 2-space, 0 violations).

## 1. The decomposition (exact, no assumption)

Fix the greedy spread of 26 pairwise disjoint lines
`0 7 14 21 28 35 58 62 66 75 79 83 87 91 100 104 108 112 116 125 129 133 137 141 150 154`
(classes `0..25`). Any blocking set `C` meets every spread line, so with
`a_c = |C cap class c|`: `a_c >= 1`, `sum_c (a_c - 1) = |C| - 26 = 3`. Hence

```
   C = T u E,   E a 3-subset,   T a transversal (one point per class),   T cap E = {}
```

and conversely `T u E` blocks iff `T` meets every non-spread line that `E` misses (the
spread lines are met by `T` automatically). `E` is never on a required line, so the six
candidate classes of a required line are always all available (`cnt` starts at 6).

**Multiplicities.** For a 29-set `C` the number of decompositions
`mult(C) = #{E subset C : |E| = 3, C \ E a transversal}` is a function of the class pattern
of `C`: it is `8`, `6` or `4` for the patterns `(2,2,2,1..1)`, `(3,2,1..1)`, `(4,1..1)`.
In particular `4 <= mult(C) <= 8` for every 29-set, and the three patterns exhaust the
possibilities. (Verified by brute force on every set produced below.)

## 2. Orbit reduction of the triple space (exhaustive)

`orbits.c` rediscovers a subgroup of the spread stabiliser: symplectic transvections
`tau_v(x) = x + B(x,v) v`, random words of length 14, kept iff they permute the 26 spread
lines among themselves (hit rate ~1/245; **40** generators collected). The orbits of
unordered point triples under the generated subgroup are computed by BFS over all
`C(156,3) = 620,620` triples:

```
   orbits: 76,  sizes sum to 620,620  (every triple in exactly one orbit)
```

Self-tests in `orbits.c`: board collinearity 0 violations; line-lookup table returns the
line index for all 156 lines and `-1` for non-lines; identity fixes 26/26 spread lines.
Because the acting group is a *subgroup* of the spread stabiliser, this partition can only
be finer than the full stabiliser's, so the reduction is sound (finer = safe).

(The sibling run reports 86 orbits; 86 vs 76 is consistent — a subgroup sees at least as
many orbits. My 76 comes from 40 generators; fewer generators ⇒ more orbits.)

## 3. Complete DFS per orbit representative

`w35_triple.c`: MRV-on-lines DFS assigning classes through the required lines, with
per-line live-class counters; a required line whose counter reaches 0 while unsatisfied is
a dead end. Counting uses the exact shortcut *once every required line is satisfied the
remaining classes are free*, so the leaf contributes `prod (6 - |E cap class c|)`.
Enumeration expands those completions and writes the 29 point ids; a set is counted several
times by different branches (a line may be met by 2+ points of `T`), so all totals below use
**deduplicated** sets.

All 76 representatives were solved (9 nonzero). `nreq = 115` for every one of them
(`|E|` covers exactly 15 non-spread lines), i.e. the tight incidence budget
`sum_R (n_l - 1) + sum_D n_l = 15` is the same in every orbit.

| representative | orbit size | raw DFS count | distinct sets `|Omega(rep)|` | class |
|---|---|---|---|---|
| {0,1,7}  | 7800 | 11  | 6  | A, mult 6 |
| {0,1,8}  | 3900 | 9   | 6  | A, mult 6 |
| {0,1,9}  | 7800 | 6   | 6  | A, mult 6 |
| {0,1,10} | 7800 | 10  | 6  | A, mult 6 |
| {0,6,36} | 7800 | 8   | 6  | A, mult 6 |
| {0,6,46} | 3900 | 6   | 6  | A, mult 6 |
| {0,6,7}  | 312  | 206 | 90 | A(60) + B(30), all mult 4 |
| {0,6,8}  | 52   | 296 | 90 | A(60) + B(30), all mult 4 |
| {0,6,9}  | 156  | 323 | 90 | A(60) + B(30), all mult 4 |

the other 67 orbits have `|Omega(rep)| = 0` (they cover 581,100 triples). Nonzero triples
therefore number `4*7800 + 2*3900 + 312 + 156 + 52 = 39,520`.

## 4. The exact total

```
S := sum over all 620,620 triples E of |Omega(E)|  =  sum over orbits |O| * |Omega(rep_O)|
   =  280,800
```

and by construction `S = sum over all 29-blocking sets C of mult(C)`. Splitting by
multiplicity class:

```
   pairs with mult 6 :  234,000  ->  234,000/6 = 39,000 sets
   pairs with mult 4 :   46,800  ->   46,800/4 = 11,700 sets
   pairs with mult 8 :        0
   ------------------------------------------------------------------
   total distinct 29-point blocking sets        50,700
```

Independent cross-check by line-histogram class (all sets produced were verified directly
against all 156 line masks; all have size 29 and block):

| class | line histogram | `E` = collinear pairs inside | containing pencils | #sets |
|---|---|---|---|---|
| A | `{1:145, 2:5, 3:5, 4:1}` | 26 | 1 | 46,800 = 39,000 (mult 6) + 7,800 (mult 4) |
| B | `{1:150, 4:6}` | 36 | 6 | 3,900 |
| | | | **total** | **50,700** |

Both totals reproduce the independent double-pencil census exactly (`46,800 / 3,900`), which
it obtained from a completely different direction (2340 collinear pairs x 30 vertex covers).
**No set outside the 50,700 was found: zero counterexamples.**

Since every 29-set has `mult >= 4`, an extra set would add at least 4 to `S`; `S` is
completely accounted for by the 50,700 double pencils, so there is no room for one:

> **The 29-point blocking sets of W(3,5) are exactly the 50,700 double pencils.**

## 4b. Completion status, and why `S = 280,800` is the right prediction (not 296,400)

**Completion: all 76 of 76 orbit representatives are solved and inserted in the sum; no orbit
remains.** (`final_tally.py` prints `orbits: 76 counted: 76 missing: 0`; the three
still-running shards finished, giving 19/19 lines in each of `shard0..3.txt`.)

An earlier provisional note of mine predicted `S = 46,800*6 + 3,900*4 = 296,400` and then
reported a "missing 15,600 = 3,900*4". **That prediction was wrong and nothing is missing.**
The error: it assumed every class-A set has triple-multiplicity 6. In fact class A splits:

```
   mult-6 class-A sets : 39,000   (39,000 triples x 6 sets, all with class pattern (3,2,1..1))
   mult-4 class-A sets :  7,800   ( 520 triples x 60 sets, class pattern (4,1..1) but still
                                    line histogram {1:145,2:5,3:5,4:1}, 26 collinear pairs, 1 pencil)
   mult-4 class-B sets :  3,900   ( 520 triples x 30 sets, histogram {1:150,4:6}, 6 pencils)
   ------------------------------------------------------------------------------------------
   39,000 + 7,800 = 46,800 = class A  ;  3,900 = class B   (both = the pencil census)
```

Direct evidence for the class-B presence (not absence): the class-B sets are produced, in
quantity, by the small orbits — a class-B set in `enum_0_6_9` is
`{0,6,7,9,36,...,145}` with class pattern `(4,1,...,1)` and its **four** decompositions are
`(0,6,7), (0,6,9), (0,7,9), (6,7,9)` (the four triples of one 4-point class), so
`mult = 4`. Thirty of the ninety sets of each small orbit are class B, and
`520 * 30 = 15,600 = 3,900 * 4` — exactly the class-B total. Hence the correct
double-pencil prediction is `39,000*6 + 11,700*4 = 280,800`, which is what was obtained.

`S` is therefore fully explained, the enumeration is **complete over the whole triple space**,
and the conclusion `50,700` stands.

## 5. Files

| file | content |
|---|---|
| `w35_triple.c` | triple DFS: `count` (exact leaf-product count), `sweep`, `enum3` (full enumeration) |
| `orbits.c` | spread-stabiliser subgroup (40 generators) + all 76 triple orbits |
| `triple_orbits.txt` | 76 orbits: `size a b c` (representatives) |
| `reps.txt` | the 76 representatives |
| `orbit_counts_partial.json` | per-rep `nreq`, nodes, raw count, orbit size (all 76) |
| `final_tally.py` / `final_tally.json` | dedup, blocking/histogram/pencil/mult check per rep, `S` |
| `analyze_sets.py` | per-set verification: size, blocking, line histogram, `E`, containing pencils |
| `close.py` | `234000/6 + 46800/4 = 50,700` and the class split |
| `mult.py`, `dec.py` | multiplicity / decomposition checks (class patterns, 4 decompositions of a class-B set) |
| `tally.py`, `nz.py`, `rekey.py` | sweep tallies |
| `dbg.py`, `probe.py`, `rate.py` | scratch checks (board rebuild, transvection sanity) |
| `t3.c` | standalone line-lookup self-test |
| `SUMMARY.md` | this file |

Reproduce (repo root):

```sh
cd research/experiments/tau-q7-and-w35-census-20261202/independent_w35_all29
gcc -O3 -march=native -o w35_triple.exe w35_triple.c
gcc -O3 -march=native -o orbits.exe orbits.c
./orbits.exe 400000 40 triple_orbits.txt          # 76 orbits, ~2 s
# 76 DFS counts (~8-30 s each), then for the 9 nonzero reps:
./w35_triple.exe enum3 <board> 0 6 9 enum_0_6_9.dat
python final_tally.py
```

Total machine time ~50 min wall clock on 4 concurrent processes (76 reps x ~1e7 DFS nodes).

## 6. What is proved vs computed

* **Computed exhaustively:** the 76-orbit partition of all 620,620 triples; the complete DFS
  for all 76 representatives; every produced set is a 29-point blocking set (direct 156-line
  check) and lies in a double pencil; `S = 280,800`; the class split `46,800 / 3,900`.
* **Combinatorial, used:** the spread decomposition `C = T u E` (§1) and the multiplicity
  bound `mult(C) in {4,6,8}`.
* **Relied on from the sibling census:** that all 50,700 double pencils are 29-point
  blocking sets (independently verified there), and its class counts, which my computation
  reproduces from the opposite direction.
* **Not claimed:** `tau(W(3,5)) = 29` itself (settled elsewhere); nothing here re-derives it.
