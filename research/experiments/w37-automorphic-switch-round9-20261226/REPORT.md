# Round 9 — random symplectic images of both explicit a=24 trades switch tracked m4 covers into new m4 covers

**Bottom line (positive breakthrough).** A single-process randomized Sp(4,7) walk
of 100,000 images tested against every distinct cover in the maximal tracked
m4 catalog found **1,714 valid trade switches**, producing **1,670 distinct new
m4 covers = 835 complement pairs**, none of which is in the tracked catalog
(27,426 five-source closed union; also none in the enlarged 27,480-mask
superset). All 1,670 new masks verify as 200 distinct isotropic lines with
point loads `{4: 400}`. Their exact line-collinearity graph profiles form
**76 histogram classes, all new-only**: root's independent full-catalog audit
found only 383 profiles among the 27,426 closed known covers and none of the
76 new profiles matches any known profile. Thus these are not only new masks
but represent new profiles / non-isomorphic cover types relative to the
tracked catalog. **No asymmetry claim**: root's NetworkX GraphMatcher on the
original first hit found a nontrivial graph automorphism (identity plus one
moving 196 vertices and fixing 4), so at least that cover is not asymmetric.

All work here is read-only on tracked files; only NEW scratch files under
`scratch/automorphic-switch-round9/` were written. No commits, no tracked edits.

## 1. Catalog reconciliation (verified counts)

Tracked source masks were loaded from `w37-invariant-m4-census-20261226/output`
and `w37-nonsinger-m4-20261226/output`, every mask rechecked in wplane indexing
(`geometry.json` lines are identical to `wplane.build(7)["iso_lines"]`):
`200 lines`, each of the 400 points on exactly 4 chosen lines.

| Source | raw stored | closed under complement |
|---|---:|---:|
| p5_02 (fewer than 800 source rows; exact 872) | 872 | 872 (already closed) |
| p3_00 C enumerator (partial) | 2,683 | 5,366 |
| p3_01 C enumerator (partial) | 10,583 | 21,166 |
| B_pseudo MILP closed set | 10 | 10 (already closed) |
| C_outer MILP closed set | 12 | 12 (already closed) |
| **five-source closed union (expected 27,426)** | | **27,426** |

`27,426 = 872 + 5,366 + 21,166 + 10 + 12`; no overlap between the five closed
sources. Extra tracked known covers used to enlarge the test set:
`known48` from NONS cover_analysis (12 mapped Singer-invariant + 36 GSp
transports, complement-closed already) adds 48 disjoint masks;
2 zero-fixed covers (`B_pseudo_zero_fixed_parent` and complement) add 2;
the 4 `tracked_invariant` witnesses (p5/p3_00/p3_01/B) and complements add 2
masks not otherwise present (their other 6 are already in p5/B closed sets).
**Maximal loaded catalog tested = 27,480 masks** (script/npy legacy name
`catalog27426_masks.npy`). The live sweep loaded 27,478 (before complements of
the two p3 invariant witnesses were added); the final hit file was
reclassified against all 27,480: still 0 in catalog. Note round7's
`catalog_union=14,162` was raw-only for p3/B/C plus zero-fixed; round8/9 closed
sets are the correct comparison.

## 2. Trade and action verification

Both tracked a=24 trades were independently revalidated on wplane geometry:
`A`,`R` disjoint 24-line sets, each side a partial spread (pairwise disjoint
lines), equal point-incidence vector, support 192 points each covered once,
incidence histogram `{0:208,1:192}`, intersection bipartite graph 24+24,
8-regular, 192 edges, single connected component (indecomposable).
The 2,400 distinct symplectic transvections `T_{v,t}(x)=x+t<x,v>v` were
materialized as permutations of all 400 isotropic lines (asserted symplectic
and bijective); a random `g` is a length-16 product of uniformly drawn
transvections applied independently afresh to both sides of both trades.
Action and containment tests are exact; for each `(trade, side image)` the
covers containing the image are obtained by intersecting precomputed big-int
incidence bitsets over catalog cover ids, then testing the opposite side's
disjointness exactly. Identity check (no random walk): R1 is contained in one
tracked cover but A1 meets it; no valid switch at identity, consistent with
round7/8 fixed-image negatives.

