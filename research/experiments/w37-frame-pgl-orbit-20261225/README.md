# w37-frame-pgl-orbit-20261225

Audit and clean reproduction of the prior `w37-3ovoid-satcl-20261205` frame
searches for projective images of the fixed 100-line two-cover `Y0` of
`W(3,7) = Q(4,7)`, plus a new exhaustive full-lift computation.

No shared K file was edited. All writes are in this new directory.

## 0. Results in one screen

* **Corrected main result.** The projective maps `g in PGL(4,7)` for which
  `g(Y0)` consists of isotropic lines are exactly the projective symplectic
  similitude group `GSp(4,7)` (image in `PGL`, order 276,595,200). This is
  proved by a finite twist table plus the frame decomposition checked over all
  7,683,200 candidate frames.
* **Exhaustive overlap histogram over all valid maps** (`= GSp(4,7)` orbit of
  `Y0`, 276,595,200 matrices):
  * minimum `|Y0 cap g(Y0)|` is **2**; there are **32** maps with overlap 2
    (all in `PSp(4,7)`), representing **2 distinct projective images**;
  * **no** overlap 0 or 1;
  * the outer `GSp \ PSp` coset has minimum **4** (896 maps), and no overlap
    2 or 3;
  * `PSp(4,7)` has minimum **2** (32 maps at overlap 2; 256 at overlap 3).
* **Stabilizer.** `|Stab_{GSp}(Y0)| = |Stab_{PSp}(Y0)| = 16` (all 16 in PSp;
  overlap-100 count is 16, not 1). The set of 16 stabilizer elements is closed
  under multiplication (projective orders 1:1, 2:9, 4:2, 8:4). Thus the orbit
  has `276,595,200/16 = 17,287,200` distinct projective 2-cover images,
  split into two PSp orbits of 8,643,600 each.
* **Disjointness.** Full 216-twist search with `frame_full.c`:
  `NONE tuples=1,963,296 twists=424,071,936` (twice, identical). No projective
  image of `Y0` is disjoint from `Y0`. The histogram independently confirms
  zero maps of overlap 0.
* **Prior canonical-only programs are not PGL-exhaustive.**
  `frame_search.c` and `frame_min_overlap2.c` test only one lift
  `M = Q P^{-1}` per projective frame `Q`, although the stabilizer of an
  ordered four-point frame in `PGL(4,7)` is the diagonal torus of order
  `6^3 = 216`. Their outputs reproduce exactly:
  * `frame_search.c`: `NONE cand=1,963,296 tested=1,963,296`;
  * `frame_min_overlap2.c`: `cand=7,683,200 mappedok=1,413,160 min_overlap=3`.
  The 1,413,160 maps in the second output are only the valid maps in the
  normalized-lift slice (all are in `GSp`, zero outside). Its minimum 3 is a
  slice minimum, **not** the global minimum: the global minimum is 2.
* **Prior explicit overlap-3 map remains valid.** It is symplectic
  (`M^T J M = J`), matrix order 8, projective order 4 (`M^4 = -I`), maps `Y0`
  to a 2-cover with overlap 3 on three pairwise skew lines
  `{117,137,302}`. It is one of 16 distinct overlap-3 images, not minimal.
* **Prior random PSp "minimum 7" was sampling-limited.** The overlap-2
  witness lies in PSp. Any claim that the minimum over PSp is 7 is refuted;
  the exact PSp minimum is 2.

## 1. Definitions and setup

`q = 7`, `V = F_7^4` with the nondegenerate alternating form

```
<x,y> = x0*y2 - x2*y0 + x1*y3 - x3*y1  (mod 7)
J = [[0,0,1,0],[0,0,0,1],[6,0,0,0],[0,6,0,0]].
```

`W(3,7)`: 400 projective points of `PG(3,7)` and 400 isotropic lines, each
line has 8 points, each point on 8 lines. `Y0` is the 100-line set from
`input/dual_q7_m2.json` (K2903 line-side model), a **2-cover**: every point of
`W(3,7)` lies on exactly 2 lines of `Y0`.

