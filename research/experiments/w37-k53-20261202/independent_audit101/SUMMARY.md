# Independent audit 101 — K1515 (spread cap bound, profile rigidity, m-ovoids) and the 1,274,000 census

**Scope.** Audit of `research/knowledge/items/K1515-spread-cap-bound-and-movoids.md` (round 101) and
of the 55-point double-pencil census attributed to it (`independent_census55/`).
All code in this directory is **new**: `geom.py` builds W(3,q) from F_q^4 and the alternating form
`B(x,y) = x0y1 − x1y0 + x2y3 − x3y2`; nothing is imported from another experiment directory and no
other directory is written. No git operations, no PDF/HTML.

Files: `geom.py` (model, spreads), `dpc.py` (double-pencil S(T)), `audit_A.py` (A1–A3),
`audit_movoid.py` (A4), `census_B.py` (B), `audit_A.json`, `audit_movoid_q{3,5,7}.json`,
`census_B.json`.

---

## Verdict table

| # | Claim audited | My numbers | Verdict |
|---|---|---|---|
| A1.1 | spread cap bound `\|C∩L\| ≤ K−q²` for blocking C (via a spread through L) | 0 violations; the identity `Σ_{M∈S}(k_M−1) = K−(q²+1)` verified on real spreads through L at q=3,5,7 | **PASS** |
| A1.2 | sharpness at the known optima: max `k_L` = 2 / 4 / 6 for K = 11 / 29 / 55 | q=3: `{1:36,2:4}`, max 2 = 11−9; q=5: `{1:150,4:6}`, max 4 = 29−25; q=7: `{1:392,6:8}`, max 6 = 55−49. Attained by the defining line L in each case, and the spread through L has all other 49 (resp. 9, 24) lines with exactly 1 point | **PASS** |
| A1.3 | q=7, K=53: every line ≤ 4 | `j_L = k_L−1 ≤ K−q²−1 = 3` from A1.1; `Σ j_L = 8K−400 = 24` verified; no line can exceed 4 | **PASS** (conditional, as stated) |
| A1.4 | 24 ≤ E ≤ 48 | exhaustive over **all 61** partitions of 24 into parts ≤ 3: `E = Σ j(j+1)/2` ranges over exactly **[24, 48]** (24 from 24×1; 48 from 8×3) | **PASS** |
| A1.5 | at most 24 lines carry ≥ 2 points | max #parts over those 61 partitions = **24** | **PASS** |
| A1.6 | "376 lines have exactly 1 point" | *at least* 376, not exactly: 8 lines with k=4 also satisfies `Σ j = 24` → 392 lines with exactly 1 point | **MINOR discrepancy** (see D2) |
| A2.1 | `{k_L−1}` partitions `c = K−q²−1`, parts ≤ c | identity `Σ_{L∈S} k_L = K` holds for **every** point set and every spread (10/10 random non-blocking 53-sets pass, all with negative parts); the "parts ≤ c" half is automatic | **PASS (but vacuous — D3)** |
| A2.2 | q=7,K=53 ⟹ the k-shapes are (4), (3,2), (2,2,2) | partitions of 3 = (3),(2,1),(1,1,1) → k-shapes (4),(3,2),(2,2,2) exactly | **PASS** |
| A2.3 | 55-set: `{k_L−1}` partitions `K−q²−1` for several spreads | `c = 55−49−1 = 5` (the audit request's "= 7" is wrong, see D4). 48 (set, spread) checks over 8 different S(T) of all three histogram classes: **every** spread gives `Σ(k_L−1) = 5`, all parts in [0,5]. Observed partitions: `(5)` and `(1,4)` | **PASS** |
| A3 | `B_L = Σ_{L'~L,L'≠L} j_{L'} = (q−1)j_L + c` for **every** point set | random **non-blocking** sets: q=3 240/240, q=5 936/936, q=7 2400/2400 (set,line) checks — 0 failures; blocking 55-set: 400/400 | **PASS** (tautology confirmed) |
| A4.1 | m=0, m=8 exist | empty set, all 400 points | **PASS** |
| A4.2 | m=1 does **not** exist at odd q | HiGHS proved **infeasible** for q=3 (0.6 s) and q=5 (4.5 s); classical theorem for q=7 (the item itself asserts it) | **PASS** |
| A4.3 | m=2 exists at q=7 | **100-point 2-ovoid constructed by ILP (86.7 s)** — all 400 lines exactly 2; its 300-point complement is a **6-ovoid** (all lines exactly 6). Also constructed at q=3 (20 pts) and q=5 (52 pts) | **PASS** |
| A4.4 | m=4 exists at q=7 ("spread あたり 2^25 個") | **200-point 4-ovoid constructed by ILP in 0.2 s**, every one of 400 lines exactly 4; complement is again a 4-ovoid | **PASS** (existence); the "2^25 per spread" count is **not verified** |
| A4.5 | m=7 exists = "complement of the 50-point ovoid" | **FALSE** — complementation is an exact involution `m ↔ q+1−m`; a 350-point 7-ovoid ⟺ a 50-point 1-ovoid. No ovoid exists at odd q (item's own m=1 row). Table is internally contradictory | **FAIL (major, D1)** |
| A4.6 | "undecided only m=3 and m=5" | correct *given* m=2 and m=6; m=6 = complement of m=2 | **PASS** (conclusion), via m=2 |
| A4.7 | q=5 has 3-ovoids (cited 605,800,000) | **78-point 3-ovoid constructed and verified** at q=5 (all 156 lines exactly 3); q=3 3-ovoid proved infeasible. Existence claim **PASS** (the count 605,800,000 not re-derived — out of scope) | **PASS** (existence) |
| B.1 | 11200 collinear pairs | 400·56/2 = **11200** | **PASS** |
| B.2 | 126 = 2^7−2 S(T) per pair | verified; every pair yields **126 pairwise distinct** sets (11200/11200) | **PASS** |
| B.3 | 11200·126 = 1,411,200 triples, dedupe → **1,274,000** | **1,411,200** built, **1,274,000 distinct** | **PASS** |
| B.4 | multiplicity `{1: 1,254,400, 8: 19,600}` | exactly `{1: 1254400, 8: 19600}`; `1,254,400 + 8·19,600 = 1,411,200` | **PASS** |
| B.5 | three histogram classes | A `{1:385,3:7,4:7,6:1}` **784,000**, E=78; B `{1:385,2:7,5:7,6:1}` **470,400**, E=92; C `{1:392,6:8}` **19,600**, E=120. Every set is blocking (min k=1), `Σk = 440`, `Σh = 400` | **PASS** |
| B.6 | the 1,274,000 sets are the *same* sets as in the round-101 census | `sha256(sorted masks, 50 bytes BE) = 7c348b6f28c99b58880fee5de466205c6798d29b36cfdae3e77372225c437dbe` — **identical** to `census55.json` | **PASS** |

---

## A1 — spread cap bound

Model check first: q=3/5/7 give 40/156/400 points and the same number of lines; `|perp(p)| = 13/31/57`
= q²+q+1; spreads are exact covers by q²+1 pairwise disjoint lines (`verify_spread` asserts both).

Cap bound. `S` a spread through `L`: `Σ_{M∈S}(k_M−1) = K−(q²+1)`, and since a blocking set has
`k_M ≥ 1`, `k_L − 1 ≤ K − q² − 1`, i.e. `k_L ≤ K − q²`. Checked directly on real spreads at q=3,5,7
(the `spread(other lines all 1) = True` column): with `C = S(T)` and `L` the defining line, all other
spread lines carry exactly one point, so the bound is met with equality. Over **all** 2^q−2 members
of the family (6/30/126 sets) there is not one cap-bound violation and every member is blocking.

Sharpness at the known optima (K = q²+q−1 = 11/29/55):

| q | K | line histogram of S(T=1) | max k_L | K−q² | E |
|---|---|---|---|---|---|
| 3 | 11 | `{1:36, 2:4}` | 2 | 2 | 4 |
| 5 | 29 | `{1:150, 4:6}` | 4 | 4 | 36 |
| 7 | 55 | `{1:392, 6:8}` | 6 | 6 | 120 |

(The q=5 and q=7 rows reproduce the round-101 "repeated family" profiles `{1:150,4:6}` and
`{1:392,6:8}` — an independent confirmation of those census classes.)

q=7, K=53 consequences. `X = Σ j_L = 8K − 400 = 24`, `c = K − q² − 1 = 3`, cap bound gives
`j_L ≤ 3`. Enumerating **all** 61 multisets of parts ≤ 3 summing to 24:

* `E = Σ C(k_L,2) = Σ j_L(j_L+1)/2 ∈ [24, 48]`, both endpoints attained (24×1 → 24; 8×3 → 48) ✓
* max number of non-zero parts = 24, i.e. at most 24 lines with `k_L ≥ 2` ✓
* the remaining ≥ 376 lines have exactly one point — **"at least"**, not "exactly" (D2).

I cannot test the K=53 statements on a real 53-point blocking set (none is produced here); they are
conditional arithmetic, which is exactly what the item claims. The underlying spread identity is not
conditional: on 5 random 53-point **non-blocking** sets, `Σ_{M∈S}(k_M−1) = 3` held 5/5.

## A2 — profile rigidity

The statement is `{k_L − 1 : L ∈ S}` is a partition of `c = K − q² − 1` with parts ≤ c. The sum is
`Σ_{L∈S} k_L − (q²+1) = K − (q²+1)` because a spread partitions the point set — this is true for
**every** point set (verified: 10/10 random non-blocking 53-sets satisfy `Σ k_L = K`, all 10 have a
negative part `k_L−1 = −1`, i.e. the "partition" wording needs blocking). Non-negativity of the parts
*is* the blocking property; `parts ≤ c` is automatic for a partition of c. So the item's "rigidity"
is a restatement of `Σ_{L∈S} k_L = K` plus the cap bound (D3).

q=7, K=53: partitions of 3 into parts ≤ 3 are (3), (2,1), (1,1,1) → in k-language (4), (3,2),
(2,2,2) exactly as the item says ✓. (Again, any partition of 3 has parts ≤ 3, so this is a
tautological consequence.)

55-set: `c = 5` (see D4). 48 (set, spread) checks — 6 spreads each for T = 1,2,3,5,9,21,42,63, which
covers all three histogram classes — every spread gives `Σ(k_L−1) = 5`, parts in [0,5].
Observed partitions: `(5)` for the class-C sets (their 8 heavy lines are concurrent, so every spread
meets exactly one of them — this incidentally confirms the concurrency claim for T ∈ {1,6}) and
`(5)` or `(1,4)` for class A/B sets.

## A3 — first-moment spread double count is a tautology

Confirmed. The underlying incidence count, which also explains *why* it is a tautology: every point
`z ∉ L` is collinear with exactly one point of `L` (since `L^⊥ = L` for a Lagrangian `L` in a 4-space),
so `Σ_{L'∋p, L'≠L} …` gives `Σ_{L' meets L} k_{L'} = (q−1)k_L + K`, hence
`B_L = (q−1)k_L + K − q(q+1) = (q−1)(k_L−1) + (K−q²−1)`.

Tested on random **non-blocking** sets (sizes uniform in [1, n−1]): q=3 240 checks, q=5 936, q=7 2400
— **0 failures**; on the blocking 55-set 400/400. So no point configuration can be refuted through
spread linear combinations; only integrality/non-negativity carry information. The item is right.

## A4 — m-ovoids of W(3,7): the m=7 entry is wrong

`|C| = m(q²+1)`, and complementing a set swaps `m ↔ q+1−m`.

| q | m=0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | source |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | ✓ (0) | **✗ proved** | ✓ (20) | **✗ proved** | ✓ (40) | – | – | – | – | HiGHS infeasible 0.6 s each |
| 5 | ✓ | **✗ proved** | ✓ (52) | ✓ (78) | ✓ (104) | **✗ proved** | ✓ (=V) | – | – | HiGHS infeasible 4.5 s / 7.7 s |
| 7 | ✓ | **✗** (classical) | **✓ (100)** | open | ✓ (200) | open | **✓ (300)** | **✗** | ✓ (400) | ILP 86.7 s / 0.2 s; m=6 = complement of m=2 |

**The m=7 row (`✓`, "complement of the 50-point ovoid") is impossible.** A 350-point set meeting every
line in exactly 7 points exists **iff** its 50-point complement meets every line in exactly 1 point,
i.e. iff an ovoid of W(3,7) exists — and the item's own m=1 row says, correctly, that ovoids do not
exist for odd q. The two rows of the item's table contradict each other. The correct entry is **✗**,
and the correct justification is "complement of an ovoid, which does not exist at odd q".
The conclusion "undecided only m=3 and m=5" is nevertheless unaffected (m=7 is decided, negatively;
m=6 follows from m=2 by complementation), so this is a false cell plus a false proof, not a broken
classification.

Supporting evidence that the Ovoid-absence mechanism is real: HiGHS *proved* infeasibility of the
0/1 system `Σ_{p∈L} x_p = 1` at q=3 (0.6 s) and q=5 (4.5 s) — at q=3 the same computation also proves
"no 3-ovoid" (0.6 s), matching the item's remark that q=3 needs no computation.

m=2 at q=7: **verified**. HiGHS needed 86.7 s (the 40 s run had hit the time limit; 200 s was enough).
The witness has 100 points and every line exactly 2; its complement (300 points) has every line
exactly 6, which also settles m=6. A 100 s swap search did not reach F=0 (best F=42) — the local
search is simply weaker than the ILP here. So the item's "even m all exist" is confirmed for
m = 2, 4, 6 (m=0 and m=8 are trivial), and with m=1 ✗ and m=7 ✗ the only genuinely undecided rows
are m=3 and m=5, as the item says.

## B — the 55-point double-pencil census

All 11200 collinear pairs rebuilt from scratch; per pair `perp(x) ∩ perp(y) = L` (0 failures),
`|U| = |W| = 49`, and the U–W collinearity graph is **7 disjoint K_{7,7}** (component sizes all
(7,7), each u has exactly 7 partners; 78400 components checked). The parts are the projective lines
of the plane `perp(x) ≅ PG(2,7)` through the apex minus the apex — verified as *projective* lines
(250 pairs × 14, 0 failures); they are **not** lines of the GQ (U_t is a 7-point cap), which is worth
spelling out because "plane line" in the cited summary could be misread.

Then, exactly:

```
pairs 11200,  T per pair 126  (2^7-2),  triples 1,411,200
distinct 55-point sets 1,274,000     (all sizes 55, all blocking: min k_L = 1)
multiplicity {1: 1,254,400, 8: 19,600},  sum = 1,411,200  (identity holds)
sha256(sorted masks, 50 bytes BE) = 7c348b6f28c99b58880fee5de466205c6798d29b36cfdae3e77372225c437dbe
```

Three classes, reproduced exactly:

| class | #distinct | histogram | E | mult | per pair |
|---|---|---|---|---|---|
| A | 784,000 | `{1:385, 3:7, 4:7, 6:1}` | 78 | 1 | 70 |
| B | 470,400 | `{1:385, 2:7, 5:7, 6:1}` | 92 | 1 | 42 |
| C | 19,600 | `{1:392, 6:8}` | 120 | 8 | 14 |

Independent arithmetic cross-check of the totals by |T|: class C = |T| ∈ {1,6} → 14 per pair → 156800
triples / mult 8 = 19,600; class A = |T| ∈ {3,4} → C(7,3)+C(7,4) = 70 → 784,000 × mult 1;
class B = |T| ∈ {2,5} → 21+21 = 42 → 470,400. Total 70+42+14 = 126 ✓. This matches the computed
table without using the histogram computation at all.
`E` from the histogram agrees with the direct perp-based collinear-pair count on a 40-set sample
(0 mismatches). The SHA-256 equality is the strongest check: my 1,274,000 masks are literally the
same set as the round-101 census's.

## Discrepancies

| id | severity | where | what |
|---|---|---|---|
| D1 | **MAJOR** | K1515, m-ovoid table row `m=7`, and the sentence "m=7 は 50 点 ovoid の補集合（350 点）で存在" | An ovoid of W(3,7) does not exist (odd q; the item's own m=1 row). Complementation is an exact involution `m ↔ q+1−m`, so m=7 exists iff m=1 does. The entry must be **✗**, and the sentence is self-contradictory. The "only m=3,5 undecided" conclusion survives (m=7 decided negatively, m=6 = complement of m=2), but the table and its justification are wrong as written. |
| D2 | minor | K1515, A1 bullet "2 点以上を持つ直線は高々 24 本、376 本はちょうど 1 点" | The second half is only a lower bound ("at least 376"). E.g. 8 lines with k=4 (j=3) and 392 with k=1 is consistent with `Σj = 24`. Only "at most 24 lines with k ≥ 2" is forced. |
| D3 | minor | K1515, "profile 剛性" | The partition statement is `Σ_{L∈S} k_L = K`, true for every point set and every spread; "parts ≤ c" is automatic, so nothing is rigid. What the argument really uses is blocking ⟹ `k_L ≥ 1`. Suggest renaming to "profile identity" or stating the consequence (at most 3 lines of any spread meet a 53-set in ≥ 2 points). |
| D4 | info (audit request, not the item) | this task's wording "K − q² − 1 = 7" for the 55-set | 55 − 49 − 1 = **5** (= 55 − 50). The item's own formula `c = K − q² − 1` gives 5; all 48 (set, spread) checks give `Σ(k_L−1) = 5`. The item contains no "7". |
| D5 | info | K1515, "4-ovoid は spread あたり 2^25 個" | Not verified here (no count attempted); existence of 4-ovoids at q=7 **is** verified by a constructed 200-point witness. Existence of 2-ovoids at q=7 is verified too (100-point witness, 86.7 s); the item's 2^25 count per spread is a separate, untested claim. |
| D6 | info | `independent_census55/SUMMARY.md`, "the parts are the plane lines through the apex minus the apex" | Correct if "plane line" means a line of the projective plane `perp(x) ≅ PG(2,7)`; these are **not** lines of W(3,7) (the parts are 7-point caps). Verified as projective lines on 250 pairs, 0 failures. No error, but the wording invites the wrong reading. |

## Reproduce

```sh
python audit_A.py                          # A1-A3 (~10 s)
python audit_movoid.py --q 3 --ms 0,1,2,3,4 --time 15
python audit_movoid.py --q 5 --ms 1,2,3,4,5 --time 20
python audit_movoid.py --q 7 --ms 4 --time 40        # 4-ovoid in 0.2 s
python audit_movoid.py --q 7 --ms 2 --time 200       # 2-ovoid in 86.7 s
python census_B.py --workers 4                       # B, ~240 s wall on 4 workers
```