## 3. Final 100,000-image sweep (`bench100k`, seed 20261226, walk 16)

100,000 random g; 1,714 valid switch events. Every event passed independent
geometry checks: image sides are still partial spreads/trade-equal, result has
200 lines and loads `{4:400}`, differs from source cover by removing the
contained image side and adding the disjoint image side.
Throughput 96/s steady state (1,041 s; verbose per-hit rewrite of the witness
file slowed later samples; no effect on search logic).

| Statistics | Count |
|---|---:|
| random images g | 100,000 |
| g with at least one side containment in any cover (R1/A1/R2/A2) | 7,671 / 7,540 / 9,494 / 9,324 |
| total cover-side containments (R1/A1/R2/A2) | 11,653 / 11,446 / 14,841 / 14,826 |
| valid switches (events) | **1,714** |
| distinct source catalog covers switched | 1,058 |
| distinct new masks | **1,670** |
| new complement pairs | **835** (every new mask's complement is also new) |
| events whose C' already in maximal catalog | **0** |

Events by trade: first a24 **998**, second a24 **716**.
By orientation: `R^g⊂C, A^g∩C=∅` → C'=(C−R^g)∪A^g : **857**;
`A^g⊂C, R^g∩C=∅` → C'=(C−A^g)∪R^g : **857** (exact complement pairing).
By primary source of the switched catalog cover: p5_closed **216**,
p3_00_closed **200**, p3_01_closed **1,122**, known48 **176**; no switch found
on B, C, zero-fixed or the extra invariant witnesses in this sample.
Event multiplicity per new mask: 1,626 masks once, 44 masks twice.

### Example canonical witness (record 0 of the gzip list)

- `Cnew_hex = 0xe7362bd14eb68e09e70b3b58d2a2fe22e69b246f2d81db5ac439cd586f2768175b9253b3ac0be2ba34d6d329348c546e463`
- `sha256_400bit = sha256:a682554cdd76cc90a48fe70b23c8d45cd4238b66501df2d11b8b2a9b439261ae`
- witness: trade 1, orientation `A_in_C`, source known48 cover
  `0x8c726abd14db68a89e70b6b68d2a2fe22e69b252dad84db4ec82fc5516da749175b92c3b9a619e4ba1cd6d629348c1c6e463`,
  g transvection index sequence
  `[1836,1136,487,1851,1031,1627,1046,1930,1344,724,2128,2164,1177,1153,1150,404]`
  (seed 20261226, walk 16), C'=(C−A^g)∪R^g.
- 200 line indices and graph profile are in the gzip JSONL; `overlap_Y0=46`
  for the canonical member and 54 for its complement.

## 4. New-cover invariants

For every one of 1,670 distinct new masks we computed, from first principles:
line-collinearity graph on the 200 chosen isotropic lines (two lines adjacent
iff they share a point): 2,400 edges, degree 24 on every vertex, 1,600
triangles; common-neighbour counts for all 2,400 adjacent pairs (always
exactly 2, histogram `{2:2400}`) and all 17,500 skew pairs (the `skew_hist` used
as profile); exact adjacency spectrum by `numpy.linalg.eigvalsh` rounded to
6 dp; `overlap_Y0=|C∩Y0|` against the tracked 100-line 2-cover; stable SHA-256
of the 400-bit mask. All values are in `profile_new_final.json` (profiles) and
the compact canonical gzip.

- **76 distinct skew common-neighbour histogram classes** among the 1,670 new
  covers. Class memberships come in equal-sized complement pairs (e.g. class 0
  has 130 masks = 65 complement pairs); complements preserve this profile.
- None matches any of the **375** stored known-cover histogram signatures
  (36 p5 + 12 p3_00 + 317 p3_01 + 10 B + 8 C classes, plus 48 known records
  with duplicates collapsed), nor any of the full-catalog classes root
  computed. Root independently reports: full closed known 27,426 covers have
  only **383** exact profiles; its 1,418-new-mask snapshot (covering all 76
  profiles) had all **76 profiles new-only with no overlap**. Our final 1,670
  masks still have exactly these 76 classes. Equal graph profile is invariant
  under graph isomorphism, so no final new cover is isomorphic to a known
  catalog cover. (A profile match would not by itself prove isomorphism; the
  absence of any match proves non-isomorphism to every profiled known cover.)
- `overlap_Y0` across final 1,670 masks: min **28**, max **72**, 39 distinct
  values; none equals 100 (no new cover equals/contains Y0 as a half).
  Root's snapshot reported range 31..69 for its subset.
- Spectrum is pure floating point diagnostic (not used for hashing).

## 5. Split status and automorphism caution

- **Splits:** this scratch did not run MILP/SAT split tests. Root independently
  ran CaDiCaL195 direct exactly-2-of-4 CNF on all unique masks of its snapshots
  (first 1,048 then 1,418) and found **UNSAT for all, 0 splits**. The final
  1,670-mask superset includes masks discovered after root's 1,418 snapshot;
  no split witness is known for any of them, but full final-1,670 SAT status is
  root's to confirm. A split would be a new 2-cover pair and must be reported
  immediately if found.
- **Do NOT claim asymmetry / trivial stabilizer.** Root's graph-automorphism
  run found a nontrivial automorphism on the original first hit cover
  (`0x1b5353...`): exactly two automorphisms, identity and one moving 196
  vertices fixing 4 (likely an involution type symmetry, possibly a conjugate
  family not stored). We did not complete a stabilizer audit of new covers.
  Claims should be limited to: new exact masks outside tracked catalog, 76
  new-only exact graph profiles, root split tests negative on tested subset.

## 6. Artifacts in this directory

- `new_covers_canonical835.jsonl.gz` — **compact deliverable**: one witness per
  complement pair (835 records): canonical/complement hex, sha256, all 200
  sorted line indices, point load property, graph edge/triangle counts,
  adjacent/skew common-neighbor histograms, profile class id, overlapY0 of
  both members, g transvection sequence, trade, orientation, source cover hex
  and source groups. Witness member is always `canonical_hex`.
- `new_covers_all1670_masks.txt.gz` — all 1,670 new 400-bit masks as hex, one
  per line (canonical then complement for each of 835 pairs).
- `final_manifest.json` — final counts, class size table, Y0 range.
- `profile_new_final.json` — full per-mask profiles including 200 spectra and
  graph histograms; `profile_final.log` summary.
- `summary_final.json` — final event aggregation and per-mask canonical event,
  multiplicities, source counts; `hits_bench100k.json.gz` — full raw 1,714
  event witnesses (gzip of original verbose hit file).
- `result_bench100k.json`, `result_identity.json` — sweep statistics/config.
- `catalog_counts.json`, `catalog_labels.json`, `trades_verified_round9.json`.
- Reproducibility code (all read-only on repo; writes only this dir):
  `catalog_round9.py` (loads/rechecks/builds closed catalog), `prep_round9.py`
  (trade verification + 2,400 transvection permutation table, ~20 s),
  `sweep_round9.py`, `analyze_hits.py`, `profile_new.py`,
  `known_hist_audit.py` (slow full-known audit variant; stopped for wrap
  because root had already completed full comparison), `finalize_round9.py`.
- Raw large `.npy` tables and intermediate snapshot files were removed after
  extraction; `.npy` tables regenerate from the two prep scripts in seconds.
  `catalog27426_masks.npy` is the legacy name for the 27,480-row array.

## 7. Reproduction outline (PowerShell, from repo root)

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python scratch/automorphic-switch-round9/catalog_round9.py
python scratch/automorphic-switch-round9/prep_round9.py
python scratch/automorphic-switch-round9/sweep_round9.py --samples 100000 --walk 16 --seed 20261226 --tag bench100k --progress 20000
python scratch/automorphic-switch-round9/analyze_hits.py --tags bench100k --out summary_final.json
python scratch/automorphic-switch-round9/profile_new.py --tag bench100k --out profile_new_final.json --spectrum-limit 0
python scratch/automorphic-switch-round9/finalize_round9.py
```
