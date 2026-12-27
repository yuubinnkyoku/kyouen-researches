# global-spreads-round30 (task-140)

Independent audit of the tracked complete W(3,7) spread census (round6) and the no-disjoint-spreads corollary.

## Verdict

**Verified, no gap in the tracked mathematical claim.**

* Tracked `w37-spread-pack-round6-20261226/exactcover_all.json`: **1,176 distinct valid spreads** (50 distinct indices each, pairwise point-disjoint, point loads exactly `{1:400}`).
* All `C(1176,2)=690,900` pairs: line-intersection histogram **`{1:176400, 8:514500}`**, **0 disjoint pairs**; every spread meets 300 others in 1 line and 875 in 8 lines.
* Clean-room geometry (`geom30.py`) equals tracked `wplane.build(7)` exactly; an independent **unrestricted** exact-cover DFS (`enumerate_spreads.py`, no root normalization/no symmetry reduction, no node cap hit) enumerates the **same 1,176 sets** with the same node count **1,425,967**; tracked-style sha256 `be36bd1ca1eaa22c99d25d5ddd59a48642823866ac0ec816246a108fd4794cbc` reproduced.
* **Explicit global transitivity** (`group_transitivity.py`): five symplectic transvections verified over all 160,000 point pairs generate a subgroup of `Sp(4,7)` whose BFS orbit of the unordered skew pair `{0,57}` is all **68,600** unordered skew pairs; hence `Sp(4,7)` and `PSp(4,7)` are transitive on them.
* **Local count / double count**: independent forced-pair DFS through `{0,57}` yields **21** spreads, equal to tracked indices `0..20` and round29's 21 cliques. Every one of the 68,600 geometric skew pairs lies in exactly 21 tracked spreads. `68,600*21/1225 = 1,176`.
* **Corollary**: a union of two spreads is a 2-cover iff the spreads are line-disjoint. Since no two spreads are disjoint, **no spread-decomposable 2-cover (or k>=2 spread packing) exists at all**. This includes any hypothetical `Y0`-disjoint 2-cover built as a spread union, and extends K3525's known-10080 negative. General non-spread-decomposable 2-covers are not ruled out.

## Evidence and files

| file | content |
|---|---|
| `REPORT.md` | full audit write-up: geometry, validity/histogram, completeness proof, group certificate, local count, corollary, nits, limits |
| `results.json` | machine-readable consolidated certificate/verdict |
| `geom30.py`, `out_geometry.json` | clean-room W(3,7) geometry and equality checks vs tracked wplane |
| `enumerate_spreads.py`, `out_enumeration.json` | independent unrestricted DFS, all 1,176 sorted spreads, nodes/time, forced-pair count 21 and sets |
| `audit_tracked.py`, `out_tracked_audit.json` | per-spread validation, hashes, all 690,900 pair histogram, per-skew-pair local counts, round29 cross-check |
| `group_transitivity.py`, `out_group_transitivity.json` | explicit transvection generators, B-preservation check, point/line/pair orbit sizes, orbit-stabilizer arithmetic |
| `compare_independent.py`, `out_comparison.json`, `out_supplemental.json` | independent vs tracked set/node/hash comparison; inspected-only summaries of CP-SAT, known_scan, K3525 round28 |
| `build_results.py` | assembles `results.json` |

## Notes / honest scope

* Tracked CP-SAT logs/results and known-10080/known_scan summaries were inspected for consistency, not rerun; they are not needed for the closure because the exhaustive enumeration plus explicit group transitivity suffices.
* Minor non-mathematical nits only: tracked REPORT's "525 KB" vs actual 464,111 bytes; sha256 wording (recorded `be36...` is the globally sorted multiset hash from `sha256_lines()`, per-spread-sorted concat would be `b4d236...`); only the 21.211s full-run log is tracked (our clean-room rerun takes 13.19s and matches nodes/sets).
* All files are new under scratch only; no commits or tracked edits. Total scratch size ~0.4 MB.

## Reproduce

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python scratch/global-spreads-round30/geom30.py
python scratch/global-spreads-round30/enumerate_spreads.py
python scratch/global-spreads-round30/audit_tracked.py
python scratch/global-spreads-round30/group_transitivity.py
python scratch/global-spreads-round30/compare_independent.py
python scratch/global-spreads-round30/build_results.py
```
