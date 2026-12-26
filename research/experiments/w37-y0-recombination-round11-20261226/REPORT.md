# task-50 REPORT — fixed-Y0 pair union and forced-hybrid recombination (round11)

Status: complete (wrapped at lead's request; no tracked edits). Negative exhaustive result over catalogs.

## 1. Inputs verified (`recon.py`, `recon.log`)

- Geometry: `research/experiments/w37-m4-local-round6-20261226/geometry.json` (400 isotropic lines, 8 points each).
- Y0: solution lines of tracked `research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json`:
  100 distinct lines, every point load exactly 2 (an m2 cover).
- Mask catalogs, each mask parsed from hex and independently checked to be a 200-line m4 cover
  (bit_count 200, all 400 point loads exactly 4):
  | tag | source | count |
  |---|---|---|
  | k | `w37-newtrades-round10-20261226/known27480_masks.txt.gz` | 27480 |
  | g | `w37-switch-closure-round10-20261226/output/gen2_unique_masks_all.txt.gz` | 11524 |
  | r | `w37-automorphic-switch-round9-20261226/output/new_covers_all1670_masks.txt.gz` | 1670 |
  | n | `scratch/trade-apply-gen2-round11/output/outside_masks.txt.gz` (r11 trade-derived236) | 236 |
- Union: 40910 masks, all distinct, pairwise set intersections 0. Every set is complement-closed within itself.
- Y0 overlap `ov` ranges: k 27..73, g 27..73, r 28..72, n 33..67; mean 50.00 for every set.
  No cover in any set contains Y0 (`ov=100` count 0). No cover contains Y0, consistent with fixed-Y0 being open.

## 2. Exhaustive OR-full pair scan (`scan_unions.py`, `scan_unions.log`)

For each cover P, `miss(P)=Y0\P`; Q is OR-full iff Q contains all lines of `miss(P)`.
We built a 40910-bit containment bitset per Y0 line and intersected the bitsets for `miss(P)` for all P;
this enumerates every OR-full Q exactly (no sampling/caps), unordered pairs once by global index.
For two 200-line covers, `P|Q=full` iff `P&Q=0` (complement). Verified wall 4.66 s.

| category | OR-full pairs | complement | genuine non-complement |
|---|---:|---:|---:|
| k-k | 13742 | 13740 | **2** |
| k-g | 45 | 0 | **45** |
| k-r | 7 | 0 | **7** |
| k-n | 0 | 0 | 0 |
| g-g | 5770 | 5762 | **8** |
| g-r | 11 | 0 | **11** |
| g-n | 0 | 0 | 0 |
| r-r | 835 | 835 | 0 |
| r-n | 0 | 0 | 0 |
| n-n | 118 | 118 | 0 |
| **total** | **20528** | **20455** | **73** |

- 20455 complement unordered pairs = 40910/2, as expected for a complement-closed union.
- 73 genuine non-complement OR-full pairs: 54 are new relative to root's prior scan (2 k-k, 45 k-g, 7 k-r),
  and the 19 root pairs are reproduced exactly (8 g-g + 11 g-r). **No OR-full genuine pair involves the r11
  trade-derived236 set** (k-n, g-n, r-n, n-n all zero); adding r11 gives no new candidates.
- Genuine pairs intersections: 24 (66 pairs), 34 (2), 38/41/43/44/56 (1 each); symmetric differences
  352 (66), 332 (2), 288/312/314/318/324 (1 each).

## 3. Component decomposition and forced-Y0 hybrid test (`decompose.py`, `decompose.log`)

Independent DSU decomposition of the line-intersection graph on P△Q (edges: lines share a point; at every
point left/right line counts equal by m4 cover balance; each component explicitly re-checked equal
point-incidence). For each component K: `pY(K)=#(Y0 in (P\Q)∩K)`, `qY(K)=#(Y0 in (Q\P)∩K)`.
A forced hybrid containing Y0 exists iff no component has both pY>0 and qY>0 (toggle qY components,
keep pY components; pY=qY=0 components free). Every constructed hybrid is checked exactly
(200 lines, loads {4:400}, contains Y0, residual R=H\Y0 100 lines loads {2:400}).

Result over all 73 genuine pairs:
- **components per pair = 1 for all 73** (min=max=1); every pair is a single connected trade-like giant component.
- **mixed components = 1 for all 73** (all components mixed); `pY_only=0`, `qY_only=0`, `free=0` for every pair.
- Component per-side sizes (each balanced left=right; total vertices = 2×): 144 (1 pair), 156 (1), 157 (1),
  159 (1), 162 (1), 166 (2), 176 (66). Max per-side 176.
- Mixed-component Y0 line counts per pair range roughly pY 27..59, qY 27..60 (both sides always present).
- **Forced-Y0 full-component hybrids valid: 0 / 73.** No `WITNESS_fixed_y0_solution.json` exists.
- Per category all pairs all-mixed: k-k 2/2, k-g 45/45, k-r 7/7, g-g 8/8, g-r 11/11.
- Root's 19 pairs (g-g, g-r) have identical single-component/mixed behavior, confirming reproduction.

Interpretation: For every one of the 73 OR-full non-complement pairs among all 40,910 covers, choosing whole
components of P△Q can only select P or Q (one component), neither of which contains Y0. Thus the Muse
forced-hybrid full-component mechanism yields nothing here.

## 4. Optional bounded generalization: balanced sub-trade MILP (`sub_trade_milp.py`, `sub_trade_milp.log`)

Because a connected component could in principle contain a proper balanced sub-trade, we also tested the
stronger relaxation for each of the 73 pairs: binary x on lines of P\Q (removed), binary y on lines of Q\P
(added), constraints incidence(x)=incidence(y) at all 400 points, x=0 for Y0 lines in P\Q (must keep),
y=1 for Y0 lines in Q\P (must add). Any feasible solution gives an exact m4 hybrid H=(P\A)∪B containing Y0.
This strictly contains full-component toggling.

- Solver: SciPy 1.18 `scipy.optimize.milp` (HiGHS), binary integrality, equality constraints, objective
  min sum(x)+sum(y); no time-limit hits: all 73 returned status 2 "(HiGHS Status 8: model_status is
  Infeasible; primal_status is None)" in 15.1 s total (max 5.05 s per pair).