For `g in PGL(4,7)`, let `g(Y0) = {g(L): L in Y0}` (as a set of projective
lines; `g` is a collineation). `g(Y0)` is a valid projective 2-cover image iff
every line of `g(Y0)` is isotropic; then automatically every point lies on
exactly 2 image lines and there are 100 distinct image lines. The overlap is
`ov(g) = |Y0 cap g(Y0)|`.

The standard groups (images in `PGL(4,7)`):

* `PSp(4,7) = Sp(4,7)/{+-I}`, order `q^4(q^2-1)(q^4-1)/2 = 138,297,600`;
* `GSp(4,7) = {g: g^T J g = cJ, c in F_7^*} / scalars`, order
  `|Sp(4,7)| = 276,595,200`; `g` is in `PSp` iff `c` is a square in `F_7`
  (`c in {1,2,4}`), otherwise it is in the outer coset.

## 2. What was wrong / incomplete in the prior canonical-only programs

The fixed frame is `P = (p1,p2,p3,p4) = (0,2,104,360)`, with frame sides
`L0 = p1p2 = 0`, `L1 = p1p3 = 7`, `L2 = p2p4 = 16`, `L3 = p3p4 = 329`, all in
`Y0`. The four points are in general position (`det P != 0`).

In `PG(3,7)`, an ordered 4-point frame does **not** determine a unique
projectivity: any projectivity fixing each `p_i` is a diagonal torus element
`T_lambda = P diag(1,la,lb,lc) P^{-1}`, `(la,lb,lc) in (F_7^*)^3`, 216
choices. Hence for a frame `Q = (q1,q2,q3,q4) = g(P)`, all lifts are

```
g = Q diag(c1,c2,c3,c4) P^{-1},  c_i in F_7^*, modulo overall scalar,
```

216 projective lifts, with representative `M_Q D_lambda` (`M_Q = Q P^{-1}`).

`frame_search.c` and `frame_min_overlap2.c` only use `M_Q` (`D = I`).
Therefore:

* `frame_search.c`'s `NONE` only says: no normalized-lift map `M_Q` (with the
  four frame lines mapped outside `Y0`) has disjoint isotropic image. It does
  not by itself cover all PGL lifts. `frame_full.c` fixes this for the disjoint
  question by testing all 216 twists; see Section 4.
* `frame_min_overlap2.c`'s `mappedok=1,413,160` is the number of normalized
  lifts `M_Q` that are valid, not the number of PGL maps with valid image.
  Indeed the full valid set has 276,595,200 maps. Its `min_overlap=3` is only
  the minimum over this slice. A counterexample with overlap 2 exists
  (Section 6).
* A concrete audit instrumentation of a copy of `frame_min_overlap2.c`
  (`tools/frame_min_overlap2_audit.c`, log
  `logs/frame_min_overlap2_audit.log`) shows `tested=cand=7,683,200` and all
  1,413,160 `mappedok` matrices satisfy `M^T J M = cJ` with `c != 0`
  (1,413,160 in GSp, 0 outside). This is consistent with, and does not prove,
  the full theorem below.
* `frame_search.c`'s restriction `F0..F3 not in Y0` is lossless for the
  disjoint question (if `g(Y0)` is disjoint from `Y0`, the images of
  `L0..L3 in Y0` are outside `Y0`), but not for minimum overlap.
  `frame_min_overlap2.c` loops over all `F0` including `Y0`.

The frame code's GF(7) arithmetic (`md`, `inv7`, `det4`, `inv4`, canonical
point encoding), geometry indexing (`lop`, `inter`), and frame selection are
correct for the supplied data. `inter[i][i]`/`lop[p][p]` are unused
self-pairs; off-diagonal intersections are unique and correct. Every
candidate passing the distinctness filters also has `det Q != 0`:
`tested = cand = 7,683,200` in `frame_min_overlap2.c`, and
`tested = cand = 1,963,296` in `frame_search.c`. No duplicate or degenerate
frame tuple was found; the candidate counts match closed formulas
(Section 3).

The only substantive defect for the stated PGL-exhaustive conclusions is
therefore the missing 216-fold twist, not the field arithmetic or line
indexing. Note also `frame_debug.c` is an unneeded debug copy; `frame_full.c`
was present as an untracked file but had no accompanying saved output in the
prior directory.

## 3. Frame counts and the valid-twist table

