# Round30 / task-140 — independent audit of the complete W(3,7) spread census and the no-disjoint-spreads corollary

## Bottom line

**The tracked round6 claim is verified independently and no gap was found.**

* The tracked pack `exactcover_all.json` contains **1,176 distinct, valid spreads**: every record is 50 distinct line indices in `0..399`, pairwise point-disjoint, covers all 400 points and has point-load histogram exactly `{1:400}`.
* All `C(1176,2)=690,900` pairs were rechecked: line-intersection histogram **`{1:176400, 8:514500}`**, total `690,900`, **0 disjoint pairs**. Every spread meets 300 others in 1 line and 875 others in 8 lines.
* A clean-room reimplementation of W(3,7) geometry and an unrestricted exact-cover DFS **re-enumerated exactly the same 1,176 spreads** (symmetric difference 0), reproducing the same search node count **1,425,967**, with **no node cap hit** and sha256 `be36bd1ca1eaa22c99d25d5ddd59a48642823866ac0ec816246a108fd4794cbc`. The unrestricted `all` mode has no root normalization or symmetry restriction; the earlier fixed-axis slice is not the source of the global total.
* **Global transitivity is proved explicitly, not assumed**: five verified symplectic transvections `t_v(x)=x+B(x,v)v` (`v=e1,e2,e3,e4,e1+e2`) generate a subgroup of `Sp(4,7)` whose BFS orbit of the unordered skew pair `{0,57}` is **all 68,600 unordered skew pairs** of W(3,7). Hence `Sp(4,7)` and its projective image `PSp(4,7)` are transitive on unordered skew line pairs.
* **Local count 21 / double count verified**: an independent forced-pair DFS through `{0,57}` gives exactly 21 spreads, matching tracked indices `0..20` and round29's 21 cliques. Moreover, over the tracked pack, **every one of the 68,600 geometric skew pairs is contained in exactly 21 spreads** (histogram `{21:68600}`; total incidences `68,600*21 = 1,440,600 = 1176*1225`). Thus `68600*21/1225 = 1176`.
* **Corollary:** any 2-cover that is the union of two 50-line spreads would require those two spreads to be line-disjoint, so **no spread-decomposable 2-cover exists at all**. Consequently no 2-cover disjoint from `Y0` can arise as a union of two spreads either; spread-packing / four-disjoint-spreads constructions cannot produce a new 2-cover. This is consistent with, and strictly stronger than, tracked K3525's exhaustive negative for the known 10,080 covers.

Machine-readable certificate: `results.json`. Full evidence files: `out_*.json`.

## Inputs (read-only)

