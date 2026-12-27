# Round31 / task-147 — Explicit ordinary-trade catalogue from all known10080 cover differences

Date: 2026-12-27 (Asia/Tokyo).  Owner: `covertrades31`.  Scope: **new files only**
under `scratch/covertrade-catalogue-round31/` (total < 0.7 MB); no commits and no
tracked edits.  Timeboxed round; final run took ~30 s of compute.

## 1. Result in one paragraph

Every nonzero overlap value of the tracked B-fixed `known10080` 2-covers is now
backed by an explicit signed difference `d=t-s = P-N`.  The full overlap census
was independently re-enumerated with a float32 Gram matrix and reproduces
round26's histogram **exactly**: `C(10080,2)=50,798,160` unordered pairs,
nonzero overlaps `1..76` except `66,69,70,71,73,74,75` (**69 values**), counts
summing to 50,798,160.  For each of the 69 values we emit the lexicographically
first pair `(s,t)`; all 69 are distinct endpoint pairs.  For every witness
`P=t\s`, `N=s\t` are disjoint `a=100-overlap`-line sets with **identical
400-point incidence vectors**, verified both on the canonical
`quotient/common.geometry(7)` and the independent clean-room `wplane.build(7)`
geometry.  Volume ranges from **24** (overlap 76, 5712 pairs) to **99**
(overlap 1, 2688 pairs).  Of the 69 chosen representatives, **2 are
partial-spread trades** (volume 32 at overlap 68; volume 24 at overlap 76) and
**67 are nonpartial/general**.  All 69 have connected all-support and
cross-sign incidence graphs and are B-stable on both covers and both signed
sides.  None of the chosen witnesses equals the tracked explicit a24/a25/a28
trades; a25 cannot occur at all because overlap 75 has zero pairs.  These are
explicit representatives of **known pair differences** (K3522), not a new
orbit, cover, or trade-family discovery.

## 2. Definitions and why each pair difference is a genuine ordinary trade

W(3,7) has 400 points and 400 lines, each line 8 points, each point on 8 lines.
The literal tracked `orbit_closure.json["mask_hex"]` family has 10080 distinct
100-line masks, all B-fixed, each with point loads exactly 2 (`{2:400}`).
For distinct covers `s,t`, let

```
c = |s ∩ t|                (overlap; c=1..76 nonzero)
a = |t \ s| = |s \ t| = 100 - c   (volume)
P = t \ s (plus side),  N = s \ t (minus side).
N_matrix d = 0, where d = 1_P - 1_N = t - s.
```

At each point `p`,
`inc_P(p) = inc_t(p) - inc_{s∩t}(p) = 2 - inc_{s∩t}(p) = inc_N(p)`.
Thus `P,N` are two disjoint collections of `a` distinct lines with equal point
incidence: an **ordinary (simple, incidence) trade of volume `a`**.  Every
entry is genuine (`a>=24>0`), and every line is a block of size 8.  Since `P,N`
come from 2-covers, all P/N point loads are in `{0,1,2}`.  Writing
`m_k = #{points : inc_P(p)=inc_N(p)=k}` and `h_k = #{points : inc_{s∩t}(p)=k}`:

```
m0 = h2,  m1 = h1,  m2 = h0
m0 + m1 + m2 = 400,        m1 + 2*m2 = 8a
h0 + h1 + h2 = 400,        h1 + 2*h2 = 8c
```

`m2` is simultaneously the number of double-load points on each side, the
number of internal intersecting unordered line pairs in `P`, and the same in
`N`.  Both sides are partial spreads iff `m2=0` (equivalently the common lines
`s∩t` cover all 400 points; because the sides have equal loads and each side
is a simple line set, a pairwise-skew P forces pairwise-skew N and vice versa).
This is the classification used in §5.

All 69 witnesses satisfy these identities and `incP==incN` exactly; no
rounding or solver relaxation is involved.  The trade sign/orientation here is
`P=t-s` (plus), `N=s-t` (minus).

## 3. Inputs and geometry checks

Tracked read-only inputs (SHA-256 recorded in `results.json:inputs`):