Counts (also checked by the programs):

* all ordered projective frames of `PG(3,7)`:
  `400 * 399 * 392 * 343 = 21,459,177,600 = |PGL(4,7)| / 216`;
* ordered frames `Q` with all four sides `q1q2, q1q3, q2q4, q3q4` isotropic:
  `q^4 (q+1)^2 (q^2+1) = 7^4 * 8^2 * 50 = 7,683,200`;
  this equals `|PSp(4,7)| / 18 = |GSp(4,7) image| / 36`; the
  `frame_min_overlap2.c` loop enumerates these exactly once each;
* free frames used by `frame_full.c` (all four sides isotropic and outside
  `Y0`): `1,963,296`, and `1,963,296 * 216 = 424,071,936`.

For the fixed frame `P`, classify all 216 twists
`T = P diag(1,la,lb,lc) P^{-1}` (`logs/gsp_orbit_hist_run1.log` and
`tools/gsp_orbit_hist.c`; same table reproduced independently in Python):

* 36 twists are similitudes (`T^T J T = cJ`): 18 with `c in {1,2,4}` (PSp)
  and 18 with `c in {3,5,6}` (outer GSp);
* **exactly the same 36 twists** map `Y0` to isotropic lines (18 PSp-type,
  18 outer-type); the other 180 twists do not.

This table is the key finite computation behind "valid implies GSp".

## 4. Complete 216-twist disjoint search (`frame_full.c`)

`src/frame_full_prior.c` is the exact canonical `frame_full.c` (SHA-256 starts
`01824CCD29CD80D3...`), only run from this directory with its existing
relative paths. It enumerates free frames `(F0,F1,F2,F3)` (all four sides
isotropic, none in `Y0`) and all 216 twists `Q diag(1,la,lb,lc) P^{-1}`. It
skips the four frame lines (fixed outside `Y0` for every twist) and tests the
remaining 96 lines of `Y0` for isotropic image outside `Y0`.

Completeness: if `g(Y0)` were disjoint from `Y0`, then `g(L0),...,g(L3)` are
isotropic lines outside `Y0`, so `Q=g(P)` is one of the 1,963,296 free frames
and `g` is one of its 216 twists. Hence `NONE` is exhaustive over all PGL
lifts for the disjoint question.

Observed twice, byte-identical stdout/result:

```
frame p1=0 p2=2 p3=104 p4=360 L0=0 L1=7 L2=16 L3=329
NONE tuples=1963296 twists=424071936
```

Run times in this audit: 117.69 s and 120.42 s single-threaded (lead observed
77.6 s on the same count). Logs: `logs/frame_full_run1.log`,
`logs/frame_full_run2.log`; result copies:
`logs/frame_full_result_run1.txt`, `logs/frame_full_result_run2.txt`; output:
`output/frame_full_result.txt`.

`frame_full.c` only answers existence; it has no histogram. The exact
histogram over all valid maps is computed next.

## 5. Exact valid set is GSp, and exact overlap histogram

### 5.1 Every candidate frame has a symplectic representative

For any candidate frame `Q`, put `H = Q^T J Q` and `G = P^T J P`. Because the
four sides are isotropic, both alternating matrices have only the (0,3) and
(1,2) entries nonzero, and these two entries are nonzero (nondegeneracy).
Define

```
G03 = G[0][3], G12 = G[1][2], H03 = H[0][3], H12 = H[1][2]
mu = (1, 1, G12/H12, G03/H03) in (F_7^*)^4
h_Q = Q diag(mu) P^{-1}.
```

Then `diag(mu) H diag(mu) = G`, hence `h_Q^T J h_Q = J`, and `h_Q` maps `P`
projectively to `Q`. `tools/gsp_orbit_hist.c` verifies this for all
7,683,200 `Q` (`detbad=0`, `grambad=0`, `invbad=0`, `linebad=0`), i.e.
`D_mu H D_mu = G` and `R = P D_mu^{-1} Q^{-1}` is the inverse of `h_Q`.

Since `T_lambda = P diag(lambda) P^{-1}` is the full stabilizer of `P` in
`PGL`, every lift with image frame `Q` is `h_Q T_lambda`.

### 5.2 Valid implies GSp

