# H-invariant (horizontal-mirror-fixed) maximal-safe census, q=6/7 on 4 x m

Date: 2026-12-05. Follows K1700 (q6 D2 orbit census) and K1701–K1703 (q7
side). Answers K1700's open point (b): the mechanism behind zero
H-invariant maximal-safe configurations in the published D2 size-2 orbit
cells.

## Reduction

H = horizontal mirror (x, y) -> (x, 3-y). An H-fixed stone set is exactly a
pair of column subsets (A, B): rows 0,3 = A, rows 1,2 = B, with

    Sigma = 2 * (|A| + |B|)   — always EVEN.

So H-fixed configs live only on even levels; this alone explains why the odd
Sigma cells of K1700's D2 table (mu+1 m=8,9; mu+2 m=7,11 at q6) contain no
H-fixed configs: none can exist, arithmetically.

Safety / maximality use the published q-levels verbatim (row cap q-1;
catalog circles >= q board points hold <= q-1 stones; E-characterization).
Circle generation is verbatim from the published engine
(`search_mu6_census.js`, git blob e6dbad579dbcc9ed3c9ddbcbc1e07930f725ea94,
threshold parameterized to q).

## Results (all finite complete censuses, every |A|,|B| <= q-1)

### q=6, m = 6..16 (`output/h_q6_m*.json`)

* Sub-wall (Sigma < 20) H-invariant maximal-safe configs: **0 for every m
  and every level** (complete enumeration).
* Wall (Sigma = 20, i.e. |A| = |B| = 5) counts: m=6,7: **0**; then
  m=8..16: **2, 69, 986, 7,765, 41,314, 170,050, 576,082, 1,688,097,
  4,414,948**.
* So at q=6 the H-invariant sector contributes to maximal-safe configs ONLY
  at the all-full wall, and only from m=8 on.

### q=7, m = 7..16 (`output/h_q7_m*.json`)

* Sub-wall H-invariant maximal-safe configs exist only for m = 7..10:
  m=7: 68 (S18:8 / S20:36 / S22:24), m=8: 143 (2/21/120), m=9: 62 (4/58),
  m=10: 6 (S22). **m >= 11: 0** (complete enumeration).
* Wall (Sigma = 24) counts m=7..16: **1, 91, 1,790, 17,033, 106,662, 505,443,
  1,959,824, 6,527,543, 19,291,133, 51,753,952**.
* Wall H-fraction vs K1701's total N(m,24): 1, 2.16e-3, 1.36e-4, 1.83e-5,
  3.61e-6, 9.07e-7, 2.69e-7, 9.00e-8, 3.32e-8, 1.33e-8 — the H-invariant
  share of the wall decays by roughly a factor 2..16 per column, super-
  exponentially in m. At m=7 the unique wall config (K1701 N(7,24)=1) IS
  the H-invariant one (A=B=0x77, all rows missing column 3).

### q=7 wall-only theorem (machine-verified; proved in K1706)