| input | SHA-256 (abridged) | check |
|---|---|---|
| `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json` | `648acace…488efd` | 10080 distinct hex masks, each length 100 hex digits, popcount 100, bit indices `<400` |
| `w37-bminus-round24-20261227/out/N.npy` | `5c409e6d…7e5c8cd2` | equals canonical point×line incidence from `common.get_geom()/quotient.geometry(7)` and from clean-room `wplane.build(7)` |
| `…/H.npy` | tracked | equals canonical line intersection `(N^T N>0)-I`; each line meets 56 others; independently rebuilt from `wplane.lines_through` |
| `…/S_known.npy` | tracked | equals the 10080 orbit masks row-by-row; loads all exactly 2 |
| `…/line_perm_B.npy` | tracked | involution, 8 fixed lines `[180,186,223,241,272,290,327,333]`, all 10080 masks B-fixed |
| `w37-closest-flips-round26-20261227/histogram.txt` | `b3c2b95e…cdc03e4596` | exact match with our independently computed histogram; `results.json` nested histogram also agrees |

The canonical geometry is `quotient.geometry(7)` through `common.get_geom()`.
The independent verifier rebuilds all incidence from `wplane.build(7)`
(`iso_lines`, `lines_through`), checks it equals `common`/tracked `N,H`, and
uses only those clean-room line tuples for manual point loads and pairwise
intersection counts.

## 4. Full overlap census and explicit witness selection

A float32 Gram matrix `S S^T` of the 10080×400 incidence rows gives all
pairwise overlaps as exact integers ≤100; after removing the 10080 diagonal
entries the symmetric counts are halved.  Results (`results.json:pair_census`):

* unordered distinct pairs: **50,798,160**; histogram total 50,798,160;
* nonzero overlap values: **69**; zero-count overlaps in 1..76:
  **66,69,70,71,73,74,75**;
* min overlap **1** at 2688 pairs; max overlap **76** at 5712 pairs;
* `a=24..99`; available volumes sorted:
  `24,28,32,33,35,36,...,99` (69 values);
  missing in 24..99: **25,26,27,29,30,31,34**.

Witness selection scans rows `s_index=0,1,2,…` and takes the smallest
`t_index>s_index` for each not-yet-found overlap, so the result is deterministic
and lexicographically first.  This is only a selection rule; counts are from
the full census.  The selection took 0.003 s after the 2.6 s census.

### Overlaps ≤65 vs high overlaps

`overlap<=65` ⇔ `a>=35`.  All overlaps 1..65 occur, so **65 overlap values /
65 volume values (35..99)** are represented, with
**50,776,152 pairs = 99.9566756%** of all pairs.  Only four values exceed 65:

| overlap c | volume a | pairs |
|---:|---:|---:|
| 67 | 33 | 2688 |
| 68 | 32 | 1512 |
| 72 | 28 | 12096 |
| 76 | 24 | 5712 |
| **total** | **24,28,32,33** | **22,008 = 0.0433244%** |

The minimum-volume witness is overlap 76, `a=24`, pair `(0,2)`, 5712 pairs.
The maximum-volume witness is overlap 1, `a=99`, pair `(9,2251)`, 2688 pairs,
support size `2a=198`.

## 5. Classification and internal intersection structure of the 69 chosen witnesses

`witnesses.tsv/json` record for each witness:
`m0,m1,m2`; internal intersecting pairs in P and N; cross P–N intersecting
pairs; total support edges; all-support and cross-sign component counts;
line-level gamma degree histograms; B-stability; `common.verify` fields.
At a point of load `k` (`k=0,1,2`) on each side, all `2k` support lines through
it pairwise intersect: `C(k,2)` internal P pairs, `C(k,2)` internal N pairs,
`k^2` cross pairs.  Therefore

```
internal pairs in P = internal pairs in N = m2
cross P–N edges     = m1 + 4*m2
total support edges = 2*m2 + (m1+4*m2) = m1 + 6*m2 = 8a + 4*m2
```

All 69 satisfy these identities under direct pairwise line-intersection tests
(not only from load counts).  Both sides have identical point-load histograms
and identical total internal-edge count `m2`.  However, the **line-level**
internal degree sequences (gamma histograms) need not agree: they coincide as
histograms for 21 witnesses and differ for 48 witnesses (e.g. overlap 3:
P-side degrees `{6:6,7:12,8:79}`, N-side `{6:4,7:16,8:77}`; both sum to
`2*m2=752`).  Both histograms are stored per witness.

**Partial-spread representatives (`m2=0`): 2.**

| overlap | a | pair | pair_count | m0,m1,m2 | internal P=N | cross | total edges | structure |
|---:|---:|:---:|---:|:---:|---:|---:|---:|---|
| 68 | 32 | (0,2479) | 1512 | (144,256,0) | 0 | 256 | 256 | P and N each 32 pairwise-skew lines, partition the same 256-point support once; P–N graph 8-regular bipartite, 256 edges; B-stable partial-spread trade |
| 76 | 24 | (0,2) | 5712 | (208,192,0) | 0 | 192 | 192 | P and N each 24 pairwise-skew lines on the same 192-point support; P–N graph 8-regular, 192 edges; B-stable partial-spread trade |