Let `g in PGL(4,7)` satisfy `g(Y0) subset` isotropic lines. Then
`Q = g(P)` has four isotropic sides, so `Q` is a candidate frame and
`g = h_Q T_lambda` for a unique `lambda in (F_7^*)^3`. Since `h_Q in PSp`, it
preserves isotropic lines, so

```
g(Y0) isotropic  <=>  T_lambda(Y0) isotropic.
```

The exhaustive 216-row twist table (Section 3) says this happens for exactly
36 `lambda`, and those 36 twists are all in GSp (18 PSp + 18 outer). Hence
`T_lambda in GSp`, so `g in GSp`. Conversely every `g in GSp` maps isotropic
lines to isotropic lines, so `g(Y0)` is a valid 2-cover. Therefore

> **Finite-computation theorem.** For the fixed K2903 two-cover `Y0` of
> `W(3,7)`, the projective maps `g in PGL(4,7)` with `g(Y0)` a 2-cover (all
> images isotropic) are exactly `GSp(4,7)`; and the projective 2-cover images
> `g(Y0)` are exactly the 17,287,200 distinct images in the `GSp(4,7)` orbit
> of `Y0`.

This is a statement about **projective images of this fixed Y0**, not about
arbitrary abstract 2-covers of `W(3,7)`.

### 5.3 Enumeration without duplicates

`K = GSp(4,7) cap T` has order 36, and `GSp(4,7) = disjoint union_{Q} h_Q K`.
(Proof: if `h_Q k = h_Q' k'`, apply to `P` to get `Q=Q'`, then `k=k'`;
conversely any `g in GSp` maps `P` to candidate `Q`, and `h_Q^{-1}g` fixes
`P` and lies in GSp, hence in `K`.) Thus 7,683,200 frames times 36 twists
enumerates every `g in GSp` exactly once: `7,683,200 * 36 = 276,595,200`.

For `k in K`, let `Z_k = k(Y0)` and `A_Q = h_Q^{-1}(Y0)` (a 100-line set).
Then

```
|Y0 cap h_Q k(Y0)| = |h_Q^{-1}(Y0) cap k(Y0)| = |A_Q cap Z_k|.
```

All `Z_k` are precomputed 400-bit bitsets; for every `Q`, `A_Q` is computed by
applying `h_Q^{-1}` to the endpoints of the 100 lines of `Y0` and intersected
with the 36 bitsets by popcounts. This is the algorithm in
`tools/gsp_orbit_hist.c`.

### 5.4 Full histogram

All counts are over maps `g in GSp(4,7)` (matrices/lifts), not distinct images;
divide by 16 for distinct projective images. Total 276,595,200; sum of
overlaps 6,914,880,000 = 25 * total (mean exactly 25 in each of all, PSp,
outer). All counts are multiples of 16 by free left action of the order-16
stabilizer.

