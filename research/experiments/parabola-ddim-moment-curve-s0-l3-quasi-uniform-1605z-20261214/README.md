# L3 QUASI-UNIFORM: the 3 quasi rays are structurally uniform

Kit: `parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214`
Verifier: `scripts/quasi_uniform.py` — prints `QUASIUNIFORM_OK
checks=79`; two runs byte-identical on stdout and stderr; runtime
< 1 s.

## The uniformity thesis (machine-checked, computed grade)

The published census (1145z `b4-log.json`) decomposes the 4-block
leftover into 226 clean rays + **3 quasi rays** + 26 singletons.
K2341 proved the first quasi ray (the `(2,1)` group of the 6-ray
template family) fully universal: its anomalous prefix is the E1b
regime-exit state, its hole is the E1 edge, its ray starts at the
structural m0, and its prefix is uniquely visible (D3b(vii)).

This kit derives the OTHER TWO quasi rays' families by exact
replay and shows all THREE are the same structure:

```
prefix @ m0-2 : 4-block regime-exit state, census-visible for
                EXACTLY ONE family member (strictly decreasing
                visibility function, single nonneg root)
hole  @ m0-1 : 3-block edge state, OUTSIDE the 4-block universe,
                total inc ON the ray law (an identity)
ray [m0,110] : affine schema; m0 is the family's structural
                threshold (a block-length validity identity)
```

## The three families

### F1 = T''(e) = (0,1),(1,2)^e (no seed; quasi #1 = groups[1])

```
G''(e,m) = ((-1,e-1), (e+1,m-1), (m+1,4m-1-e), (4m-e+1,4m+1))
inc''    = (e+1)(8m+2-2e)          [e=1: 16m, the published law]
m0''(e)  = e+2                     (block1 length identity m-e-2)
```

Census footprint: `e=1` ONLY (immortal, cap diff `4m`); `e >= 2`
EMPTY window (slope `12-8e < 0`, cap diff at m0 negative). The
`(1,2)` loop is a MERGE-EVERY-STEP loop (each push's singleton
`(t-1,t-1)` merges into block 0, growing it to `(-1,e-1)`) — the
structural opposite of the no-merge loops of K2334-K2341, and the
smallest universal-proof candidate in the series.

Quasi #1 = T''(1): prefix@1 = `((-1,-1),(1,1),(3,3),(6,6))` inc 18
(ray law 16, dev `+2e` = +2, visible 18 <= 20, margin 2); hole@2
= 3-block, total 32 = 16*2 ON the ray law; ray [3,110], n_ray=108.

### F2 = the 6-ray template family (K2341, PROVED; quasi #2 = groups[27])

m0 = 2b+e+7; quasi #2 = T(2,1): prefix@10 inc 180 (E1c2 identity),
hole@11 inc-on-law (E1c identity), ray [12,110] n_ray=99; prefix
visible only at (2,1) (D3b(vii): f strictly decreasing, f(2,1)=20,
f(3,1)=-12). This kit re-verifies the published records byte-equal.

### F3 = T'(b) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2),(2,2),(2,3) (quasi #3 = groups[55])

```
G'(b,m) = ((-1-b,-b), (0,1), (4,m-7-2b), (m-5-2b,4m))
inc'    = (4b+12)m - 2(b+3)(b+8)   [FULLY FACTORED intercept;
                                     b=2: 20m-100, the published law]
m0'(b)  = 2b+11                    (block2 length identity m-2b-11)
```

Census footprint: `b=2` quasi (IMMORTAL — cap diff is the CONSTANT
100, slope exactly 0); `b=3` clean ray [17,33] (= published
groups[124], inc [24,-132]); `b=4` clean ray [19,21] (= published
groups[200], inc [28,-168]); `b >= 5` EMPTY window. So F3's
footprint is EXACTLY 1 quasi + 2 clean rays, all three records
byte-equal the closed forms.