**Nonpartial/general representatives (`m2>0`): 67.**  Their volumes are
`28,33,35,36,...,99`; `m2` ranges from 8 to 392.  Examples:

* overlap 72, a=28, pair `(0,27)`, pair_count 12096, `(m0,m1,m2)=(184,208,8)`,
  internal 8 per side, cross 240, total 256;
* overlap 67, a=33, pair `(11,522)`, pair_count 2688, `(150,236,14)`, internal
  14 per side, cross 292, total 320;
* overlap 1, a=99, pair `(9,2251)`, pair_count 2688, `(0,8,392)`, internal 392
  per side, cross 1576, total 2360 (largest support graph here).

For every overlap below 50 (`a>50`), `8c<400` incidences make it impossible for
the common lines to cover all points, so partial-spread sides are impossible
there; all chosen witnesses at a≥50 are indeed general.  For overlaps ≥50 both
types can in principle occur; among our single chosen representative per value,
only c=68 and c=76 are partial-spread.

## 6. Connectivity and B-stability

For each of the 69 explicit witnesses:

* **All-support intersection graph** (vertices = `P∪N`, `2a` lines; edge iff
  two lines share a point): **connected, 1 component of size `2a` in 69/69**.
* **Cross-sign graph** (only P–N intersecting pairs are edges): **connected,
  1 component of size `2a` in 69/69**.
* **B-stable**: B fixes `s`, `t`, `P`, and `N` setwise in 69/69 (signed support
  is therefore B-invariant; flipping it returns exactly the other known cover).

The build script checks connectivity by integer bitset BFS from `H`; the
independent verifier constructs NetworkX graphs from clean-room line-set
intersections and gets the same connected verdicts for both graphs on all 69.
This corroborates the selected witnesses of **K3522 / round26**, whose
exhaustive scan over all 50,798,160 pairs found both graphs connected and the
difference B-stable for every pair (and zero non-B-stable components).  We did
not rerun the full 50.8M connectivity scan; the exhaustive statement for all
pairs remains K3522, while our full re-enumeration independently confirms its
overlap counts and we explicitly check the 69 catalogue differences.

## 7. Compact explicit catalogue (the 69 selected witnesses)

`(s,t)` are indices into tracked `orbit_closure.json["mask_hex"]`; `c=overlap`,
`a=volume`; `int P=N` is the internal intersecting pair count per side (`m2`);
`cross` is P–N intersecting pairs; `edges` is total support graph edges.
Full sorted P/N line lists, hex masks and hashes are in `witnesses.tsv/json`.

