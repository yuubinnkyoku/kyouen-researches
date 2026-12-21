# Independent audit of K1508, K1509, K1510, K1483, K1484

Audit 99 / w37-k53-20261202 / 2026-12-02.
All numbers below were recomputed from scratch with new code (`geom.py`, `run_A.py` …
`run_F.py` in this directory); no script from the audited artifacts was imported or executed.
Boards: W(3,q) from coordinates (points = 1-dim subspaces of F_q^4, B(x,y) = x0y1 − x1y0 + x2y3 − x3y2,
lines = totally isotropic 2-spaces; F_4 handled as GF(2)[t]/(t²+t+1)), plus
`research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt` for the q=5 point numbering.

Verified building blocks (all q): v = q³+q²+q+1 = 15, 40, 85, 156, 400;
number of lines = 15, 40, 85, 156, 400; each line q+1 points; each point on q+1 lines.

## PASS/FAIL table

| # | Claim (item) | Verdict | My numbers |
|---|---|---|---|
| 1a | K1508: W(3,3) has exactly 360 eleven-point blocking sets | **PASS** | 360 (complete spread census: 4^10 transversals, 720 (T,e) representations, 360 distinct sets) |
| 1b | all 360 are "double pencil" type | **PASS** | 240 pencils × 6 equality sets = 1440 incidences → exactly the same 360 sets (symmetric difference 0) |
| 1c | uniform histogram n1=36, n2=4 | **PASS** | all 360 have {1:36, 2:4}; no line with ≥3 points; point degrees all 99; 1-secant incidences 12960 = 360·36, 2-secant 1440 = 360·4 |
| 1d | each set in exactly 4 double pencils; 240·6 = 1440 = 360·4 | **PASS** | every one of the 360 is in exactly 4 pencils; incidence sum 1440 |
| 1e | K1508: W(3,4) has exactly 120 ovoids | **PASS** | 120 (exhaustive DFS over pairwise non-collinear 17-sets hitting all 85 lines); each point in 24; each ovoid has exactly 1 point on every line; 85·24 = 2040 = 120·17 |
| 1f | K1508: W(3,5) has exactly 50,700 29-point blocking sets, split 46,800 / 3,900 | **PASS (number/split)** | 2340 pencils × 30 sets = 70,200 incidences → 50,700 distinct 29-sets; 46,800 with {1:145,2:5,3:5,4:1}, 3,900 with {1:150,4:6}; E = 26 and 36. Exhaustiveness (no other type) not re-derived here (see notes) |
| 2a | K1509: one pencil perp(x): min = q²+q (q=3,5,7) | **PASS** | 12, 30, 56 |
| 2b | collinear double plane: min = q²+q−1 | **PASS** | 11, 29, 55 |
| 2c | non-collinear pair of pencils: min = q²+q | **PASS** | 12, 30, 56 (union size 22, 56, 106) |
| 2d | 3,4,5 pencils in a star: still q²+q−1 | **PASS** | q=3: 11, 11, 11 (4 centers already cover all 40 points, so any 5th adds nothing); q=5: 29, 29, 29 (unions 81, 106, 131); q=7: 55, 55, 5-pencil **timed out** (status=1 at 150 s, incumbent 55, not proven) |
| 2e | +1 outside point never lowers min (q=5 all 100, q=7 all 294) | **PASS** | q=5: forced min with z = 30 for all 100 ⇒ min(D∪{z}) = 29; q=7: forced min = 56 for all 294 ⇒ min stays 55 |
| 2f | +2 outside points do not lower it (q=5, all 4950) | **PASS** | forced min with {z1,z2} = 31 for all 4950 pairs ⇒ min stays 29 |
| 3a | K1510 edge-line lemma: q lines meeting both U and W, one per K_{q,q} | **PASS** | q=2: 2 (4 outside pts), q=3: 3 (18), q=5: 5 (100), q=7: 7 (294); each such line meets U and W in exactly 1 point, one per component |
| 3b | theorem C: q=2 f=0,1,2 → 5,6,7 | **FAIL (q=2, f=2 only)** | f=0: 5; f=1: 6 for all 4 outside points; f=2: **7 for only 2 of the 6 outside pairs, 5 for the other 4** (e.g. {9,10},{9,13},{10,14},{13,14} give 5). Note f ≤ q−1 = 1 is the theorem's own hypothesis at q=2 |
| 3c | theorem C: q=3 f=0,1,2 → 11,12,13 | **PASS** | 11; 12 for all 18 outside points; 13 for all 153 pairs |
| 3d | theorem C: q=5 f=0,1,2 → 29,30,31 | **PASS** | 29; 30 for all 100 outside points; 31 for all 4950 pairs |
| 3e | q=4 counterexample: 17-pt ovoid in no double plane, min in D = 19 | **PASS** | ovoid size 17, blocks (1 point per line); max over all 850 collinear pairs of |O∩D| = 9; min blocking inside D = 19 = q²+q−1 (global min 17) |
| 4 | K1483 numerics at q=2,3,5,7: |D| = 2q²+q+1, |U|=|W|=q², q disjoint K_{q,q}, 2^q−2 equality sets | **PASS** | |D| = 11, 22, 56, 106; |U|=|W| = 4, 9, 25, 49; components = 2, 3, 5, 7, each a full K_{q,q}; equality sets per pencil = 2, 6, 30, 126, all blocking, all of size 5, 11, 29, 55 = q²+q−1; min-vertex-cover check per K_{q,q} returns exactly 2 (whole either side) by exhaustive C(2q,q); ILP min inside D = 5, 11, 29, 55 |
| 5a | K1484: recorded 29-witness blocks | **PASS** | board.txt 156 pts/156 lines/6 per line/6 per point; W29 (29 distinct ids) blocks all 156 lines, histogram {1:145,2:5,3:5,4:1} |
| 5b | K1484: independent ILP finds min 29 (no 28-set) | see note | ILP incumbent 29 reached in 45 s but optimality not certified in budget (see "tau" section) |

