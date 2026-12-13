# Theorem Q24 (computed): cap 24m witness census, stabilization threshold M24 = 157, and the complete boundary decomposition

Kit date: 2026-12-13 22:40Z session (fast lane, s0 parabola moment curve).
Extends the cap-20m census (K2288 / K2290) to cap = 24m: the top open
resume item of the 2035z session ("does the witness-space == stable-set
equality survive a larger cap, and what is the cap-24m threshold?").

## Setting

Identical to Theorem Q20: d = 2m, W = [0..m-1] u [m+1..4m] (relative
coords, 4m stones, single hole at m), unit exchange = block bottom
x -> x-1 paired with block top y -> y+1 (sum-preserving), states kept
while cumulative inc = norm(X) - norm(W) <= cap = 24m.

## Result 1: class-completeness algebra at c <= 24 (proved)

General column class (nL L-columns, nH in {0,1} H-columns, nR
R-columns; H+H is invalid by the add-stone collision at m, R+R
without H by the sum sign). Writing P = sum over L columns of
(a+f) and S = sum over R columns of (e+g):

  sum preservation:  nH * b = P - S
  inc coefficient:   c = 2 * (nH * b + 4 * S)
    nH = 1:  c = 2 * (P + 3S)
    nH = 0:  P = S and c = 8 * S

Consequences (all proved, elementary):
- pure-L classes are EMPTY (P = 0 impossible, each a+f >= 1);
- L^k R with k >= 2, or >= 2 R columns without H: c = 8S >= 32;
- H+L^4: min P = 16 -> c >= 32; H+R^3: min S = 9 -> c >= 54;
- L^k H R^2 with k >= 1: c = 2(P+3S) >= 2(1+12) = 26;
- the NINE classes with c <= 24 witnesses are the seven cap-20m
  classes plus:
    H+L+L+L+R: min P = 9 forces P = 9, e = 0, g = 1 ->
      the SINGLE witness a=(0,1,2), f=(1,2,3), b=8, form 24m-54;
    H+R+R: c = 6S with min S = 4 forces S = 4 ->
      the SINGLE witness e=(0,1), g=(1,2), b=-4, form 24m-12.
- parity: every column witness has even c (slope-multiset
  preservation) and even d (sum preservation forces the signed
  parameter sum to 0 mod 2 in each class) - no witness is
  parity-obstructed, consistent with K2289.

Boxes for c <= 24 (K2290 lemma-3 analog at cap 24m; lemmas 1, 2, 4
of K2290 are cap-free and carry over verbatim, lemma 3 re-derived):
H+L b <= 12; H+R b in {-1..-4}; L+R a+f <= 3; H+L+R b in [-4..8],
a+f <= 9; H+L+L sum <= 12; H+L+L+R sum+3(e+g) <= 12; H+L+L+L
sum <= 12; the two singleton classes as above. Enumerated boxes are
generous supersets; the c in [2..24] (c = 24 -> d <= 0) form filter
and validity at m = 1000 are applied after construction (validity
is m-independent for m >= 26, box params <= 12).

## Result 2: the census (computed)

`q24_census.py`: **442 valid witnesses, 302 distinct affine inc
forms** (all even c, d; c <= 24; c = 24 only with d <= 0).
Per class: H+L 78 / H+R 10 / L+R 8 / H+L+R 86 / H+L+L 175 /
H+L+L+R 65 / H+L+L+L 18 / H+L+L+L+R 1 / H+R+R 1.
The 159 cap-20m stable forms are a subset (box containment OK);
143 forms are new vs the cap-20m census (20m+4 .. 20m+16,
22m-220 .. 22m+20, 24m-264 .. 24m+0).

**All 442 witness STATES are reachable at EVERY m in [26..220]**
(exact state-level membership in the cap-24m BFS seen set; zero
missing witnesses anywhere in the scan) - no overhang at all.
Value coverage: every reachable inc value is a witness value form
for m >= 150 (sampled m in {58,100,111,150,200,400,800}); below
that, boundary values appear (15 at m=58, 6 at m=100, 2 at m=111).
m = 58 gives 558 states, confirming the known count.

## Result 3: stabilization threshold M24 = 157 (computed)

`q24_threshold.py` scans ALL m in [26..220]:
**for every m in [157..220] the reachable set is EXACTLY
{442 witness states} + {identity}** (443 states, 303 values;
the 302 forms are distinct at these m plus the identity value 0).
M24 = 157 is the smallest such M on the scan; extras occur exactly
on [26..156] (131 m-values, 14,873 extra-state instances),
monotonically decreasing from 830 (m=26) to 1 (m=156).
Below m=26 the comparison is not well-posed (witness validity is
m-dependent there).

## Result 4: boundary decomposition (computed, complete)

`q24_boundary.py` decomposes every extra state by matching the
slope multiset of removed vs added stones (add stones pin their
columns: -f < 0 -> L, m -> H, > 4m -> R; removed stones in
[0..m-1] are L or H, in [m+1..4m] are H or R):

- **all 14,873 extra states decompose as column witnesses with
  c > 24; ZERO states outside the column framework** - the
  3-column framework is complete for the cap-24m reachable set at
  state level over the whole scan;
- boundary states are exactly c > 24 witnesses whose affine value
  form dips under the cap below a crossing point m* = -d/(c-24)
  (same mechanism as the cap-20m boundary, e.g. B119 = 22m-220);
- canonical (min-c) inventory: 601 distinct inc forms; the top
  family is 26m-312 (H+L b=13): present at EVERY m in [26..156],
  crossing m* = 156.0 - the threshold determinant;
- class histogram (canonical): H+L 1698 / H+L+R 337 / H+L+L 9203 /
  H+L+L+R 466 / H+L+L+L 3135 / H+L+L+L+R 20 / H+L+L+L+L 14
  (the last two classes exist only in the boundary, c > 24);
- **decomposition ambiguity is 100%**: every boundary state has
  more than one parameter decomposition (e.g. H+L rem stones
  p < q give c1 = 2(m-q) and c2 = 2(m-p)); the class is still
  pinned by the add stones, and the canonical decomposition is
  the min-c one.

## Result 5: the H+L boundary lemma (proved)

An H+L state with rem stones p < q in [0..m-1] (b > 0 case; b < 0
gives c < 0, outside the framework) has inc = 2(m-p)(m-q) and
f = m-p-q >= 1, and is a boundary state iff q <= m-13. Then with
u = m-p, v = m-q: uv <= 12m (value <= cap), u+v >= m+1 (f >= 1),
v >= 13, so uv >= v(m+1-v) >= 13(m-12) <= 12m, i.e. **m <= 156**.
No H+L boundary state has value <= cap for m >= 157.
Machine-verified (`q24_hl_lemma.py`, all m in [26..220]): the last
H+L boundary state is at m = 156; every H+L state with value <=
cap is reachable at every m (the H+L boundary inventory is
complete); at m >= 157 the 78 H+L states with value <= cap are
exactly the 78 stable H+L box witnesses. The stable H+L box is
complete: b = m-q <= 12 and f = b-a <= 12 force a <= 11.

## Result 6: no unreachable-witness counterexample (computed)

High-c witnesses at large m can be simultaneously c <= 24 stable
witnesses (decomposition ambiguity): the probe family
H+L+L(a=(1,S-4), f=(1,2), b=S) at m=220, S in [212..220], has forms
424m-88204 .. 440m-95052 with values <= cap, and all 8 valid
states are REACHABLE - each is also the stable witness
a=(1,220-S), f=(1,2), b=224-S with c = 2(224-S) <= 24.
On the whole scan, no valid column-witness state with value <= cap
was found unreachable (the c <= 24 box: all 442 reachable; the
boundary probes: all reachable). The equality
{column witnesses with value <= cap} == reachable
therefore holds on the scan for m >= 26 up to the enumerated
probes; a full converse enumeration at each m is future work.

## Method

- BFS engine: `q20_extract.bfs` (verbatim dependency, sha256 ==
  the published q20 kit pin, see MANIFEST-sha256).
- `q24_census.py` S1b reads `q20-patterns.json` (from the q20 kit,
  sha256 1900c3ea318ee35998e1620e86870333ff06d9b25235aeea96eb3acb5a4fe58f)
  for the S20 containment check; scripts were run with cwd = the
  scripts workspace containing that file (and write their JSONs to
  cwd; the published JSONs live in output/).
- All four scripts run twice, byte-identical (cmp); the census and
  threshold scripts were additionally run a third time during
  development with identical output.

## Files

- scripts/q24_census.py      - 9-class box census (442 witnesses,
                               302 forms, reachability + coverage)
- scripts/q24_threshold.py  - full scan m in [26..220], M24 = 157
- scripts/q24_boundary.py    - boundary decomposition (14,873/14,873
                               as c>24 witnesses, canonical
                               families, ambiguity, m=220 probe)
- scripts/q24_hl_lemma.py    - H+L boundary lemma machine check
- scripts/q20_extract.py     - verbatim dependency (block BFS)
- output/q24-run{1,2}.log, q24-threshold-run{1,2}.log,
  q24-boundary-run{1,2}.log, q24-hl-lemma-run{1,2}.log - all runs
  twice, byte-identical
- output/q24_census.json     - per-class census + per-m results
- output/q24-threshold.json  - M24 + per-m counts (states, values,
  extras, missing)
- output/q24-boundary.json   - canonical family inventory (601
  forms with m-ranges, classes, crossings) + ambiguity + probe
- output/q24-hl-lemma.json   - per-m H+L state counts, boundary
  last m = 156, zero violations

## Epistemic status

- Proved (elementary, universal): the class-completeness algebra
  and exclusions (Result 1), witness parity (even c, d), the H+L
  boundary lemma (Result 5, m <= 156).
- Computed (finite, machine-verified per m on the scan [26..220]):
  the 442-witness census and its all-reachable property, M24 = 157
  and the m >= 157 equality reachable == witnesses + identity,
  the boundary decomposition (14,873/14,873), the 601-form
  canonical inventory, the 100% ambiguity observation.
- No universal claim for m > 220: a Theorem Q24 via the symbolic
  critical-value method (schema extraction + symbolic closure +
  exit root bounds) is the natural next step; the H+L lemma shows
  the threshold-157 mechanism is an affine crossing phenomenon, so
  the critical-value method should reproduce M24 = 157 exactly.
- 11x11 empty board remains UNKNOWN; verdicts not consumed; the
  n11 lane is untouched; check.py/build.py not run (no repo
  checkout, fast-lane convention).