| c | a | pair_count | (s,t) | (m0,m1,m2) | int P=N | cross | edges | class |
|---:|---:|---:|:---:|:---:|---:|---:|---:|:---|
| 1 | 99 | 2688 | (9,2251) | (0,8,392) | 392 | 1576 | 2360 | nonpartial/general |
| 2 | 98 | 8736 | (4,3638) | (0,16,384) | 384 | 1552 | 2320 | nonpartial/general |
| 3 | 97 | 5376 | (4,10070) | (0,24,376) | 376 | 1528 | 2280 | nonpartial/general |
| 4 | 96 | 5376 | (0,3311) | (0,32,368) | 368 | 1504 | 2240 | nonpartial/general |
| 5 | 95 | 34272 | (0,1538) | (0,40,360) | 360 | 1480 | 2200 | nonpartial/general |
| 6 | 94 | 69216 | (0,3738) | (4,40,356) | 356 | 1464 | 2176 | nonpartial/general |
| 7 | 93 | 64512 | (0,4482) | (4,48,348) | 348 | 1440 | 2136 | nonpartial/general |
| 8 | 92 | 125664 | (0,2522) | (0,64,336) | 336 | 1408 | 2080 | nonpartial/general |
| 9 | 91 | 213696 | (0,792) | (0,72,328) | 328 | 1384 | 2040 | nonpartial/general |
| 10 | 90 | 331296 | (0,809) | (2,76,322) | 322 | 1364 | 2008 | nonpartial/general |
| 11 | 89 | 428064 | (0,829) | (8,72,320) | 320 | 1352 | 1992 | nonpartial/general |
| 12 | 88 | 586656 | (0,462) | (2,92,306) | 306 | 1316 | 1928 | nonpartial/general |
| 13 | 87 | 762048 | (0,383) | (4,96,300) | 300 | 1296 | 1896 | nonpartial/general |
| 14 | 86 | 934080 | (0,403) | (4,104,292) | 292 | 1272 | 1856 | nonpartial/general |
| 15 | 85 | 1083264 | (0,95) | (2,116,282) | 282 | 1244 | 1808 | nonpartial/general |
| 16 | 84 | 1514352 | (0,64) | (8,112,280) | 280 | 1232 | 1792 | nonpartial/general |
| 17 | 83 | 1477056 | (0,53) | (8,120,272) | 272 | 1208 | 1752 | nonpartial/general |
| 18 | 82 | 1848336 | (0,141) | (6,132,262) | 262 | 1180 | 1704 | nonpartial/general |
| 19 | 81 | 1921248 | (0,16) | (10,132,258) | 258 | 1164 | 1680 | nonpartial/general |
| 20 | 80 | 2315040 | (0,51) | (4,152,244) | 244 | 1128 | 1616 | nonpartial/general |
| 21 | 79 | 2308992 | (0,119) | (6,156,238) | 238 | 1108 | 1584 | nonpartial/general |
| 22 | 78 | 2496480 | (0,88) | (14,148,238) | 238 | 1100 | 1576 | nonpartial/general |
| 23 | 77 | 2615424 | (0,68) | (10,164,226) | 226 | 1068 | 1520 | nonpartial/general |
| 24 | 76 | 2559984 | (0,21) | (14,164,222) | 222 | 1052 | 1496 | nonpartial/general |
| 25 | 75 | 2506560 | (0,15) | (10,180,210) | 210 | 1020 | 1440 | nonpartial/general |
| 26 | 74 | 2597616 | (0,42) | (14,180,206) | 206 | 1004 | 1416 | nonpartial/general |
| 27 | 73 | 2458848 | (0,22) | (20,176,204) | 204 | 992 | 1400 | nonpartial/general |
| 28 | 72 | 2428608 | (0,17) | (22,180,198) | 198 | 972 | 1368 | nonpartial/general |
| 29 | 71 | 2087232 | (0,12) | (22,188,190) | 190 | 948 | 1328 | nonpartial/general |
| 30 | 70 | 1911168 | (0,23) | (28,184,188) | 188 | 936 | 1312 | nonpartial/general |
| 31 | 69 | 1666560 | (0,41) | (26,196,178) | 178 | 908 | 1264 | nonpartial/general |
| 32 | 68 | 1700832 | (0,11) | (24,208,168) | 168 | 880 | 1216 | nonpartial/general |
| 33 | 67 | 1345344 | (0,14) | (24,216,160) | 160 | 856 | 1176 | nonpartial/general |
| 34 | 66 | 1352064 | (0,46) | (32,208,160) | 160 | 848 | 1168 | nonpartial/general |
| 35 | 65 | 958272 | (0,39) | (34,212,154) | 154 | 828 | 1136 | nonpartial/general |
| 36 | 64 | 1095360 | (0,5) | (36,216,148) | 148 | 808 | 1104 | nonpartial/general |
| 37 | 63 | 809088 | (0,4) | (42,212,146) | 146 | 796 | 1088 | nonpartial/general |
| 38 | 62 | 771792 | (0,18) | (24,256,120) | 120 | 736 | 976 | nonpartial/general |
| 39 | 61 | 633696 | (0,28) | (42,228,130) | 130 | 748 | 1008 | nonpartial/general |
| 40 | 60 | 525840 | (0,3) | (38,244,118) | 118 | 716 | 952 | nonpartial/general |
| 41 | 59 | 365568 | (0,19) | (44,240,116) | 116 | 704 | 936 | nonpartial/general |
| 42 | 58 | 363552 | (0,1) | (46,244,110) | 110 | 684 | 904 | nonpartial/general |
| 43 | 57 | 217728 | (0,52) | (46,252,102) | 102 | 660 | 864 | nonpartial/general |
| 44 | 56 | 287616 | (0,7) | (40,272,88) | 88 | 624 | 800 | nonpartial/general |
| 45 | 55 | 184800 | (0,99) | (56,248,96) | 96 | 632 | 824 | nonpartial/general |
| 46 | 54 | 160272 | (0,59) | (64,240,96) | 96 | 624 | 816 | nonpartial/general |
| 47 | 53 | 102816 | (0,256) | (70,236,94) | 94 | 612 | 800 | nonpartial/general |
| 48 | 52 | 126000 | (0,9) | (64,256,80) | 80 | 576 | 736 | nonpartial/general |
| 49 | 51 | 64512 | (0,998) | (68,256,76) | 76 | 560 | 712 | nonpartial/general |
| 50 | 50 | 67872 | (0,58) | (74,252,74) | 74 | 548 | 696 | nonpartial/general |
| 51 | 49 | 53088 | (0,36) | (78,252,70) | 70 | 532 | 672 | nonpartial/general |
| 52 | 48 | 30408 | (0,423) | (80,256,64) | 64 | 512 | 640 | nonpartial/general |
| 53 | 47 | 30912 | (4,14) | (90,244,66) | 66 | 508 | 640 | nonpartial/general |
| 54 | 46 | 28896 | (0,1438) | (92,248,60) | 60 | 488 | 608 | nonpartial/general |
| 55 | 45 | 26880 | (0,70) | (90,260,50) | 50 | 460 | 560 | nonpartial/general |
| 56 | 44 | 24864 | (0,8) | (96,256,48) | 48 | 448 | 544 | nonpartial/general |
| 57 | 43 | 22848 | (0,4176) | (96,264,40) | 40 | 424 | 504 | nonpartial/general |
| 58 | 42 | 4032 | (4,225) | (96,272,32) | 32 | 400 | 464 | nonpartial/general |
| 59 | 41 | 10752 | (7,2289) | (112,248,40) | 40 | 408 | 488 | nonpartial/general |
| 60 | 40 | 22512 | (0,30) | (112,256,32) | 32 | 384 | 448 | nonpartial/general |
| 61 | 39 | 2688 | (9,1550) | (112,264,24) | 24 | 360 | 408 | nonpartial/general |
| 62 | 38 | 2688 | (9,2503) | (128,240,32) | 32 | 368 | 432 | nonpartial/general |
| 63 | 37 | 2688 | (11,15) | (126,252,22) | 22 | 340 | 384 | nonpartial/general |
| 64 | 36 | 10080 | (7,11) | (136,240,24) | 24 | 336 | 384 | nonpartial/general |
| 65 | 35 | 1344 | (7,1132) | (140,240,20) | 20 | 320 | 360 | nonpartial/general |
| 67 | 33 | 2688 | (11,522) | (150,236,14) | 14 | 292 | 320 | nonpartial/general |
| 68 | 32 | 1512 | (0,2479) | (144,256,0) | 0 | 256 | 256 | partial-spread |
| 72 | 28 | 12096 | (0,27) | (184,208,8) | 8 | 240 | 256 | nonpartial/general |
| 76 | 24 | 5712 | (0,2) | (208,192,0) | 0 | 192 | 192 | partial-spread |