## Discrepancies

1. **K1510, theorem-C table, q=2, f=2 ("7").** Not a general statement. With two forced outside
   points the minimum is **5** for 4 of the 6 outside pairs and 7 only for 2 of them
   (my pairs: {9,10}→5, {9,13}→5, {9,14}→7, {10,13}→7, {10,14}→5, {13,14}→5).
   The artifact value 7 corresponds to one specific Z (its `f2_Z = [4,14]`). Moreover theorem C is
   stated only for f ≤ q−1, i.e. f ≤ 1 at q=2, so the f=2 row at q=2 is outside the theorem's own
   hypothesis. **Severity: minor** (one table cell overstated as general; the theorem itself is unaffected).
   Also note the 5-point sets found are ovoids, not double-pencil members — consistent with K1483's
   remark that at q=2 ovoids and minimal double-pencil members coincide in size.
2. **K1509, q=3 five-pencil row.** At q=3 a line has only q+1 = 4 points, so five *distinct collinear*
   centres do not exist; the value 11 is nevertheless correct for any 5 pencils, because the 4-pencil
   star already covers all 40 points (min = τ = 11). **Severity: cosmetic** (table row is trivially right
   but the "star of 5 collinear centres" description is impossible at q=3).
3. **K1509, q=7 five-pencil cell.** Reproduced as a timeout only (150 s, HiGHS status 1, incumbent 55).
   The value 55 is an upper bound, not a proven minimum. The item already says "timeout", so no
   contradiction. **Severity: none** (informational).
4. **K1508 "exactly 50,700, all double-pencil type".** I reproduced 50,700 distinct double-pencil-type
   29-sets with exactly the two claimed histograms, but I did not independently re-derive that no other
   type exists (that needs the 76-orbit weighted spread sum, or theorem ST). The number and the split
   match exactly; the exhaustiveness is taken on trust from the item's argument. **Severity: informational.**
5. **K1484 τ=29.** The 29-witness is verified. My independent ILP finds a feasible 29-set immediately,
   but neither the plain min-cover ILP nor the spread-bounded decision ILP (`|C∩L| ≤ 3` on every line,
   `Σx ≤ 28`) closed the optimality proof inside this audit's time budget. So "τ ≥ 29" is *not*
   independently re-proved here. **Severity: informational (audit coverage, not a contradiction).**

## Notes on method

- q=3 census is exhaustive: a spread of 10 lines partitions the 40 points, every 11-point blocking set
  meets every class and therefore is T ∪ {e} with T a transversal; all 4^10 transversals and all
  admissible e were enumerated (720 representations, 360 sets).
- q=4 ovoids are exhaustive (DFS over all pairwise non-collinear 17-sets meeting every line).
- q=5 census enumerates the double-pencil equality family completely (all 2340 collinear pairs × 30
  S(T)); 70,200 incidences collapse to 50,700 distinct sets.
- q=7 double-pencil numbers were checked on 20 pencils (all give the same values), not all 11200;
  the q=7 min-inside-D ILP and all 294 +1-extensions were run in full.
- ILP = scipy.optimize.milp (HiGHS), binary variables, one coverage constraint per line.
  "D + forced outside points" is computed exactly as `min cover of D over all lines avoiding the
  forced points` + number of forced points, which is the same problem and much smaller.

## Files

`geom.py`, `run_A.py` (q=2,3,4), `run_B1.py` (q=5 census/tau/unions/edge lemma), `run_B2.py` (q=5
extensions, f=1,2), `run_C.py` (q=7), `run_D.py` (K1510 f-table q=2,3), `run_E.py` (q=2,3 unions and
edge lemma), `run_F.py` (τ=29 decision attempt); outputs `audit_A.json`, `audit_B1.json`,
`audit_B2.json`, `audit_C.json`, `audit_D.json`, `audit_E.json`, logs `B1.log`, `F.log`.
`audit_F.json` was **not** produced: the τ=29 decision ILP (every line ≤ 3, Σx ≤ 28, each of the 156
lines verified to lie in some spread) was still running when the audit time budget expired; the
verification that every line lies in a spread (1.7 s) and the encoding are in `run_F.py`.