| overlap | all GSp | PSp | outer GSp |
|---:|---:|---:|---:|
| 2 | 32 | 32 | 0 |
| 3 | 256 | 256 | 0 |
| 4 | 1,792 | 896 | 896 |
| 5 | 3,072 | 1,024 | 2,048 |
| 6 | 9,024 | 4,352 | 4,672 |
| 7 | 18,048 | 8,064 | 9,984 |
| 8 | 58,272 | 28,416 | 29,856 |
| 9 | 120,128 | 64,064 | 56,064 |
| 10 | 283,136 | 146,400 | 136,736 |
| 11 | 554,944 | 290,240 | 264,704 |
| 12 | 968,576 | 447,872 | 520,704 |
| 13 | 1,664,768 | 843,200 | 821,568 |
| 14 | 2,634,880 | 1,303,680 | 1,331,200 |
| 15 | 3,981,888 | 2,010,240 | 1,971,648 |
| 16 | 5,656,832 | 2,828,928 | 2,827,904 |
| 17 | 7,873,856 | 3,963,136 | 3,910,720 |
| 18 | 9,804,288 | 4,880,608 | 4,923,680 |
| 19 | 12,400,576 | 6,169,536 | 6,231,040 |
| 20 | 14,316,816 | 7,185,728 | 7,131,088 |
| 21 | 16,574,976 | 8,241,408 | 8,333,568 |
| 22 | 18,180,352 | 9,152,576 | 9,027,776 |
| 23 | 18,908,608 | 9,418,368 | 9,490,240 |
| 24 | 19,585,824 | 9,884,416 | 9,701,408 |
| 25 | 19,309,184 | 9,678,976 | 9,630,208 |
| 26 | 18,658,240 | 9,250,144 | 9,408,096 |
| 27 | 17,412,672 | 8,682,944 | 8,729,728 |
| 28 | 15,848,064 | 7,837,824 | 8,010,240 |
| 29 | 13,995,008 | 7,034,880 | 6,960,128 |
| 30 | 12,213,440 | 6,159,040 | 6,054,400 |
| 31 | 10,174,016 | 5,104,000 | 5,070,016 |
| 32 | 8,393,600 | 4,186,496 | 4,207,104 |
| 33 | 6,855,232 | 3,422,272 | 3,432,960 |
| 34 | 5,291,936 | 2,620,544 | 2,671,392 |
| 35 | 4,101,312 | 2,058,688 | 2,042,624 |
| 36 | 3,111,040 | 1,581,056 | 1,529,984 |
| 37 | 2,207,104 | 1,103,936 | 1,103,168 |
| 38 | 1,726,080 | 875,968 | 850,112 |
| 39 | 1,146,944 | 564,608 | 582,336 |
| 40 | 843,936 | 417,824 | 426,112 |
| 41 | 575,424 | 278,784 | 296,640 |
| 42 | 401,536 | 199,872 | 201,664 |
| 43 | 256,768 | 125,056 | 131,712 |
| 44 | 182,816 | 90,560 | 92,256 |
| 45 | 113,536 | 59,264 | 54,272 |
| 46 | 66,496 | 37,568 | 28,928 |
| 47 | 32,768 | 16,640 | 16,128 |
| 48 | 25,984 | 11,136 | 14,848 |
| 49 | 14,720 | 9,088 | 5,632 |
| 50 | 11,392 | 3,968 | 7,424 |
| 51 | 7,936 | 4,992 | 2,944 |
| 52 | 8,080 | 5,008 | 3,072 |
| 53 | 2,048 | 256 | 1,792 |
| 54 | 2,624 | 1,024 | 1,600 |
| 55 | 896 | 384 | 512 |
| 56 | 1,824 | 288 | 1,536 |
| 57 | 640 | 256 | 384 |
| 58 | 640 | 512 | 128 |
| 59 | 256 | 256 | 0 |
| 68 | 16 | 0 | 16 |
| 76 | 32 | 32 | 0 |
| 100 | 16 | 16 | 0 |
| **total** | **276,595,200** | **138,297,600** | **138,297,600** |

All other overlaps 0,1,60..67,69..75,77..99 are zero. Because all 32
overlap-2 matrices and all 256 overlap-3 matrices are PSp, the outer coset
minimum is 4. Since no map has overlap 0, in particular no projective image
is disjoint.

## 6. Explicit witnesses and structure

### 6.1 New minimum-overlap-2 witness (PSp)

```
M2 = [ 6 1 6 1 ]
     [ 1 1 0 0 ]
     [ 0 4 4 3 ]
     [ 0 4 6 3 ]
```

Independently verified from coordinates (not C output):
`det M2 = 4 mod 7`, `M2^T J M2 = 2J` (c=2 is a square, so M2 is in PSp),
projective order 8, matrix order 48 (`M2^8 = 5I`). All 100 lines of `Y0` map to isotropic
lines; 100 distinct images forming a 2-cover. Exact overlap = **2**, with
`Y0 cap M2(Y0) = {103, 117}`; lines 103 and 117 are skew (0 common points).

There are exactly 2 distinct overlap-2 images, each with 16 representatives.
Both distinct images share the same skew line pair `{103,117}`; their
representatives printed in `logs/independent_verify.log` are
`[[1,6,0,0],[0,1,1,1],[4,1,0,5],[5,3,3,3]]` (c=2, projective order 12) and
`M2` above. (They are distinct maps/images, not scalar multiples.) All 32 maps
are in PSp.

### 6.2 Prior canonical-slice best M3 (PSp)

