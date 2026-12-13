# Theorem Q20: universal closed form of the reachable state set at cap 20m (d=2m)

Kit date: 2026-12-13 20:35Z session (fast lane, s0 parabola moment curve).
Extends Theorem Q / Q' (K2284, cap 14m-70 -> S41 and cap 14m-14 -> S54) to
cap = 20m, closing the top open item of K2287 section 7 ("cap 20m reachable
state set closed form is still open").

## Claim (proved, universal)

Let d = 2m, W = [0..m-1] u [m+1..4m] (relative coords, 4m stones, single
hole at m), unit exchange = block bottom x -> x-1 paired with block top
y -> y+1 (sum-preserving), states kept while cumulative
inc = norm(X) - norm(W) <= cap = 20m (census semantics: inc <= 0 kept).

**For all m >= 111 (tight), the reachable state set is EXACTLY S20(m)**,
where S20(m) = { schema_eval(p, m) : p in the 207 affine patterns of
output/q20-patterns.json, evaluation valid, inc_p(m) <= 20m }.
207 patterns, 159 distinct affine value forms, all with c <= 20
(and c = 20 only with d <= 0).

The threshold 111 is tight: at m = 110 the boundary family B119
(inc = 22m - 220) is still reachable (22*110-220 = 2200 = cap exactly),
so the closure fails there.

## Method (critical-value method, Theorem Q machinery, K2284)

1. **Extraction** (`q20_extract.py`): lockstep BFS at (m0, m0+1) with
   m0 = 5000; canonical parent-tree paths give a bijection between the
   reachable sets; affine block-endpoint schemas and inc forms fitted
   from the pairs; the schema evaluations at m0+2 reproduce the m0+2
   reachable set EXACTLY (X3). Implementation cross-check X1: the block
   BFS reproduces the published census (d2m_deep_census) FULL state sets
   at m = 58 (233 states) and m = 100 (208 states) and identical value
   sets. Independence V1: re-extraction at m0 = 200 gives the identical
   207 schemas + inc forms.
2. **Crossings**: 56 distinct forms (+- shifts), 508 crossings,
   M_forms = 26: every form comparison is constant for m >= 26.
3. **Symbolic closure** at m_big = 26: all 3,723 pattern-exchange edges
   classify as invalid (790) / stay (1854, result schema == another
   pattern schema) / exit (1079, result inc form has c_r > 20, or
   c_r = 20 with d_r > 0), 0 fails. Exit root bounds collected
   (max bound 111).
4. **Tight threshold**: concrete closure scan passes down to m = 111
   and fails at m = 110; form closure re-verified at m_big = 111.
5. **Chains**: all 207 canonical parent chains verified symbolically
   step by step at m_big = 111 (207/207).
6. **Concrete**: BFS == S20(m) at m in {111, 112, 113, 10^4}.

## Boundary inventory (computed, finite complete, machine-verified)

For m in [33, 111) the reachable set is S20(m) plus boundary states.
`q20_boundary.py` fits them by per-pair canon lockstep and verifies the
FULL decomposition at every m:

- **127 affine boundary families** (output/q20-boundary.json), every inc
  form c*m+d with c in {22,...,36} (all even), each with an explicit
  presence interval [m_lo, m_hi] from affine validity + inc <= cap
  conditions. Longest-lived: B119 inc = 22m-220 on [23,110],
  B089 inc = 22m-198 on [22,99], B097 inc = 22m-180 on [21,90].
- **20 one-off residual states** (present at a single m only), listed
  explicitly in output/q20-verify-run1.log (m = 33: 14, m = 34: 2,
  m = 35: 1, m = 36: 2, m = 38: 1).
- Verification: for every m in [33, 111), observed extras == predicted
  family evaluations present at m, with 0 phantoms everywhere; the only
  residuals are the 20 listed one-offs (5 m values). Total extras over
  [33,111): 2022 states; 2002 covered by the 127 families.
- Consistency with the published VO5 census (K2287): nstates at m = 34 is
  334 = 207 stable + 127 extras; at m = 100 it is 208 = 207 + 1 (B119).

## Addendum (same session, 20:51Z): complete boundary decomposition on [13, 111)

`q20_smallm.py` extends the boundary inventory down to m = 13, closing the
last unexplained VO5b observation (K2287: value 422 at m = 22).

- **Family fitting over pairs (m, m+1) for m in [13, 110]** (same
  lockstep + canon machinery): **419 affine boundary families**. All 127
  families of the [33, 111) inventory are among them, with identical
  presence intervals; 292 additional families appear once fitting sees
  the small-m pairs. No family has c <= 20 (0 suspects), consistent with
  the theorem.
- **Full decomposition verified for EVERY m in [13, 111)**: observed
  extras == family evaluations present at m + listed one-offs,
  **0 phantoms everywhere**. One-off residuals: 671 states over 25 m
  values (m = 13..36 and 38), all listed explicitly with inc and blocks
  in output/q20-smallm-run1.log and q20-boundary-small.json.
  On [33, 111) the finer fit absorbs 13 of the former 20 one-offs
  (m = 33: 14 -> 1), leaving 7 (m = 33: 1, 34: 2, 35: 1, 36: 2, 38: 1).
- **Theorem consistency**: every one of the 419 presence intervals has
  m_hi <= 110 (exactly one family reaches 110), i.e. no boundary family
  survives into the proved region m >= 111. 8 families have m_lo < 13.
- **VO5b value 422 at m = 22 explained**: it is produced by family
  B183 (inc = 30m-238, present on [22,23]) and family B256 (inc =
  26m-150, present on [18,25]) of the new enumeration (tags in
  q20-boundary-small.json are independent of q20-boundary.json tags).
  The accompanying value 438 at m = 22 comes from B017/B295 (24m-90),
  B043 (26m-134), B087 (28m-178). Neither 422 nor 438 exists at m = 21
  (no family form evaluates there, no one-off carries them).
- **Value attribution on [13, 33)**: for every m, all reachable values
  outside the 159 stable forms are covered by family inc values or by
  one-off state values (still = [] for all 21 m values). Two values are
  one-off-only (no family produces them): 258 at m = 13, 358 at m = 18.
- Run twice, byte-identical (cmp); JSON output q20-boundary-small.json
  identical across runs (sha256 43591ee5...).

## Addendum 2 (same session, 21:05Z): Parity Lemma (proved, cap-free)

`q20_parity.py` machine-verifies the one-line parity lemma recorded as
K2289:

- **Lemma (proved, universal)**: one unit exchange moves a stone
  x -> x-1 and a stone y -> y+1, changing the norm (sum of squares) by
  (x-1)^2 - x^2 + (y+1)^2 - y^2 = 2(y-x)+2, which is even. inc
  telescopes along any exchange path, so inc(X) is even for EVERY
  state reachable at ANY cap (14m-70, 14m-14, 16m, 20m, 24m, ...).
- **Corollary**: every affine family form c*m+d fitted from a pair of
  consecutive m has c and d both even. This upgrades the recorded
  observations "c in {22..36} all even" (boundary families) and the
  all-even value spectra of K2284/K2287/K2288 from observed to proved.
- Machine verification (all PASS, run twice byte-identical):
  - C3 telescope: BFS cumulative inc == norm_of(X) - norm_of(W)
    (ground truth, recomputed from the stone multiset) on every
    reachable state at m in {13, 22, 33, 58, 100} (0 mismatches);
  - C2 edge parity: all 22,389 edges from reachable states have even
    ground-truth Delta inc (0 odd);
  - C1: 0 odd incs across 10 (m, cap) samples incl. cap 24m
    (m=58 cap 14m-70: 41 states, cap 14m-14: 54 states, matching
    S41/S54 of Theorem Q/Q');
  - C4: the published census (d2m_deep_census.census_states) returns
    only even values (m=100: 159 values = the 159 stable forms);
  - C5: all 207 stable patterns, 160 distinct forms, 419 boundary
    families have (c, d) even; all 671 one-off residuals have even inc.

## Addendum 3 (same session, 21:20Z): decomposition extended to ALL m in [1, 111)

`q20_smallm.py` now takes MLO as argv[1] (default 13 = the published
addendum run above; the addendum logs reproduce with no argument).
`q20_smallm.py 1` fits over ALL pairs (m, m+1), m in [1, 110]:

- **426 affine boundary families** (the 419 above plus 7 more from the
  small-m pairs; pair (1,2) adds none beyond pair (2,3)). c distribution:
  22:73, 24:88, 26:91, 28:88, 30:60, 32:21, 34:4, 36:1 (all even,
  K2289). 0 families with c <= 20.
- **Full decomposition verified for EVERY m in [1, 111)**: 0 phantoms
  everywhere; 833 one-off residual states over 37 m values (m = 1..36
  and 38), all listed with inc and blocks in output/q20-smallm2-run1.log
  and q20-boundary-small2.json. m = 1: reachable = 7 states, S20 = 3,
  extras = 4 (incs 10, 12, 14, 20 - all even).
- **S20-reachability corollary (computed, all m in [1, 111))**:
  S20(m) is a subset of the reachable set at EVERY m in [1, 111)
  (asserted per m by the script). Combined with the theorem
  (equality for m >= 111): **S20(m) is a subset of reachable(m) for
  ALL m >= 1** - the 207-pattern set never over-claims reachability
  at any m.
- Value attribution on [1, 33): every value outside the 159 stable
  forms is covered by family inc values or one-off values
  (still = [] for all 32 m values). At m = 1 and m = 2 ALL values are
  already stable-form values (outside-stable = 0).
- NOTE on tags: the family tags in q20-boundary-small2.json are from
  the 426-family enumeration and differ from the 419-family tags in
  q20-boundary-small.json (e.g. the VO5b 422 producers are B184/B258
  there vs B183/B256 in the [13, 111) enumeration; same inc forms
  30m-238 and 26m-150, same intervals).
- Run twice, byte-identical (cmp); JSON identical across runs
  (sha256 3d7c328d...).

## Addendum 4 (same session, 21:30Z): state-level column labeling of all 206 moved patterns

`q20_label.py` classifies every stable pattern state (all 207 except
P000, the identity with inc 0 and empty canon) against the 3-column
move framework - K2287's Omega algebra made explicit at the state
level:

- column L: remove a (slope 0) -> add -f (slope 0)
- column H: remove m-b (slope 1) -> add m (slope 1)
- column R: remove 4m-e (slope 4) -> add 4m+g (slope 4)

Column membership is assigned WINDOW-FREE: each moved stone's column
is read off the slope (0, 1, or 4) of its position as a function of
m, computed from the pattern schema at m and m+1. All slope
assignments are enumerated; the correct one is forced by exact state
reconstruction (uniqueness-enforced).

Census over the 206 moved patterns (2-4 stones moved each):
- 2 stones: 66 = H+L 55, H+R 6, L+R 5
- 3 stones: 120 = H+L+L 80, H+L+R 40
- 4 stones: 20 = H+L+L+R 17, H+L+L+L 3

All parameters are small constants: a in [0, 9], f in [1, 10],
b in [-3, 10], e in [0, 2], g in [1, 3].

Verification per pattern (V1-V4, all 206 pass, bad=0):
- V1: the (columns, params) label is the UNIQUE viable label at BOTH
  consecutive pairs (200, 201) and (111, 112);
- V2: sum preservation per m;
- V3: reconstruction from labeled params equals the schema evaluation
  at m in {111, 112, 200, 201, 500};
- V4: the column-algebra inc prediction matches the pattern's affine
  form c*m+d at all five m values.

V5 (class-level algebra, all 206 pass, bad=0): each class satisfies
its forced sum-preservation relation and closed-form inc, giving
exact family correspondences (parametrization + inc identity, both
machine-checked):
- H+L (55) = Theorem Q Type I exchanges I(a, s=b): b == a+f forced,
  inc == 2bm + f^2-a^2-b^2 == 2b(m-a) exactly (d == -2ab);
- H+R (6): g == -b-e forced, inc == -6bm + 2be == 2c(3m-e) with
  c = -b in {1,2,3}, e in {0,1,2};
- L+R (5): g == a+f-e forced, inc == 8(a+f)m + f^2+g^2-a^2-e^2;
- H+L+R (40) = the Omega master family (K2287): g == a+f-b-e (the
  Omega g-relation) and the Omega inc identity
  2(4g+4e+b)m + f^2+g^2-a^2-b^2-e^2 hold for all 40; e.g.
  P005 = Omega(0,1,0,2), inc 10m+4;
- H+L+L (80) = G U G2 (K2281): b == a1+a2+f1+f2 forced, inc ==
  2bm + f1^2+f2^2-a1^2-a2^2-b^2; 50 G-form (one a == 0, e.g.
  P037 = G(1,2,1) = F(1,2), inc 8m-12) + 30 G2-form (both a >= 1,
  e.g. P076 = G2(1,2;1,2), inc 12m-36);
- H+L+L+R (17): b == a1+a2+f1+f2-e-g forced, inc ==
  (2b+8(e+g))m + f1^2+f2^2+g^2-a1^2-a2^2-b^2-e^2; 13 J_c-form
  (a == (0,c), e == 0, g == 1, e.g. P038 = J_1(2,1), inc 14m-4) +
  2 N-form (a == (1,2), e == 0, g == 1, e.g. P077 = N(2,1),
  inc 18m-24) + **2 beyond-J/N forms: P041 (a=(0,1), b=2, e=1,
  f=(1,2), g=1, inc 20m = mu_160) and P106 (a=(1,3), b=6, e=0,
  f=(1,2), g=1, inc 20m-40 = mu_145)** - neither state is a J_c or
  N witness (J fixes e=0, g=1 and a=(0,c); N fixes e=0, g=1 and
  a=(1,2)), and their affine values are NOT J or N values
  (exhaustive over params <= 60: no (p,q,c) gives (20,0) or
  (20,-40); the coefficient forces t = p+q+c-1 = 6, leaving only
  the enumerated small cases) - the first stable states outside
  every published named 4-stone family;
- H+L+L+L (3): b == a1+a2+a3+f1+f2+f3 forced, inc ==
  2bm + sum(f^2) - sum(a^2) - b^2.

So the 206 stable moved patterns decompose exactly as:
Type I (55) + H/R primitives (6) + L/R primitives (5) + Omega (40) +
G/G2 (80) + J/N/new (17) + triple-L (3), with every class carrying a
forced sum-preservation relation and a closed-form inc - the entire
stable set is now parametrized by 5 column constants per pattern.

- Run twice, byte-identical (cmp); JSON identical across runs
  (sha256 4b4c92b2...) and unchanged from the pre-V5 run (V5 added
  checks only, no label changed).

## Addendum 5 (same session, 21:45Z): complete census of the 4-stone H+L+L+R class - beyond-J/N states are exactly P041 and P106

`q20_beyond.py` closes the question left open by addendum 4: are
there other beyond-J/N 4-stone states besides P041/P106?

**Box completeness (B1)**: a 4-stone H+L+L+R witness has params
(a1, a2, f1, f2, e, g) with b = a1+a2+f1+f2-e-g forced (sum
preservation) and inc form c*m+d, c = 2b+8(e+g). The class forces
c >= 10 (a_i >= 0, f_i >= 1 give c = 2(a1+a2+f1+f2)+6(e+g) >= 10),
and inc <= cap = 20m at large m forces c <= 20, hence
b <= 10-4(e+g) <= 6 and a1+a2+f1+f2 = b+e+g <= 13. The enumerated
box (a in [0..11], f in [1..11], e in [0..3], g in [1..4]) contains
EVERY valid witness whose value can be <= cap at large m (validity
is m-independent for m >= 26; observed max a1+a2+f1+f2 = 7).

**Census results (all checks pass, BEYOND OK)**:
- B2: exactly **17 valid witnesses** with value form <= cap in the
  complete box = J-form 13 + N-form 2 + beyond 2.
- B3: all 17 are param-identical to the 17 labeled H+L+L+R stable
  patterns (13 J + 2 N + 2 beyond, exact match with addendum 4).
- B4: the only beyond-J/N witnesses are P106 (a=(1,3), f=(1,2),
  e=0, g=1, b=6, inc 20m-40) and P041 (a=(0,1), f=(1,2), e=1, g=1,
  b=2, inc 20m) - both IN S20.
- B5: ZERO beyond forms outside the 159 stable forms.
- B6: all J/N-form witnesses have stable forms (13/13, 2/2).

So at cap 20m the 4-stone H+L+L+R class is FULLY ACCOUNTED FOR:
every valid witness with a reachable value form is one of the 17
stable patterns, and **beyond-J/N states exist and are exactly
P041 and P106 - no others are possible** (complete census, not an
observation). The class contributes no unreachable witness states
with reachable values.

- Run twice, byte-identical (cmp).

## Addendum 6 (same session, 22:00Z): box-complete census of ALL 7 classes - the column-witness space IS S20

`q20_census.py` extends the addendum-5 census from the single
4-stone class to all 7 classes of the addendum-4 labeling. For each
class the COMPLETE box of valid witnesses with c in [2, 20] (value
form possibly <= cap at large m) is enumerated; box completeness
follows from the class's forced sum-preservation relation plus
c <= 20 (per-class bounds in the script docstring; validity is
m-independent for m >= 26, checked at m = 1000; the m^2 term of inc
vanishes by slope-multiset preservation, asserted per witness).

**Result (CENSUS OK, bad=0, all 7 classes)**:

| class | valid witnesses (c<=20) | stable | matched labels | unstable forms |
|---|---|---|---|---|
| H+L | 55 | 55 | 55/55 | 0 |
| H+R | 6 | 6 | 6/6 | 0 |
| L+R | 5 | 5 | 5/5 | 0 |
| H+L+R (Omega) | 40 | 40 | 40/40 | 0 |
| H+L+L (G/G2) | 80 | 80 | 80/80 | 0 |
| H+L+L+R (J/N/new) | 17 | 17 | 17/17 | 0 |
| H+L+L+L | 3 | 3 | 3/3 | 0 |
| **total** | **206** | **206** | **206/206** | **0** |

**Structural theorem (computed, box-complete)**: the complete set of
valid 3-column witnesses whose value form can be <= cap = 20m at
large m is EXACTLY the 206 stable patterns of S20 - no more, no
less. Every such witness carries a stable (reachable) value form
(zero unstable forms anywhere), and every labeled S20 pattern is a
witness (addendum 4). Combined with the addendum-4 labeling:

  S20(m) = { valid 3-column witnesses with inc form <= 20m }

- the stable set is precisely the small-parameter column-witness
  space of the K2287 Omega algebra, with zero surplus witnesses and
  zero missing ones.
- Run three times, byte-identical (cmp); JSON identical across runs.

## Value corollary (proved for m >= 111)

The reachable value spectrum at cap 20m is exactly the 159 affine forms
(mu_2 .. mu_160 in output/q20-theorem-run1.log). mu-order is stable for
m >= 96 (binding pair 18m+12 vs 20m-180, flip at m = 96), so the closed
form mu_j table holds for all m >= 111. Matches published stability
points: mu_8..mu_14 = 8m-24..8m+2 (K2278), mu_49..mu_53 = 14m-8..14m+8
(K2287 VO7), mu_110 = 18m-4 (R), mu_112 = 18m+2 (L'(2)), mu_157..mu_160
= 20m-8, 20m-6, 20m-4, 20m (T, Q(2)/R(1), U, H(6;1)).

Attribution of all 159 forms at m = 100 against the published family
value sets (V3, `q20_verify.py`): pool/model 76, G/G2/H (F) 62, J/K 12,
L/M/N 3, Omega(16) 6, unattributed 0 - i.e. the state-level theorem
subsumes the K2287 VO5 value-level coverage scan.

Cross-checks against Theorem Q/Q': reachable(14m-70) (41 states) and
reachable(14m-14) (54 states) are state subsets of reachable(20m) at
m in {60, 100} (cap monotonicity), consistent with K2284.

## Files

- scripts/q20_extract.py    - block BFS, X1 cross-check, lockstep, X3
- scripts/q20_theorem.py    - crossings, closure, tight threshold, chains,
                              concrete checks, mu table
- scripts/q20_boundary.py   - boundary family fitting + full verification
- scripts/q20_smallm.py     - addendum: [13, 111) decomposition, VO5b 422;
                              addendum 3: MLO argv, full [1, 111) range
- scripts/q20_parity.py     - addendum 2: parity lemma verification
- scripts/q20_label.py     - addendum 4: state-level column labeling
                              (V1-V4 per pattern + V5 class algebra)
- scripts/q20_beyond.py   - addendum 5: complete census of the
                              4-stone H+L+L+R class (box-complete;
                              beyond-J/N = exactly P041 + P106)
- scripts/q20_census.py   - addendum 6: box-complete census of all
                              7 classes (witness space == S20)
- scripts/q20_verify.py     - V1 re-extraction independence, V2 residual
                              listing, V3 attribution
- scripts/{s0_minnorm_theorem,d2m_deep_census,d2m_deep_model,
  omega_family_check,family_coverage,jk_family_check,lmn_family_check,
  lpq_family_check}.py - verbatim dependencies (sha256 == published pins
  of the 1915z / 1950z kits, see MANIFEST-sha256)
- output/q20-extract-run{1,2}.log, q20-theorem-run{1,2}.log,
  q20-boundary-run{1,2}.log, q20-verify-run{1,2}.log,
  q20-smallm-run{1,2}.log, q20-parity-run{1,2}.log,
  q20-smallm2-run{1,2}.log, q20-label-run{1,2}.log,
  q20-beyond-run{1,2}.log, q20-census-run{1,2}.log - all runs
  twice, byte-identical (cmp)
  (q20-smallm2 = `q20_smallm.py 1`, the full [1, 111) range)
- output/q20-patterns.json  - the 207 patterns (tag, schema, inc, canon)
- output/q20-boundary.json  - the 127 boundary families + intervals
- output/q20-boundary-small.json - addendum: the 419 families
  (tag, inc, schema, interval, obs_pairs) + 671 one-offs on [13, 111)
- output/q20-boundary-small2.json - addendum 3: the 426 families +
  833 one-offs on the full [1, 111) range (canonical inventory)
- output/q20-labels.json - addendum 4: census + per-pattern column
  labels (tag, label, params, inc) for all 206 moved patterns
- output/q20-census.json - addendum 6: per-class census counts
  (witnesses / stable / matched / unstable)

Run order: q20_extract.py 5000 && q20_theorem.py && q20_boundary.py &&
q20_verify.py && q20_smallm.py && q20_smallm.py 1 && q20_parity.py &&
q20_label.py && q20_beyond.py && q20_census.py
(from the scripts directory; q20_patterns.json / q20_boundary.json /
q20_boundary_small.json / q20_labels.json are written to the CWD and
published here renamed with dashes as output/q20-patterns.json /
output/q20-boundary.json / output/q20-boundary-small.json /
output/q20-labels.json; the
`q20_smallm.py 1` run's JSON is published as
output/q20-boundary-small2.json).

## Epistemic status

- Theorem Q20 (m >= 111, state set == S20(m)): **proved** (universal:
  affine extraction + form-constancy beyond M_forms=26 + symbolic
  closure + symbolic chains + concrete spot checks).
- Boundary inventory [33, 111): **computed** (finite complete
  enumeration; 127 closed-form families machine-verified per m;
  20 one-off states listed).
- Boundary decomposition [13, 111) (addendum): **computed** (finite
  complete enumeration; 419 families incl. all 127 above, machine-
  verified per m with 0 phantoms; 671 one-off states listed; VO5b
  unexplained value 422 at m=22 attributed to two families).
- Parity Lemma (addendum 2, K2289): **proved** (universal, cap-free;
  all reachable incs even, all family forms have even c and d).
- Boundary decomposition [1, 111) (addendum 3): **computed** (finite
  complete enumeration over the FULL range; 426 families + 833
  one-offs, 0 phantoms everywhere; S20(m) subset of reachable(m)
  verified per m on [1, 111), so S20 <= reachable holds for ALL m >= 1).
- State-level column labeling (addendum 4): **computed** (finite,
  machine-verified per pattern over the 206 moved patterns; V1 label
  uniqueness at two independent consecutive pairs, V2-V4
  reconstruction/inc, V5 class algebra with forced sum-preservation
  relations; family correspondences Type I / Omega / G-G2 / J-N are
  verified parametrization identities, and P041/P106 are the first
  stable states beyond every published named 4-stone family).
- 4-stone H+L+L+R complete census (addendum 5): **computed**
  (box-complete finite census: every valid witness with a reachable
  value form is one of the 17 stable patterns; beyond-J/N states are
  exactly P041 and P106, no others possible).
- All-7-class census (addendum 6): **computed** (box-complete per
  class: the valid column-witness space with value form <= cap is
  EXACTLY the 206 stable patterns - zero surplus witnesses, zero
  unstable forms; S20 = the complete small-parameter column-witness
  space of the Omega algebra).
- Value corollary (159 forms, mu table): **proved for m >= 111**.
- 11x11 empty board remains UNKNOWN; this kit does not touch verdicts,
  the n11 lane, or generated regions; check.py/build.py not run
  (no repo checkout, fast-lane convention); user's computer
  unreachable (scheduled task).