For m >= 12 every H-invariant maximal-safe config is at the wall
(Sigma = 24). Sketch: every q7 catalog circle is C_t (8 points, rows 0,3 =
{t+1,t+2}, rows 1,2 = {t,t+3}, t in [0,m-4]) — T1, re-derived from scratch;
stones on C_t = 2*(a_t + b_t) is even, so safety <=> u_t = a_t + b_t <= 3;
blocking an empty outer cell requires a type-(1,2) circle (a_t=1, b_t=2)
covering exactly that one empty; #type(1,2) <= |B| because each B-column
lies on at most 2 circles' row-1 pairs; case analysis on (|A|,|B|) then
forces m <= 11 whenever |A|+|B| <= 11. m = 7..11 are closed by the complete
sweeps (279 sub-wall witnesses, all with (|A|,|B|) in the theorem's cases).
`scripts/verify_q7_theorem.js` checks T1-T6 on every safe H-config for
m = 7..12 with 0 violations.

### q=6 catalog mechanism (why q6 has no sub-wall H configs at all)

The q6 catalog splits into:
* m-1 H-invariant circles (the C_t family including two truncated 6-point
  circles with row pattern 2,1,1,2, plus the 8-point circles): stones on an
  H-fixed config are EVEN on these, so they can never reach the odd blocker
  count 5 — they never block, never violate;
* NC-(m-1) odd 6-point circles (3 rows x 2 points + 1 empty row): the ONLY
  source of violations and the only blockers. A blocker holds 5 of its 6
  points, hence has exactly 1 empty point: **each odd blocker blocks exactly
  one cell**. This 1:1 blocking is what makes the q7-style counting argument
  almost work at q6; the degree bound it yields is too weak (average circle
  degree ~16.5 at m=16), so q6 sub-wall absence is closed by complete
  enumeration, not by a counting theorem.

### Near-miss structure (minAdd)

minAdd(level) := min over SAFE H-configs at that level of the number of
empty cells that are neither row-blocked nor circle-blocked (individually
addable cells); 0 iff a maximal config exists at that level. Full tables in
the h_q*_m*.json outputs. Two regimes are visible at every m: a sparse
regime (Sigma <= 8) where minAdd ~ 2m - Sigma/2... and a dense regime where
adding stones to the smaller side is blocked by row-cap, e.g. q6 m=12:
minAdd = 12,10,8,6,4,0 at Sigma = 10..20 (drops by exactly 2 per level:
each pair of stones row-blocks one side). At q6 m=6,7 (no wall) the best
near-miss at the top safe level still has minAdd = 2.

## Verification stack (all PASS)

1. **calib**: catalog counts equal the published lineage for all 21 (q,m)
   (`output/catalog_classification.json`); structural meta (H-invariant
   circle count = m-1 at q6, all-8-point at q7) recorded.
2. **hslow vs hfull**: a deliberately naive recount (points-list membership,
   no early exit, no precomputed arrays) reproduces every level of
   q6 m=6..12 and q7 m=7..11.
3. **Independent Python implementation** (`scripts/hmirror_indep.py`):
   circles rebuilt from scratch by exact rational circumcenters of point
   triples (Fraction arithmetic — a completely different construction from
   the published algebraic key method). Catalogs match for all 21 (q,m);
   full census matches for q6 m=6..10 and q7 m=7..10; 720 deterministic
   pseudo-random (A,B) pairs per (q,m) for q6 m=11..16 and q7 m=12..16
   classified identically (safe/maximal flags and add-lists; 0 mismatches)
   (`output/py_catalog.json`, `output/py_census.jsonl`,
   `output/py_spot_check.json`).
4. **Controls** (`output/controls.json`): the published unique q7 m=7 wall
   solution A=B=0x77 is safe+maximal with all four circles at 6 stones; the
   near-wall A=B=0x6d is safe but NOT maximal (addable at columns 1,4);
   A=B={3} is safe and far from maximal; A=B=full rows exceeds the row cap.
5. **Determinism** (`output/determinism/determinism.json`): repeated runs
   byte-identical after stripping the ms field.
6. **Published-list cross-check** (`output/published_list_crosscheck.json`):
   the four published q6 mu+1/mu+2 census lists
   (census_m6_s13: 1372 / m7_s14: 1324 / m8_s15: 1588 / m6_s14: 7066 lines)
   contain ZERO H-invariant configurations, consistent with the census.
   The two larger lists (m7_s15, m8_s16) are covered by the orbit identity.
7. **D2 orbit identity** (`output/d2_orbit_identity.json`): fixedV and
   fixedR180 counts of the general-config vr census reproduce all 8
   published K1700 D2 size-2 orbit cells exactly as (fixedV+fixedR180)/2:
   22, 27, 9, 19, 19, 230, 7, 41.

## Files

* `scripts/hmirror_engine.js` — census engine (calib / hfull / hslow /
  classify / classifybatch / vr / control).
* `scripts/verify_q7_theorem.js` — T1-T6 machine verification
  (catalog / sweep modes).
* `scripts/hmirror_indep.py` — independent Python implementation
  (catalog / census / spot / classifyfile).
* `output/h_q6_m{6..16}.json`, `output/h_q7_m{7..16}.json` — full censuses
  (per-level safe/maximal/minAdd/examples).
* `output/hslow_*.json` — naive recounts.
* `output/vr_q6_m{6..12}.json` — V-fixed / R180-fixed general censuses.
* `output/q7theorem_catalog.json`, `output/q7theorem_sweep_m{7..12}.json`.
* `output/py_*` — independent-implementation cross-checks.
* `output/spot/` — deterministic spot-check inputs/outputs (regenerable).
* `checksums.txt` — sha256 of every published file.

## Scope

All counts are finite complete enumerations (computed), m <= 16. The q7
wall-only statement for m >= 12 is a proved theorem (K1706); its q6
analogue is NOT claimed — q6 sub-wall absence is enumeration-only. The
general (non-H-fixed) q6 wall count N(m,20) remains open (K1701 flags it as
future work; the H-invariant sub-counts here are lower bounds).