```
M3 = [ 3 4 0 1 ]
     [ 3 4 6 0 ]
     [ 3 3 0 1 ]
     [ 4 4 6 0 ]
```

`det M3 = 1`, `M3^T J M3 = J` (c=1, PSp), `M3^4 = 6I = -I`, `M3^8 = I`.
Matrix order 8, **projective order 4**. (Do not say simply "order 8" without
specifying matrix versus projective.) All images isotropic, 2-cover, exact
overlap 3, shared lines `{117,137,302}`, pairwise skew. It is one of the 16
distinct overlap-3 images (256 maps), all in PSp; the verifier confirms its
image is in that list. All 256 overlap-3 maps have pairwise-skew shared
triples. So overlap 3 is genuine PSp behavior, but not minimal.

### 6.3 Outer-coset minimum-4 example and overlap-4 configuration

```
M4_outer = [ 4 0 6 1 ]
           [ 4 4 0 0 ]
           [ 4 4 6 1 ]
           [ 5 1 6 0 ]
```

`det=2`, `M^T J M = 3J` (c=3 nonsquare, so outer GSp), projective order 14,
matrix order 84. All images isotropic, 2-cover, exact overlap 4 on
`{211,229,250,342}` (all pairs skew except `{229,250}`, which meet in one
point). It is one of the 896 outer GSp maps at overlap 4; the outer coset has
minimum 4 and no maps at overlap 2 or 3.

The Python verifier checked all 1,792 overlap-4 matrices individually:
896 PSp + 896 outer, 112 distinct projective images (56 PSp + 56 outer), each
with 16 representatives. In the PSp part, 640 maps have four pairwise skew
shared lines and 256 maps have exactly one intersecting pair; in the outer
part all 896 maps have four pairwise skew shared lines. A PSp overlap-4
example is `[[3,1,0,0],[0,2,0,0],[2,1,3,0],[4,6,2,1]]` (det 4, c=2 square,
projective order 42, overlap 4). An outer overlap-5 witness is
`[[2,6,6,0],[0,6,0,0],[5,3,4,0],[3,0,6,1]]` (det 1, c=6 nonsquare,
projective order 16, valid 2-cover).

### 6.4 Stabilizer

16 elements in `GSp` map `Y0` onto itself; all are PSp. Projective orders:
1:1, 2:9, 4:2, 8:4. They form a group of order 16 (closure checked in Python
on the dumped matrices). Hence:

* `hist[100]=16`, not 1; `hist[100]=1` in the canonical-only slice only says
  identity is the sole normalized-lift stabilizer representative;
* left multiplication by this `H` preserves overlap and is free, explaining
  why every histogram count is divisible by 16;
* the GSp orbit has 17,287,200 distinct images; PSp orbit has 8,643,600;
  the outer coset gives the other 8,643,600 (disjoint from the PSp orbit,
  because a common image would give an outer stabilizer element).

The prior K2947/README note that 1,000 random PSp elements gave 0 stabilizing
Y0 is not evidence of trivial symmetry: 16/138,297,600 implies expected hits
about 0.0001 in 1,000 random elements. The actual PSp stabilizer has order 16.

## 7. Independent verification evidence

1. **Fresh geometry (`tools/verify_independent.py`, standard library only).**
   Rebuilds all 400 projective points of `PG(3,7)` from coordinates, all
   isotropic lines as spans of orthogonal pairs, verifies line size 8 and
   point degree 8, checks `input/frame_data.txt` and
   `input/dual_q7_m2.json` agree exactly, and verifies Y0 is a 2-cover. Log:
   `logs/independent_verify.log` (all checks pass).
2. **Prior canonical outputs.** Clean copies of `frame_search.c` and
   `frame_min_overlap2.c` compiled/run twice; stdout identical and outputs
   byte-identical to prior `output/frame_search_result.txt` and
   `output/frame_min_overlap2.txt` (SHA-256 prefixes `4C735EE4DFFA08F9...` and
   `65935771F0818E4F...`). Logs under `logs/frame_*_run*.log`.
3. **Twist table.** 216 twists classified in C and independently in Python:
   36 GSp (18 PSp/18 outer), exactly those 36 valid on Y0.
