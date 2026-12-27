# Round 29 beyond-24 trade audit (task-137)

Date: 2026-12-27 (Asia/Tokyo). Owner: `beyond24-audit29`.
Scratch only; no tracked edits and no commits. Time-bounded audit.

## 1. Bottom line

Both tracked beyond-24 JSON objects are **genuinely valid incidence trades**, but
neither is a new trade and neither contradicts the known explicit minimum a=24.

| object | volume a | type | independent verdict | already known? |
|---|---:|---|---|---|
| `a25_normalized_hint.json` (`P`,`N`) | 25 | partial-spread / separable | **valid**, no incidence violations; sides cover the same 200 points once each; indecomposable | **yes, K3315/K3390**; solver **hint only**, Sp-normalized copy of round5 a25; not a new orbit/object |
| `a28_trade.json` (`A`,`R`) | 28 | general, **non-partial** | **valid incidence trade**, signed L1=0; only failure is `partial_spread` on each side (16 double points each) | **yes, K3390**; seedless CP-SAT FEASIBLE witness and tracked non-partial counterexample |

* `w37-trades25-20261226` README explicitly records a28 as a FEASIBLE a=28
  counterexample and a25 as the *pre-existing normalized hint* whose seeded
  solve improved objective to a=24. The tracked K3390 artifact note calls the
  a25 file round5 a25 moved by Sp so line0 is in the positive side.
* The round28 moments certificate's `partial_spread:false` for a28 is **not**
  a line-order artifact: under both independent tracked geometries the sides
  really are non-partial. It is not an invalidity of the trade.
* a25 P and N are partial spreads not contained in any of the 1176 tracked
  spreads, and not in S0 (pack index 8). Stronger exact fact: each has **zero
  candidate completion lines**, so neither can extend to *any* full spread.
  Hence the K3527 S0-contained hypothesis is not met (also 7 does not divide
  25), with no conflict.

## 2. Inputs and independent computation

Audited byte-for-byte tracked inputs (SHA-256):

| file | SHA-256 |
|---|---|
| `w37-trades25-20261226/output/a25_normalized_hint.json` | `06551a8c2f2ff90b5e11d2cd0d7f5d31b220f9a3b737105a984dec0e1a29184f` |
| `w37-trades25-20261226/output/a28_trade.json` | `6f93031c504e9744a3af32179960950afc221a8825c76ebf17f2cc65af52a4d4` |
| `w37-trade-below24-round8-20261226/a28_trade.json` (duplicate copy) | `6f93031c504e9744a3af32179960950afc221a8825c76ebf17f2cc65af52a4d4` |

`audit.py` loads **two independent tracked geometry sources**:

* `quotient.geometry(7)` from `w37-quotient-exact-20261206/quotient.py`
* `wplane.build(7)["iso_lines"]` from `w37-3ovoid-plane-20261205/wplane.py`

Their 400 lines are **order-sensitively equal**; each line has 8 distinct
points in range, 400 lines are distinct, every point lies on 8 lines, and all
79,800 line pairs meet in 0 or 1 point with histogram `{0:68600, 1:11200}`.
`common.py` from tracked `w37-trade24-census-round26-20261227` is loaded by
path and its `common.get_geom()` lines/through agree with both; its
`common.verify(P,N,...)` and swapped orientation both return `ok:true` where
applicable. In addition `audit.py` independently recomputes point incidences,
same-side intersections, cross intersections, bipartite degree lists and
connected components.

Tracked `w37-spread-pack-round6-20261226/exactcover_all.json` (SHA-256
`1a9720d0bc308764...`, recorded sorted-spreads SHA-256
`be36bd1ca1eaa22c99d25d5ddd59a48642823866ac0ec816246a108fd4794cbc`) was
reloaded: all 1,176 sets have 50 lines, each point exactly once, pairwise skew
as recorded, and are distinct. S0 is identified independently in tracked
round28 certificate as pack index 8.

## 3. a25 normalized hint: exact evidence