Quasi #3 = T'(2): prefix@13 = `((-3,-2),(0,1),(5,51),(53,53))`
inc 258 (ray law 160, dev `16b+66` = 98, visible 258 <= 260,
margin 2); hole@14 = 3-block `((-3,-2),(0,1),(5,56))`, total 180 =
20*14-100 ON the ray law; ray [15,110], n_ray=96. Prefix visible
only at b=2: `f(b) = -6b^2-14b+54` strictly decreasing (increment
`-(12b+20)`), f(2)=2 >= 0, f(3)=-42 < 0 — the SAME D3b(vii)
pattern as K2341, and f == the direct cap margin at every b in
[2,8].

NEW EDGE TYPE (F3 only): at m0-3 the `(2,2)` tail push SKIPS
(x==y==3, the block2 corner) — a skip point one below the prefix,
absent in the F1/F2 quasi members.

## The quasi/clean dichotomy is the prefix visibility

Within each family, the quasi member is the one whose E1b prefix
state is census-visible; all other members' prefixes exceed the
cap (F1: e>=2; F2: all (b,e) != (2,1), PROVED; F3: b>=3). The
visibility function is strictly decreasing with a single nonneg
root in all three families — the quasi rays are not anomalous
accidents but the unique prefix-visible members of ordinary
grammar families, two of which (F3) also contribute clean rays
to the 226.

## Checks

A1-A6 (F1): closed form state/inc/per-step incs (e in [1,6], m in
[m0..m0+20] u {200,500,1000}); m0 law; hole 3-block + inc-on-law;
prefix inc dev +2e; census footprint (immortal e=1 / empty e>=2 /
prefix visibility margin 2); byte-equal tie-in with published
groups[1] (canon, inc law, schema, n, mlo, mhi, holes, n_ray,
anomalous_prefix record).

B1-B7 (F3): closed form (b in [2,8]); m0 law; hole 3-block +
inc-on-law; prefix 4-block + dev 16b+66; skip point at m0-3;
census footprint (immortal b=2 / windows [17,33], [19,21] / empty
b>=5 / prefix visibility f algebra + direct-margin cross-check);
byte-equal tie-in with published groups[55] + groups[124] +
groups[200] and the ABSENCE of T'(b) for b in [5,8].

C1-C2 (F2 + uniformity): published groups[27] records byte-equal
the K2341 E1b/E1 structure; uniformity across all 3 quasi groups
(mlo == m0-2, holes == [m0-1], n_ray == 110-m0+1, prefix
byte-equal, hole 3-block inc-on-law, m0 structural).

## Reproduction

```
cd scripts && python3 quasi_uniform.py   # < 1 s, prints QUASIUNIFORM_OK
```

Dependencies are pinned in `MANIFEST-sha256`: the published 0930z
`q20_extract.py` and the published 1145z `b4-log.json`.

## Scope and epistemic status

* COMPUTED (not a universal proof): the F1/F3 closed forms are
  derived and verified by exact replay (published `sym_apply`) at
  m in [m0..m0+20] u {200,500,1000} for every family member in
  range; the m0 laws are verified by smallest-match search and
  explained by block-length validity identities; the
  edge/prefix/skip structure is verified at every member; the
  census footprints are tied byte-exactly to the published
  b4-log; the prefix-visibility monotonicity is exact polynomial
  algebra.
* F2 (the 6-ray family) is PROVED universal (K2341); this kit
  only re-verifies its published records. F1/F3 universality (all
  e/b, all m) is NOT proved here — the single-step lemma
  machinery (K2318/K2341 pattern) is the natural next step, and
  F1 (a 2-loop merge-every-step family) is the smallest
  candidate.
* Census visibility is relative to the K2310 protocol (cap 20m).
* 11x11 empty board: UNKNOWN; verdicts not consumed; check.py /
  build.py not run (no repo checkout, fast-lane convention; the
  execution environment cannot reach the user's computer).