4. **Full GSp histogram determinism.** `tools/gsp_orbit_hist.c` run three
   times: 16 threads (8.56/10.29 s and 12.23 s in different runs), 8 threads
   (17.33 s), and the nonzero histogram sections hash identically
   (`EA4C25BD3FC8AEE7D7B4C312`, SHA-256 of the concatenated non-comment lines)
   for all three. Outputs `output/gsp_orbit_histogram.txt`,
   `output/gsp_orbit_histogram_run2.txt`, `output/gsp_orbit_histogram_run3.txt`.
5. **All small witnesses independently verified.** Python evaluates all 32
   overlap-2, all 256 overlap-3, all 1,792 overlap-4 and all 16 overlap-100 matrices directly from
   the coordinates: determinant nonzero, `M^T J M` scalar, all 100 images
   isotropic, 100 distinct image lines, every point degree 2, exact overlap,
   shared line configuration, PSp/outer class. All pass.
6. **Group/histogram identities.** Totals equal `|GSp image|=`
   `276,595,200`, `|PSp|=138,297,600`, outer `138,297,600`; partition
   PSp+outer=all by overlap; sum of overlaps=6,914,880,000 = 25*total (also
   exactly 25 in each class); all counts divisible by 16; `hist[100]=16`
   matches independently checked stabilizer group of order16; no overlap0/1.
7. **Disjoint full-twist search.** Canonical `frame_full.c` run twice in this
   dir: identical stdout/result `NONE tuples=1963296 twists=424071936`.
   Independent histogram also has zero overlap0.

Limits of verification: the exhaustive 7,683,200-frame/276,595,200-map
histogram itself is a C computation (`tools/gsp_orbit_hist.c`), not a
   line-by-line Python enumeration; Python independently verifies the geometry,
   twist classification, every boundary witness (all 32 ov=2, 256 ov=3, 1,792 ov=4, 16
stabilizer), and all aggregate identities. `frame_full.c` is an independent
prior implementation run on all twists for disjointness. The field and
enumeration functions in our C code are simple and audited; repeated runs with
different thread counts agree.

## 8. Reproduction

From `research/experiments/w37-frame-pgl-orbit-20261225/`:

```powershell
# canonical baseline (writes output/frame_search_result.txt and output/frame_min_overlap2.txt)
gcc -O2 -std=c99 -Wall -Wextra -o output/frame_search.exe src/frame_search.c
./output/frame_search.exe
gcc -O2 -std=c99 -Wall -Wextra -o output/frame_min_overlap2.exe src/frame_min_overlap2.c
./output/frame_min_overlap2.exe

# instrumented canonical slice (all mappedok are GSp)
gcc -O2 -std=c99 -o output/frame_min_overlap2_audit.exe tools/frame_min_overlap2_audit.c
./output/frame_min_overlap2_audit.exe

# full 216-twist disjoint search (~2 min single thread)
gcc -O3 -std=c99 -o output/frame_full_prior.exe src/frame_full_prior.c
./output/frame_full_prior.exe

# exact GSp orbit histogram (~10 s on 16 threads; needs OpenMP gcc)
gcc -O3 -march=native -fopenmp -std=c11 -o output/gsp_orbit_hist.exe tools/gsp_orbit_hist.c
./output/gsp_orbit_hist.exe input/frame_data.txt output/gsp_orbit_histogram.txt

# independent coordinate/witness/aggregate verifier
python tools/verify_independent.py
```

`output/gsp_orbit_hist.exe` also writes
`output/gsp_orbit_histogram.txt.small` (all 2,096 maps with overlap 2,3,4,100).
Temporary `.exe` binaries were removed after recording runs; rebuild with the
commands above. `logs/` contains raw stdout/stderr and copies of prior and new
result files; `output/` contains current small text outputs.

## 9. Limitations / honest claim boundary

* Everything here concerns **projective images `g(Y0)` of the one fixed
  K2903 two-cover `Y0`**, as `g` ranges over `PGL(4,7)` (equivalently the
  `GSp(4,7)` orbit).