Source JSON keys are only `P`, `N` (no status/objective/solver metadata).
`min_trade_cpsat.py` default `--hint` is this file; hence hint means a
solver starting/valid-hint artifact, not a proof certificate. Independent
mathematics below supplies the certificate.

```
P = [0, 63, 78, 103, 112, 152, 189, 197, 207, 238, 246, 255, 277, 282, 292,
     301, 313, 329, 331, 347, 362, 365, 375, 384, 399]
N = [7, 14, 18, 26, 31, 37, 48, 53, 57, 82, 110, 183, 204, 235, 257, 275,
     284, 290, 312, 324, 334, 361, 370, 376, 379]
```

400-bit line mask (bit i = line i, printed MSB-first 100 hex digits):

* P: `80010080240008000a0002002010042000008040400000008020200000000100000000010080000040008000000000000001`
* N: `0000090402000000401001000004100800020000080000001000008000000000000000004000000400000221002084044080`

SHA-256 of compact JSON integer lists (`json.dumps(P).encode()`), matching the
convention of tracked `trades25_verified.json`:

* P: `931b11ffbc9e09b39e2d871b3e3c0f37e735bac0a1c97e83611bdbc2912d9690`
* N: `99be68fcd3e7be96e0bceef1ea27bf8920c00da3248a6ef8cd0c907dda0dd0c5`

Independent checks (all pass):

| check | P | N |
|---|---:|---:|
| size / distinct / range / sorted | 25 / true / true / true | 25 / true / true / true |
| common.verify A/R labelled sizes | 25 | 25 |
| point incidence histogram | `{0:200, 1:200}` | `{0:200, 1:200}` |
| support size | 200 | 200 |
| same-side intersecting line pairs | **0** | **0** |
| partial spread | **true** | **true** |
| cross-degree per line | all 8 | all 8 |

`P∩N=∅`, both sides cover the **same 200 points exactly once**; signed
incidence difference has L1 norm 0 on all 400 points. The P-vs-N bipartite
graph has 25+25 vertices, **200 simple edges**, every vertex degree 8, and
one connected component `[50]` with 200 edges. `common.verify` reports
`ok:true`, `equal_incidence:true`, `partial_spread:true`, `n2:0`,
`gamma_A_degrees_sorted=[0]*25`, `gamma_R_degrees_sorted=[0]*25`,
`component_sizes:[[25,25]]`, `indecomposable:true`. Thus volume a=25 is a
genuine indecomposable separable/partial-spread incidence trade. Swapped
argument order also returns `common.verify.ok:true`. **No trade violations.**

### Provenance / newness

* `w37-trades25-20261226/README.md` lines 59-76: round7 first seedless CP-SAT
  run found a28, then **a25 hint run** reached objective 48 (a=24); a24 hint
  run repeated it. Thus a25 is not the output of that run.
* `min_trade_cpsat.py` lines 4-7: supplied hint is a known a=25 trade
  normalized by random symplectic transvections, with positive line moved
  to line0 for p0=1,n0=0 normalization.
* Tracked `K3390` artifact note line 66: round5 a25 trade moved by Sp to
  normalize line0 into the positive side as hint. The file first appears in
  git commit `856f769bc5` (round7) per `git log -p`.
* Independent consistency check `provenance.py`: the hint's full 8-regular
  bipartite incidence graph is color-preserving-isomorphic (networkx VF2)
  to tracked round5 certificate trades **T0 and T1**, not T2; hint graph has
  50 vertices, 200 edges, all degrees 8. This supports the documented
  Sp-normalized round5 origin. It is not a proof of a specific Sp matrix
  (no explicit normalization matrix is tracked, and this audit did not
  reconstruct one), so provenance status is **documented known a25 image**,
  not a new a25 orbit. Those three round5 trades were already derived from
  872 p5 covers in K3315, with the certificate remaining in
  `trades25_verified.json` (T0/T1/T2 P/N hashes independently reproduced).

### Spread containment / S0 / completions

For each of P and N independently:

* contained in tracked spreads indices: `[]` (all 1,176 tested);
* contained in S0=pack index 8: `false`;
* candidate completion lines skew to all 25 lines: `[]` (count **0**);
  every one of the 400 lines meets the covered 200-point support, so a line
  skew to all 25 side lines cannot exist;
* therefore remaining 200 points have candidate-load histogram `{0:200}`,
  zero candidates cover 0 points, and no full 50-line spread completion
  exists at all.

Consequently a25 cannot satisfy one trade side contained in S0 or even
contained in a tracked spread; K3527's restricted theorem is vacuous here
(its necessary 7|a also fails for a=25, consistent as a non-contained case).
Round28 extendable-moments tracked report/certificate independently records
the same containment `[]` and partial-spread truth; our result is stronger
by computing zero candidates and adds full trade validation.

## 4. a28 trade: exact evidence and exact partial-spread violations

Source JSON has keys `A`, `R`, `status:"FEASIBLE"`, `objective:56`,
`bound:24.0`. README round7 lines 62-64 records first seedless run 180.66 s
returning FEASIBLE a=28 objective 56 against dual bound 24.0. K3390 artifact
note calls it the CP-SAT first-run a=28 witness and non-partial counterexample.
So unlike a25, this file is a **solver-found explicit witness** (already
tracked), not merely a hint; its correctness is nevertheless checked here
independently of the solver status.

```
A = [0, 3, 45, 78, 89, 98, 119, 131, 144, 151, 168, 190, 194, 210, 215, 230,
     241, 280, 286, 292, 302, 321, 324, 336, 341, 345, 357, 390]
R = [5, 7, 13, 21, 25, 32, 37, 46, 47, 53, 80, 85, 116, 130, 150, 162, 192,
     209, 213, 227, 279, 283, 303, 317, 323, 332, 349, 353]
```

400-bit line masks:

* A: `0040000000200221001200004010410000000002004000840004400001000081000800800004020040000000200000000009`
* R: `0000000000022000100820008000088000000000000800220001000000040040000400100000002100000020c021022020a0`

SHA-256 of compact JSON integer lists:

* A: `223a6c5db2becce6178b7f4e984d794bb051fcde83b5ed89de8ebcc1325b31f6`
* R: `f52a5f3efd7f8c37cda4a609c83195ea4113717ad39b20cfeeef9251ec5dbe8f`

Independent checks:

| check | A | R |
|---|---:|---:|
| size / distinct / range / sorted | 28 / true / true / true | 28 / true / true / true |
| point incidence histogram | `{0:192, 1:192, 2:16}` | `{0:192, 1:192, 2:16}` |
| support / total incidences | 208 / 224 | 208 / 224 |
| partial spread | **false** | **false** |
| points with load 2 | 16 | 16 |
| max point load | 2 | 2 |
| same-side intersecting line pairs | **16** | **16** |
| same-side internal degree histogram | `{1:24, 2:4}` | `{1:24, 2:4}` |

`A∩R=∅`; incidence vectors are identical on all 400 points
(`signed_incidence_l1=0`, 0 differing points), so `d=1_A-1_R` is a genuine
integer kernel element and **trade volume a=28**. The 16 load-2 points on
each side are each the unique intersection point of one same-side pair:

* A-side pairs `(line,line,point)`:
  `(0,3,0), (0,45,6), (3,241,74), (45,241,255), (78,390,258), (89,119,336),
  (98,230,348), (131,336,207), (144,151,79), (168,286,259), (190,194,27),
  (210,341,123), (215,302,181), (280,321,127), (292,357,357), (324,345,69)`.
* R-side pairs `(line,line,point)`:
  `(5,7,0), (13,192,27), (21,349,357), (25,209,207), (32,283,181),
  (37,332,348), (46,47,6), (53,150,127), (80,162,123), (85,279,255),
  (116,130,79), (116,303,258), (130,317,259), (213,227,74), (303,317,69),
  (323,353,336)`.