- Sanity on pair 0 (`milp_diag.py`): all variables free returns optimal trivial zero trade; forcing only
  right Y0 adds reaches a full-trade incumbent (162,162) (not proof); forcing only left Y0 keep returns
  trivial zero; forcing both (the exact question) returns infeasible. So the model itself is consistent
  with the full trade and does not reject it unless the Y0 constraints are actually incompatible.
- Caveat: this is solver-reported infeasibility, not independently re-checked with a second solver;
  the CP-SAT script (`cpsat_subtrade.py`) was prepared but NOT run (lead requested wrap). It is secondary
  evidence beyond the exact combinatorial negative of Sections 2–3.

## 5. Exact scope of what is ruled out / not ruled out

Ruled out (deterministic, exhaustive):
- Any m4 cover already containing Y0 inside known27480 ∪ r9new1670 ∪ gen2new11524 ∪ r11new236.
- Any forced-Y0 hybrid built by selecting whole connected components of P△Q for any OR-full
  non-complement pair drawn from those 40,910 covers (including all known-new and new-new pairs and r11).
- No pair with r11new236 is OR-full except its 118 internal complement pairs.

Not ruled out:
- Forced-Y0 m4 covers outside these catalogs (fresh SAT/CP-SAT search).
- Multi-parent recombination using three or more covers or partial switches outside the single-pair
  balanced-trade MILP (not attempted; timebox).
- Independent confirmation of the MILP infeasibility by CP-SAT (not run).

## 6. Reproduction (PowerShell, repo root)

```powershell
python scratch/y0-recomb-round11/recon.py
python scratch/y0-recomb-round11/scan_unions.py
python scratch/y0-recomb-round11/decompose.py
python scratch/y0-recomb-round11/sub_trade_milp.py 73 30
```

No tracked files modified. All writes confined to `scratch/y0-recomb-round11/`.