* **Arbitrary abstract 2-covers `Z` of `W(3,7)` not projectively equivalent to
  `Y0` are not covered.** In particular this does not prove that no arbitrary
  disjoint 2-cover `Z` of `Y0` exists, nor classify all 2-covers or decide
  m=4 for Y0 (which was K2947's open question). It proves: no projective
  image of Y0 is disjoint from Y0; every projective 2-cover image has
  overlap at least 2; overlap 2 is attained by exactly 2 distinct projective
  images (32 GSp maps), inner and outer orbit distinctions as above.
* The minimum-overlap-3 statement is only a statement about the normalized
  slice of `frame_min_overlap2.c` (1,413,160 lifts); it is superseded as a
  global statement by minimum 2.
* This is a finite exhaustive computation, not a hand proof independent of
  code. Group-order counts and twist formula are structural checks, and
  boundary witnesses were re-verified in a separate Python implementation.

## 10. Suggested honest K-item wording

Japanese (draft; root should assign/update K per policy):

> W(3,7) の K2903 固定 2-cover Y0（100 直線）について、PGL(4,7) の射影写像 g
> で g(Y0) が全等方直線（従って 2-cover）になるものは、射影シンプレクティック
> 相似群 GSp(4,7) の像に一致する（有限計算: 候補枠 7,683,200、枠の 216 対角
> ツイストのうち有効は 36 で、それが GSp∩T に一致）。GSp 軌道 276,595,200 写像
> の重なり |Y0∩g(Y0)| 全分布を計算すると、最小値は 2（PSp 内 32 写像、相異なる
> 射影像 2 個）、重なり 0 と 1 は無し。外側 coset GSp\PSp の最小は 4。
> Stab_{GSp}(Y0) は位数 16（全て PSp）で、軌道の相異なる像は 17,287,200 個。
> 特に Y0 の射影像に Y0 と素なものは無い（全 216 ツイストの frame_full 検索
> NONE: 1,963,296 枠 ×216 = 424,071,936 写像）。これは Y0 の射影像に関する
> 有限計算であって、Y0 と射影同値でない任意の 2-cover Z や m=4 の存在・非存在
> は含まない。旧 frame_search.c / frame_min_overlap2.c の最小 3 は正規化切片
> （1,413,160 写像）のみの最小であり、全 PGL 像の最小ではない。

English:

> For the fixed K2903 two-cover Y0 (100 lines) of W(3,7), the projective maps
> g in PGL(4,7) with g(Y0) all isotropic (hence a 2-cover) are exactly the
> projective symplectic similitude group GSp(4,7) (image order 276,595,200).
> The exhaustive overlap distribution over this GSp orbit has minimum 2
> (32 maps, all in PSp; two distinct projective images), no overlap 0 or 1,
> and outer coset minimum 4. Stab_{GSp}(Y0) has order 16 (all in PSp), giving
> 17,287,200 distinct projective images in the orbit. In particular no
> projective image of Y0 is disjoint from Y0 (full 216-twist frame_full.c:
> NONE over 1,963,296 free frames and 424,071,936 twists). This is a finite
> computation about projective images of this fixed Y0 only; it does not
> classify arbitrary non-projective-equivalent 2-covers Z or settle m=4.
> The old canonical-only minimum 3 is only the minimum over the normalized
> slice of 1,413,160 lifts, not the global minimum.

## 11. Files

* `src/frame_search.c`, `src/frame_min_overlap2.c`, `src/frame_full_prior.c`:
  byte-identical copies of the prior untracked C sources.
* `input/frame_data.txt`, `input/dual_q7_m2.json`: copied canonical data.
* `tools/gsp_orbit_hist.c`: clean-room exhaustive GSp orbit histogram.
* `tools/frame_min_overlap2_audit.c`: canonical slice instrumented to count
  GSp membership of mappedok maps.
* `tools/verify_independent.py`: independent coordinate/witness verifier.
* `output/`: current baseline outputs, `gsp_orbit_histogram.txt` (+ run2/run3
  copies), `gsp_orbit_histogram.txt.small`, `frame_full_result.txt`.
* `logs/`: compile logs, raw run stdout/stderr, saved result copies,
  `independent_verify.log`, `gsp_orbit_hist_run1..3.log`,
  `frame_full_run1..2.log`, `frame_search_run1..2.log`,
  `frame_min_overlap2_run1..2.log`, `frame_min_overlap2_audit.log`.