* Exact partial-spread violation on each side: those 16 points have load 2
  (not at most 1); equivalently 16 same-side intersecting pairs. The pairs
  above are exhaustive, one per double point on each side. The internal
  degree histograms are `{1:24, 2:4}` on each side (24 lines meet one
  same-side line, 4 lines meet two). The authoritative full lists and
  `common.verify` gamma degree lists are in `results/summary.json`.

`common.verify(A,R,...)` returns `ok:true`, `equal_incidence:true`,
`distinct_each:true`, `disjoint:true`, `incidence_hist:{0:192,1:192,2:16}`,
`n2:16`, `partial_spread:false`, `double_point_lines_ok:true`,
`gamma_A_matching:false`, `gamma_R_matching:false`, `bipartite_edges:256`,
`component_sizes:[[28,28]]`, `indecomposable:true`. The label
`indecomposable:true` here is just its single-component connectivity field;
for non-partial k_p=2 sides we report it as a bipartite-graph property, not
as a decomposition-irreducibility proof.

Across sides common-incidence bipartite graph has 28+28 vertices, **256
simple edges**, A degrees `{9:24,10:4}`, R degrees `{9:24,10:4}`, and one
component `[56]` with 256 edges. 256 equals `192*1^2 + 16*2^2`, consistent
with 192 load-1 points each contributing one edge and 16 load-2 points each
contributing a K(2,2) four edges. This is a valid non-partial trade, not two
disjoint partial spreads.

Containment in 1,176 tracked spreads: both A and R lists `[]`, but since the
sides are not partial spreads this is informational only; partial-spread
completion candidates are not applicable (`null`). K3527's theorem requires
a partial-spread trade side contained in S0, so it does not apply; a28 was
already the tracked counterexample to any unqualified claim that every
general trade is partial-spread/separable. The tracked round28 moments
certificate's `partial_spread:false` for both sides is therefore correct
(its support-set check also fails: 208 distinct points, not 224=8*28), not a
wrong-order flag. No contradiction with min a=24.

## 5. Other tracked >24 hints / search scope

Search was read-only: `git ls-files` for w37 paths naming a25..a30 with
trade/hint; `git grep` over w37 experiments and round26+ K items and round28
reports for a25/a26/a27/a28/a29/a30 trade/hint text; inspection of all files
in `w37-trades25-20261226/output`.

* The only explicit beyond-24 side arrays in the output directory are
  `a25_normalized_hint.json` and `a28_trade.json`. All other numeric outputs
  there concern a=24 (`a24_normalized_hint.json`, a24_second*, seeded*,
  verification logs) or the three round5 a25 certificate trades.
* `w37-trade-below24-round8-20261226/a28_trade.json` is a byte-identical
  read-only copy of the same a28; its other hint copy `a24_hint.json` equals
  the a24 first hint. No additional objects.
* No tracked explicit a=26,27,29,30,... trade certificate/hint was found.
  K3390's title/notes cover a24 and a28; K3315 covers the known a25.
  A26/a27/a29 hits in unrelated experiments (e.g. 2d diagonal chain, n11
  battery) are not W(3,7) trades.

## 6. Limits

This audit does not classify all a25 or a28 trades or prove global minimum.
It confirms two already-tracked valid witnesses. It does not reconstruct the
explicit Sp matrix mapping the normalized hint to T0/T1; provenance rests on
tracked K3390/docstring + graph-isomorphism consistency. The a25 zero-candidate
observation is exact for the listed sides only. No new object, no new K item,
no tracked edit.

## 7. Artifact index

| path | role |
|---|---|
| `README.md` | task, result, file index |
| `REPORT.md` | this report |
| `audit.py` | independent geometry/incidence/pair/bipartite/containment/`common.verify` audit |
| `provenance.py` | independent networkx color-preserving graph isomorphism vs round5 certificates |
| `make_summary.py` | builds compact `results/summary.json` |
| `audit_run.log`, `provenance_run.log` | captured run logs |
| `results/audit_results.json` | full detailed results incl. complete pair lists and `common.verify` outputs |
| `results/summary.json` | compact verdict/provenance/side arrays/hashes/masks |
| `results/a25_graph_isomorphism.json` | graph-isomorphism provenance check |