* `research/experiments/w37-spread-pack-round6-20261226/`: `REPORT.md`, `exactcover.py`, `common.py`, `exactcover_all.json`, `exactcover_all.log`, `exactcover_fixed.json`, `cpsat_results.json`, `known_scan.json`, CP-SAT logs.
* `research/experiments/w37-spread-cliques-round29-20261227/`: `REPORT.md`, `README.md`, `results.json`, `cliques_lines.json`.
* Tracked geometry model `research/experiments/w37-3ovoid-plane-20261205/wplane.py` (only as a cross-check target).
* Knowledge items K3529, K3525 (and K3529's links to K3390/K3527).
* `research/experiments/w37-spread-pairs-round28-20261227/results_summary.json` (K3525 summary, inspected only).

No tracked file was edited or committed; all new files are in this scratch directory.

## 1. Geometry audit (`geom30.py`, `out_geometry.json`)

The tracked solver's geometry is `wplane.build(7)`: projective points of `PG(3,7)` lexicographically canonical, symplectic form

```
B(x,y) = x0*y2 - x2*y0 + x1*y3 - x3*y1  (mod 7),
```
and isotropic lines obtained as spans of all orthogonal point pairs. `geom30.py` rebuilds this from the quadratic-form definition without importing tracked solver code:

* 400 projective points; `B(x,x)=0` all x; `|x^perp|=57`; orthogonality symmetric.
* All spans of unordered orthogonal pairs: 400 distinct projective lines, each 8 points; every line's points are mutually orthogonal (checked pairwise inside every line).
* Every point lies on 8 lines; the 8 lines through `p` partition `p^perp \ {p}`; distinct lines meet in at most one point; 8 lines per point.
* Clean-room output is **exactly equal** to tracked `wplane.build(7)` on points, ordered line list and incidence tables (`points_equal`, `lines_equal`, `through_equal`, `perp_equal` all true).

Completeness of the line model: every totally isotropic projective line is a 2-space all of whose points are mutually orthogonal; any two distinct points `x,y` on it satisfy `y in perp[x]`, and `span(x,y)` is that line. Hence iterating all unordered orthogonal pairs yields every isotropic line. The count 400 = `(q+1)(q^2+1)` matches the index of W(3,7). The line ordering used by the tracked pack is exactly the clean-room ordering, so the tracked indices can be audited directly against it.

## 2. Audit of the tracked 1,176-pack (`audit_tracked.py`, `out_tracked_audit.json`)

### 2.1 Metadata and hash

`exactcover_all.json` records `mode=all`, `node_cap=20000000`, `hit_cap=false`, `nodes=1425967`, `n_spreads_found=1176`, `all_verified_spreads=true`, `all_sizes_50=true`, `pairs_checked=690900`, `enumeration_complete=true`. Its actual length is 1,176, and the actual file size is 464,111 bytes; its recomputed file sha256 `1a9720d0bc308764aa87daf88102d92608e9e1d356a4dcb408d77776dd1f11d9` equals round29's recorded `pack_sha256` exactly.

The recorded `sha256_sorted_spreads` `be36bd1c...` is reproduced independently **only under the tracked code's actual convention**: `common.sha256_lines()` sorts its input, and `exactcover.py` passes the concatenation over sorted spreads, so the hash is over the globally sorted multiset of all 58,800 line indices joined by commas. Recomputed `be36bd1ca1eaa22c99d25d5ddd59a48642823866ac0ec816246a108fd4794cbc` matches. Hashing each spread sorted and concatenating without the global sort gives `b4d23618...`, so this is a wording nit in the tracked REPORT, not a data mismatch. The JSON's `spreads` list itself is in DFS discovery order, not lexicographically sorted; it is a set of 1,176 distinct spreads and sorting it before hashing reconciles everything.

### 2.2 Every spread valid

For all 1,176 JSON records, checked directly on clean-room geometry:

* record is a list of 50 distinct integers in `0..399`;
* 50 lines are pairwise point-disjoint (no point in two chosen lines), union has 400 points;
* point loads are exactly 400 ones: histogram `{1:400}` for every record;
* 1,176 distinct sets (no duplicates).

### 2.3 Pairwise intersections and disjoint pairs

Using 400-bit line masks, all 690,900 unordered spread pairs were checked:

| line-intersection size | number of spread pairs |
|---:|---:|
| 0 | **0** |
| 1 | 176,400 |
| 8 | 514,500 |
| any other | 0 |

Total `176,400+514,500=690,900=C(1176,2)`. Per-spread partner distribution is uniform: **300 pairs at intersection 1 and 875 pairs at intersection 8** for every spread (`300+875=1175`). No disjoint pair exists; the tracked histogram is exactly correct.

## 3. Independent complete enumeration and completeness audit (`enumerate_spreads.py`, `out_enumeration.json`, `out_comparison.json`)

Algorithm written from scratch from the definition (not copied from the tracked lane):

* State: uncovered-point bitmask `rem`, available-line bitmask `av`, chosen list.
* Start with all 400 points uncovered and all 400 lines available. **No fixed first line, no `L0/Linf`, no affine/self-adjoint map family, no symmetry breaking, no solver oracle.**
* At a node, choose any uncovered point `p` with the fewest available lines through it (MRV; tie-break lowest index). Branch over **all** available lines through `p`.
* Choosing line `L`: remove its 8 points and every line meeting `L` (including `L`). A leaf when all points covered is checked independently to be 50 distinct lines with every point load 1.

Completeness proof: any spread covers the selected point `p` by exactly one of its lines, so it continues in exactly one branch; no valid spread is pruned and each spread is generated once (no duplicates: 1,176 distinct). Safety cap 50,000,000 nodes was not reached. Search ended naturally with `hit_cap=false`.

Result:

| quantity | tracked `all` run | clean-room independent run |
|---|---:|---:|
| leaves / spreads | 1,176 | **1,176** |
| valid loads `{1:400}` | all (recorded) | all (rechecked at leaf + in audit) |
| nodes | 1,425,967 | **1,425,967** |
| node cap hit | false | false |
| seconds | 21.211 (log) / 33.647 quoted | 13.19 |
| sorted set equal to tracked pack | — | **yes, symmetric difference 0** |
| tracked-style sha256 | `be36bd1c...` | **`be36bd1c...`** |

The tracked source was audited statically as well: `exactcover.py::main` `all` branch calls `search(lm, tm, cm, collect=collect, node_cap=cap)` with default `avail=None -> (1<<NL)-1`, `want_first=False`; `search` branches over every available line at every node. No root normalization exists in the `all` path. (`fixed` mode only pins one spread to search for a partner; `all` mode does not.) The independent run's identical leaf set and identical node count confirm the tracked output was not produced by a restricted enumeration.

The earlier K3529 fixed-axis slice is only a slice, but our global enumeration does not rely on it. It is used below only as an independent local-count cross-check.

## 4. Explicit global transitivity (`group_transitivity.py`, `out_group_transitivity.json`)

For a nonzero vector `v` in `F7^4`, the symplectic transvection on raw vectors is

```
t_v(x) = x + B(x,v) v.
```

Five explicit generators: `v = (1,0,0,0)`, `(0,1,0,0)`, `(0,0,1,0)`, `(0,0,0,1)`, `(1,1,0,0)`.

Verified:

* For each generator, `B(t_v x, t_v y) == B(x,y)` (mod 7) for **all 400*400=160,000 projective point pairs** (using raw, unnormalized linear map so scalar normalization cannot obscure the test). Hence each `t_v` is in `Sp(4,7)`, and its projective action is in `PSp(4,7)`.
* Each induces a bijection of the 400 points and a permutation of the 400 isotropic lines (all images are isotropic lines). Point permutation cycle type: 57 fixed points + 49 cycles of length 7; line permutation: 8 fixed lines + 56 cycles of length 7.
* BFS under the five induced line permutations: point orbit 400; line orbit 400; **orbit of unordered pair `{0,57}` has size 68,600**, which equals the set of **all** unordered geometric skew line pairs (`400*343/2 = 68,600`). Also checked the base pair is skew.
* Therefore the explicit subgroup `<t_{e1},...,t_{e1+e2}> <= Sp(4,7)` is transitive on unordered skew line pairs; its projective image in `PSp(4,7)` is too, so all of `PSp(4,7)` is transitive.
* Orbit-stabilizer arithmetic: `|Sp(4,7)| = 7^4(7^2-1)(7^4-1) = 276,595,200`, `|PSp(4,7)| = 138,297,600`; stabilizers of an unordered skew pair would have orders 4,032 and 2,016 (both exact divisibility). These orders are consistency checks only; transitivity itself is the explicit full orbit.

No transitivity or group-order theorem is assumed for the enumeration; the group certificate is independent corroboration for the double count and for the local-count uniformity.

## 5. Local count 21 and the double count

Three independent views agree:

1. **Independent forced-pair DFS** (`enumerate_spreads.py`): forcing lines 0 and 57 (verified skew) and recursively covering the remaining points gives **21 solutions**, search exhausted (`hit_cap=false`, 25,868 nodes, 0.313 s). The 21 sets are exactly tracked indices `0..20`.
2. **Tracked round29 K3529 cross-check** (`audit_tracked.py`): `cliques_lines.json` has 21 cliques; its recorded `tracked_pack_index` values are `0..20`; each recorded 50-line set equals the corresponding tracked spread; all contain lines 0 and 57; tracked spreads containing both lines are exactly indices `0..20`. Round29's recorded exact-cover results (bitset DLX + Python bitset: 21 solutions, 25,957 nodes, 1,627 dead ends, no cap) were inspected, not re-executed. Its fixed-axis self-adjoint model is a genuinely different enumeration, and its 21 sets match ours and the pack.
3. **Uniform local counts over the entire tracked pack**: for every one of the 68,600 unordered geometric skew line pairs, the number of tracked spreads containing it is **exactly 21** (histogram `{21:68600}`, missing pairs 0, min=max=21). Total pair incidences `1,440,600 = 68,600*21 = 1,176*C(50,2)=1176*1225`. Each line occurs in exactly 147 spreads (`{147:400}`), as expected by symmetry.

By explicit transitivity (section 4), the number of spreads through a skew pair is the same for all skew pairs; the base pair has 21 from the exhaustive forced-pair search. Double counting `(spread, unordered skew pair contained in spread)`:

```
68,600 unordered skew pairs * 21 spreads each
       = 1,440,600
       = N spreads * C(50,2)=1225 skew pairs per spread
  => N = 68,600*21/1225 = 1,176.
```

This predicts the grand total independently of trusting the tracked pack; our clean-room full enumeration realizes exactly that total, and the tracked pack is set-equal to it. K3529's `21` is thus verified and its caveat ("global classification depends on tracked round6") is discharged by our clean-room rerun.

## 6. Corollary: no spread-decomposable 2-cover

Definitions: a line-side spread is 50 pairwise skew isotropic lines covering every point once (1-cover). A line-side 2-cover is 100 distinct lines with every point on exactly 2 lines.

1. Suppose `Z = S union T` where `S,T` are spreads. Each spread covers each point once. If a point `p` lay on the same line `l` for both `S` and `T`, then `l in S∩T` and in the set union `S∪T` the point `p` would be on only `l` among lines from `S∪T` contributed through `S,T`; more directly, each point's unique `S`-line and unique `T`-line are either distinct (then load 2, and `|S∩T|` misses it) or equal (then load 1). Therefore `S∪T` is a 2-cover iff `S∩T=∅` (equivalently `|S∪T|=100`). Conversely disjoint spreads give a 2-cover.
2. Our exhaustive census proves **no two distinct tracked spreads are disjoint**, and there are no spreads outside the 1,176 (clean-room complete enumeration). Hence no two spreads are disjoint in W(3,7).
3. Therefore **no 2-cover is the union of two spreads; no spread-decomposable 2-cover exists at all**, not only among known families. Also no k-packing of spreads for `k>=2` exists, and no m4 cover that is four pairwise disjoint spreads exists.
4. In particular, any 2-cover `Z` disjoint from `Y0` cannot be spread-decomposable either, so spread-union/spread-packing routes are globally closed for the `Y0` extension question. This does **not** assert nonexistence of general 2-covers (`H_A`, `H_B`, `Y0_type` exist) nor nonexistence of disjoint-from-`Y0` 2-covers made by other constructions; those remain open as before.
5. Consistency with K3525: tracked `w37-spread-pairs-round28-20261227/results_summary.json` (inspected only) records 10,080/10,080 known B-fixed covers non-bipartite, 0 internal spreads, 0 decomposable covers. Our global theorem explains and extends that finite negative. Tracked `known_scan.json` likewise records 15 valid known 2-cover instances, 0 bipartite; arithmetic sums of its groups checked (`n` sums 15,047, valid sums 15).

## 7. Audit of accompanying tracked solver claims and documentation nits

* `cpsat_results.json` and log tails agree: `k2_full_no_symmetry` INFEASIBLE wall 24.04s, branches 220,713, conflicts 53,410; `k2_x00` INFEASIBLE 11.05s; `k4_x00` INFEASIBLE 13.163s, no timeout. These were inspected in stored logs/JSON, **not rerun** by us. They are not needed for the closure: the complete enumeration plus transitivity already proves k=2 infeasible. The tracked full k=2 model is indeed unconstrained (`symmetry_x00=false`); `x[0][0]=1` only appears in the separate symmetry run, justified by line transitivity.
* `known_scan.json`/seed scan inside `scan_known.py` was inspected, not re-executed. Its totals are internally consistent; again the global corollary is stronger than testing 15 or 10,080 known covers.
* Nits (non-mathematical):
  * "525 KB" in tracked REPORT vs actual 464,111 bytes for `exactcover_all.json`.
  * Hash convention wording described in §2.1 (`be36bd1c...` is globally sorted multiset hash; concatenating per-spread-sorted lists would be `b4d23618...`).
  * Tracked REPORT mentions two runs (33.647 s, 21.211 s); only the 21.211 s log is present. Our independent rerun reproduces the node count in 13.19 s.
  * `exactcover_all.json` spread list order is DFS discovery order, not sorted; sorted comparisons/hash handle it.
* No mismatch was found in any actual spread, count, histogram, disjoint-pair count, or computed hash. No gap in the mathematical claim was found.

## 8. Limits / honest scope

* This is a reproducible finite computational certificate, not a formal Lean proof and not a re-proof of the Ball–Govaerts–Storme theorem. It confirms the tracked computational claim for q=7 directly on W(3,7) lines.
* The geometry is an independently implemented model and matches tracked `wplane` exactly; correctness rests on the stated definition of W(3,7) as all isotropic lines of the given symplectic form on PG(3,7), checked exhaustively for point pairs/spans.
* Explicit transitivity used five symplectic generators and an exhaustive BFS; the full Sp order arithmetic is a consistency check, not used to derive the orbit result.
* We did not rerun CP-SAT or the known-10080 census; neither is needed for the no-disjoint-spreads theorem. K3525 remains a tracked-input result that we inspected and reconciled with our strictly stronger global statement.
* Statements about research directions (fixed-Y0 extension etc.) are implications about spread-decomposable covers only; general asymmetric/exotic 2-cover existence is untouched.

## 9. Reproduction

From repository root in PowerShell (Python 3.12):

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python scratch/global-spreads-round30/geom30.py
python scratch/global-spreads-round30/enumerate_spreads.py
python scratch/global-spreads-round30/audit_tracked.py
python scratch/global-spreads-round30/group_transitivity.py
python scratch/global-spreads-round30/compare_independent.py
python scratch/global-spreads-round30/build_results.py
```

Total runtime is well under one minute on the present machine; scratch size is under 1 MB, far below the 100 MB limit. No tracked edits or commits were made by this task.