(Rows 66,69,70,71,73,74,75 are absent because those overlaps have zero pairs.)

## 8. Comparison with tracked explicit a24/a25/a28 trades

Direct set equality of our chosen witness sides `(P,N)` against every tracked
explicit trade listed below was tested in both orientations `(P,N)=(side1,side2)`
and `(P,N)=(side2,side1)`.  **No exact coincidence.**

| tracked explicit trade (in `w37-trades25-20261226/output/`) | volume | catalogue witness | result |
|---|---:|---:|---|
| `a24_normalized_hint.json` A,R (a24 first) | 24 | overlap76 `(0,2)` | distinct both orientations; max overlap of any chosen side with any tracked side = 3 |
| `a24_second_trade.json` A,R (a24 second) | 24 | overlap76 `(0,2)` | distinct both orientations; max side overlap = 4 |
| `a25_normalized_hint.json` P,N (a25 hint) | 25 | none | overlap75 pair_count=0 ⇒ no difference witness; also tracked a25 sides are maximal partial spreads not contained in any 2-cover (K3535) |
| `trades25_verified.json` T0,T1,T2 P/N (3 trades) | 25 | none | same: no overlap75 pairs at all |
| `a28_trade.json` A,R (tracked a28) | 28 | overlap72 `(0,27)` | distinct both orientations; max side overlap = 5; oriented differences P\A=26, N\R=23 |

Interpretation:

* **a25:** not merely “our chosen witness differs”; the volume-25 level has
  **zero pairs** among all 50,798,160, so no difference trade of any two known
  covers can equal a tracked a25 trade.  K3535's stronger no-2-cover-contains a25
  side result is consistent.
* **a28:** the selected a28 representative is a general trade with 8 double
  points and is not the tracked a28 A,R, which is also nonpartial (K3533).
  Both are trusted explicit a28 instances of different origin; no novelty of
  a28 trades is claimed.
* **a24:** the selected a24 representative happens to be partial-spread and is
  not literally either tracked a24 first/second file (those have overlap ≤4
  lines per side with it).  It is nevertheless a difference of two literal
  tracked known covers, already one of the 5712 pairs at overlap76 counted in
  round26/K3522; it is not claimed as a new trade existence or new orbit.  Only
  the single lex-first a24 witness was equality-tested; other overlap76 pairs
  were not exhaustively matched against the tracked a24 files.

“a24 second” also appears serialized as `a24_second_normalized_hint.json` P,N;
its sides were checked equal to `a24_second_trade.json` A,R.

## 9. Verification evidence and audit trail

`build_catalogue.py` (13.7 s):

1. rebuilds canonical geometry, checks tracked `N,H,S_known`, orbit mask sizes,
   loads, B permutation and all-mask B-fixity;
2. computes all-pair overlap Gram matrix and compares the full histogram
   dictionary to tracked `histogram.txt` (exact equality, sum 50,798,160);
3. selects the 69 lex-first pairs, reconstructs P/N masks/lists, recomputes
   canonical incidence, checks equal incidence/load relations/disjointness/
   mask relations/hashes;
4. runs tracked `common.verify(P,N)` on each witness and cross-checks its
   `ok`, `partial_spread`, `n2`, bipartite edge count, component sizes and
   gamma degree lists; checks bitset connectivity/B-stability;
5. writes `witnesses.tsv/json` and `results.json`; `build.log` is final stdout.

`verify_witnesses.py` (15.5 s, writes only `verification.json`) is deliberately
separate:

* rebuilds geometry from tracked `wplane.build(7)` and asserts equality with
  `common.get_geom()` and tracked `N.npy/H.npy`;
* parses TSV and JSON independently, checks all rows/fields are synchronized
  with `witnesses.json`, re-derives endpoints from `orbit_closure.json`, P/N
  from `t-s`/`s-t`, masks/lists/hashes from scratch;
* recomputes point loads manually from clean-room line tuples and checks
  `incP==incN`, `m_k`, `h_k` and partial/general class;
* counts every internal and cross intersecting line pair by explicit pairwise
  set intersections, checks `internalP=internalN=m2`, edge formulas, gamma
  degree histograms;
* runs `common.verify` on canonical quotient geometry again;
* builds both support graphs with NetworkX from manual adjacency and checks
  connected components sizes `[2a]`;
* checks B-stability of `s,t,P,N`, pair counts against round26 histogram and
  results, and summary totals; records hashes of the three main outputs.

Verdict: **VERIFIED 69 witnesses; overlaps 1..76 count69; partial-spread volumes
[24,32], general67; NetworkX all-support/cross-sign connected69/69; manual
incidence/edges/common.verify/hashes OK; known-trade exact matches0.**

## 10. What is new here, and honest limits

* **Not new:** the endpoint family (10080 literal B-fixed masks), the pair
  counts/overlap histogram (K3522/round26), the fact every pair difference is a
  connected B-stable signed trade (K3522), and any trade existence/orbit claim.
  The 69 witnesses are all differences of already-known covers.
* **Explicit output:** one fully specified, sorted, hash-tagged P/N witness for
  each nonzero overlap, with direct computational certificates of equal
  incidence, ordinariness, volume, classification, internal/cross counts and
  connectivity.  Of note among the selected witnesses are explicit
  **partial-spread** difference trades at volumes **32** and **24** (embedding
  in pairs of known 10080 covers), while the selected a28/a33 representatives
  are general.
* **Limits:** (i) only one lex-first representative per overlap is emitted and
  classified; the classification counts (2 partial, 67 general) are for those
  69 chosen witnesses only, not a census of all pairs at each overlap or of
  all partial/general trades; (ii) full connectivity/B-stability was checked
  explicitly for the 69 witnesses, while exhaustiveness over all 50,798,160
  pairs rests on K3522's full C++ scan (our full scan independently verifies
  the overlap counts); (iii) no conformal-subtrade search was performed on
  these general trades — connected support is incidence-graph connectivity
  only, not a claim of conformal indecomposability; (iv) coincidence checks
  cover the selected witnesses against the listed tracked explicit files, not
  all 5712 overlap76 or 12096 overlap72 pairs; (v) scratch-only, no tracked
  edits/commits, nothing here updates tracked knowledge items.
