# Meta-analysis: sharpness of the maximal-parity criterion across the recorded Kyouen spectra

Experiment: `research/experiments/gq22-spread-blocking-20261201/independent_meta/`  
Date: 2026-12-01  
Criterion under test (K1298, proved): **all Grundy values are in `{0,1}` if and only if every maximal safe set has the same parity**; equivalently, *mixed* maximal parity forces some Grundy value `>= 2`.

## 0. Verdict in one paragraph

63 `(board, s)` records in the repository carry **both** a maximal-safe-size distribution and a Grundy value set (40 core: projective/affine plane s-parameter games and the Witt designs; 23 supplementary: W_11/W_12, AG(3,2)/AG(4,2), the GQ(2,2) doily and grid3x3 boards of this experiment, the Miquelian/Suzuki-Tits inversive planes and the AG(2,q) 4-concyclic games). **42 records are in cell A** (uniform parity, max Grundy <= 1) and **21 in cell B** (mixed parity, max Grundy >= 2); **cell C has 0 and cell D has 0** records. There is therefore **no counterexample and no failure** of the criterion in the recorded data. Note the logical status: K1298 *proves* the equivalence, so the expected failure count is zero; what this meta-analysis adds is (i) an audit that the recorded spectra really are consistent with it (no bookkeeping or provenance error), (ii) the list of records that cannot serve as independent evidence (theorem-derived or table-only), and (iii) the answer to the quantitative question the criterion does *not* settle: how large the Grundy values get once parity is mixed.

## 1. What counts as a record

A record is admitted only if **both** of the following are recorded:

1. the sizes of the maximal safe sets (terminal positions) and their counts;
2. the set of Grundy values occurring over all safe positions.

Every number below is re-parsed from the cited dump by `build_meta.py` (the script asserts equality with the table), so no value is transcribed by hand. Four provenance classes are distinguished:

| class | meaning |
|---|---|
| `direct` | the Grundy values come from a complete computation on the board (`SIZE`/`GRUNDY` dump, or a JSON `grundy_dist`) |
| `proved` | the Grundy values come from a proved classification. For PG(2,9) s=2 the part that matters for cell B (the *existence* of a value `>= 2`) is proved by a direct mex computation at size 6 plus full enumeration of the complete 7-arcs, i.e. independently of the criterion; only the *absence* of larger values quotes the criterion |
| `theorem` | the Grundy values were **derived from the maximal parity via the criterion itself** - circular for testing the criterion, consistency only |
| `trivial` | degenerate game (`s >= block size`), Grundy forced by the free game structure |

Maximal-size provenance is separately marked `dump` (machine-readable), `derived` (forced by other recorded numbers), or `kitem` (only in a knowledge-item table/note). Three records need the softer labels: **AG(2,9) s=2** (terminal counts only in the K1358 artifact note), **M(4) inversive s=3** (maximal count derived from `max_safe_size = min_maximal_size`), and **W_24 s=8** (table only, trivial game). **PG(2,8) s=2** is the one *circular* record: its Grundy set `{0,1}` is a consequence of even-uniform parity, not an independent computation.

## 2. Master table

`maximal sizes` lists `size (count of maximal safe sets of that size)`; `parity` is `even`/`odd` when all maximal sizes share that parity and `MIXED` otherwise. `verdict` is `ok-A` (uniform parity, max Grundy <= 1) or `ok-B` (mixed parity, max Grundy >= 2); no other verdict occurs. `ev` is the primary evidence path (all paths are listed in §7).

### 2.1 Core records (requested boards)

| board | s | points | maximal sizes | parity | Grundy set | max | verdict | ev |
|---|---:|---:|---|---|---|---:|---|---|
| PG(2,2) | 2 | 7 | 4 (7) | even | {0,1} | 1 | ok-A | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| PG(2,3) | 2 | 13 | 4 (234) | even | {0,1} | 1 | ok-A | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| PG(2,4) | 2 | 21 | 6 (168) | even | {0,1} | 1 | ok-A | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| PG(2,5) | 2 | 31 | 6 (3,100) | even | {0,1} | 1 | ok-A | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| PG(2,7) | 2 | 57 | 6 (625,632), 8 (16,758) | even | {0,1} | 1 | ok-A | `research/experiments/pg2q7-cap-game-20261125/output/grundy_pg2q7_s2.txt` |
| PG(2,8) | 2 | 73 | 6 (2,060,352), 10 (32,704) | even | {0,1} | 1 | ok-A | `research/experiments/pg2q8-cap-game-20261125/output/census_pg2q8.txt` |
| PG(2,9) | 2 | 91 | 6 (707,616), 7 (2,021,760), 8 (5,307,120), 10 (58,968) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/pg2q9-cap-game-20261125/output/census_pg2q9.txt` |
| PG(2,2) | 3 | 7 | 7 (1) | odd | {0,1} | 1 | ok-A | `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q2.txt` |
| PG(2,3) | 3 | 13 | 7 (234), 9 (13) | odd | {0,1} | 1 | ok-A | `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q3.txt` |
| PG(2,4) | 3 | 21 | 7 (360), 9 (11,480) | odd | {0,1} | 1 | ok-A | `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q4.txt` |
| PG(2,5) | 3 | 31 | 9 (93,000), 10 (248,000), 11 (65,100) | **MIXED** | {0,1,2,3,4} | 4 | ok-B | `research/experiments/s-parameter-kyouen-20261125/output/grundy_pg2q5_s3.txt` |
| PG(2,4) | 4 | 21 | 12 (280), 13 (10,080), 14 (360), 16 (21) | **MIXED** | {0,1,2,3} | 3 | ok-B | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,2) | 2 | 4 | 4 (1) | even | {0,1} | 1 | ok-A | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,3) | 2 | 9 | 4 (54) | even | {0,1} | 1 | ok-A | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,4) | 2 | 16 | 4 (120), 6 (48) | even | {0,1} | 1 | ok-A | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,4) | 3 | 16 | 8 (120), 9 (1,120) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,5) | 2 | 25 | 5 (600), 6 (1,000) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,5) | 3 | 25 | 9 (12,500), 10 (28,000), 11 (9,000) | **MIXED** | {0,1,2,3,4} | 4 | ok-B | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,5) | 4 | 25 | 14 (1,500), 15 (6,600), 16 (28,375) | **MIXED** | {0,1,2,3} | 3 | ok-B | `research/experiments/ag2q5-s4-20261128/output/gsize_ag2q5_s4.txt` |
| AG(2,7) | 2 | 49 | 6 (271,656), 7 (2,352), 8 (6,174) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q7_s2.txt` |
| AG(2,8) | 2 | 64 | 6 (959,616), 8 (20,160), 10 (12,544) | even | {0,1} | 1 | ok-A | `research/experiments/ag2q-methodology-20261129/output/grundy_ag2q8_s2.txt` |
| AG(2,9) | 2 | 81 | 6 (92), 7 (1,050), 8 (1,659), 9 (7), 10 (36) | **MIXED** | {0,1,2,3} | 3 | ok-B | `research/experiments/ag2q9-cap-game-20261128/output/ag2q9_spectrum.json` |
| W_22 | 3 | 22 | 7 (352) | odd | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w22.txt` |
| W_22 | 4 | 22 | 8 (61,050), 10 (616) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w22_s4.txt` |
| W_22 | 5 | 22 | 11 (1,344), 12 (22,176), 15 (352) | **MIXED** | {0,1,2,3} | 3 | ok-B | `research/experiments/design-kyouen-witt-20261125/output/grundy_w22_s5.txt` |
| W_23 | 1 | 23 | 1 (23) | odd | {0,1} | 1 | ok-A | `research/experiments/w23-s56-game-20261129/output/w23_s1_stats.txt` |
| W_23 | 2 | 23 | 2 (253) | even | {0,1} | 1 | ok-A | `research/experiments/w23-s56-game-20261129/output/w23_s2_stats.txt` |
| W_23 | 3 | 23 | 3 (1,771) | odd | {0,1} | 1 | ok-A | `research/experiments/w23-s56-game-20261129/output/w23_s3_stats.txt` |
| W_23 | 4 | 23 | 8 (506) | even | {0,1} | 1 | ok-A | `research/experiments/w23-s56-game-20261129/output/w23_s4_stats.txt` |
| W_23 | 5 | 23 | 9 (7,590), 11 (1,288) | odd | {0,1} | 1 | ok-A | `research/experiments/w23-s56-game-20261129/output/w23_s5_stats.txt` |
| W_23 | 6 | 23 | 12 (16,744), 16 (253) | even | {0,1} | 1 | ok-A | `research/experiments/w23-s56-game-20261129/output/w23_s6_stats.txt` |
| W_23 | 7 | 23 | 23 (1) | odd | {0,1} | 1 | ok-A | `research/experiments/w23-s56-game-20261129/output/w23_s7_stats.txt` |
| W_24 | 1 | 24 | 1 (24) | odd | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s1.txt` |
| W_24 | 2 | 24 | 2 (276) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s2.txt` |
| W_24 | 3 | 24 | 3 (2,024) | odd | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s3.txt` |
| W_24 | 4 | 24 | 4 (10,626) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s4.txt` |
| W_24 | 5 | 24 | 6 (113,344) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s5.txt` |
| W_24 | 6 | 24 | 12 (2,576) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s6.txt` |
| W_24 | 7 | 24 | 12 (1,020,096), 13 (30,912) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s7.txt` |
| W_24 | 8 | 24 | 24 (1) | even | {0,1} | 1 | ok-A | `research/knowledge/items/K1293-design-kyouen-witt.md` |

### 2.2 Supplementary records

| board | s | points | maximal sizes | parity | Grundy set | max | verdict | ev |
|---|---:|---:|---|---|---|---:|---|---|
| W_11 | 3 | 11 | 3 (165) | odd | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w11_s3.txt` |
| W_11 | 4 | 11 | 6 (66) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w11_s4.txt` |
| W_12 | 3 | 12 | 3 (220) | odd | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s3.txt` |
| W_12 | 4 | 12 | 4 (495) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s4.txt` |
| W_12 | 5 | 12 | 6 (792) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s5.txt` |
| AG(3,2) | 3 | 8 | 4 (56) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_ag32.txt` |
| AG(4,2) | 3 | 16 | 6 (448) | even | {0,1} | 1 | ok-A | `research/experiments/design-kyouen-witt-20261125/output/grundy_ag42.txt` |
| GQ(2,2) doily | 1 | 15 | 3 (20), 5 (6) | odd | {0,1} | 1 | ok-A | `research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json` |
| GQ(2,2) doily | 2 | 15 | 6 (10), 8 (60), 9 (15), 10 (6) | **MIXED** | {0,1,2,3} | 3 | ok-B | `research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json` |
| grid3x3 | 1 | 9 | 3 (6) | odd | {0,1} | 1 | ok-A | `research/experiments/gq22-spread-blocking-20261201/output/small_boards.json` |
| grid3x3 | 2 | 9 | 5 (9), 6 (6) | **MIXED** | {0,1,2,3} | 3 | ok-B | `research/experiments/gq22-spread-blocking-20261201/output/small_boards.json` |
| AG(2,3) | 1 | 9 | 1 (9) | odd | {0,1} | 1 | ok-A | `research/experiments/gq22-spread-blocking-20261201/output/small_boards.json` |
| PG(2,2) | 1 | 7 | 1 (7) | odd | {0,1} | 1 | ok-A | `research/experiments/gq22-spread-blocking-20261201/output/small_boards.json` |
| M(3) inversive | 3 | 10 | 5 (72) | odd | {0,1} | 1 | ok-A | `research/experiments/finite-field-kyouen-20261120/output/grundy_q3.txt` |
| M(4) inversive | 3 | 17 | 5 (2,040) | odd | {0,1} | 1 | ok-A | `research/experiments/finite-field-kyouen-20261120/output/inv_grundy_q34.json` |
| M(5) inversive | 3 | 26 | 5 (10,400), 6 (5,200) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/finite-field-kyouen-20261120/output/grundy_q5_recheck.txt` |
| M(7) inversive | 3 | 50 | 5 (11,760), 6 (1,254,400) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/finite-field-kyouen-20261120/output/grundy_q7.txt` |
| M(8) inversive | 3 | 65 | 5 (4,368), 6 (3,669,120), 7 (1,048,320) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/finite-field-kyouen-20261120/output/grundy_q8.txt` |
| M(9) inversive | 3 | 82 | 6 (5,667,840), 7 (9,564,480), 8 (797,040), 9 (29,520) | **MIXED** | {0,1,2,3} | 3 | ok-B | `research/experiments/finite-field-kyouen-20261120/output/grundy_q9.txt` |
| Sz(8) inversive | 3 | 65 | 5 (1,456), 6 (4,469,920), 7 (1,077,440) | **MIXED** | {0,1,2,3} | 3 | ok-B | `research/experiments/finite-field-kyouen-20261120/output/grundy_tits_q8.txt` |
| AG(2,7) circle | 3 | 49 | 5 (10,584), 6 (1,103,872) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/finite-field-kyouen-20261120/output/grundy_ag_q7.txt` |
| AG(2,8) circle | 3 | 64 | 3 (448), 6 (6,121,472), 7 (28,672), 8 (3,584) | **MIXED** | {0,1,2} | 2 | ok-B | `research/experiments/finite-field-kyouen-20261120/output/grundy_ag_q8.txt` |
| AG(2,9) circle | 3 | 81 | 3 (1,512), 6 (2,140,992), 7 (8,610,624), 8 (929,232), 9 (53,136) | **MIXED** | {0,1,2,3,4,5} | 5 | ok-B | `research/experiments/finite-field-kyouen-20261120/output/grundy_ag_q9.txt` |

## 3. The 2x2 contingency table

| | max Grundy `<= 1` | max Grundy `>= 2` |
|---|---:|---:|
| **parity-uniform** (single parity class) | **A = 42** | C = 0 |
| **parity-mixed** | D = 0 | **B = 21** |

Cell definitions: **A** = criterion's sufficient direction confirmed; **B** = criterion's necessary direction confirmed; **C** = would refute `uniform => {0,1}`; **D** = would refute `mixed => >=2`.

Breakdown:

| subset | records | A | B | C | D |
|---|---:|---:|---:|---:|---:|
| core | 40 | 29 | 11 | 0 | 0 |
| supplementary | 23 | 13 | 10 | 0 | 0 |
| all | 63 | 42 | 21 | 0 | 0 |

If the 4 degenerate (`s >= block size`, free-game) records are removed (`PG(2,2) s=3`, `AG(2,2) s=2`, `W_23 s=7`, `W_24 s=8`), the table is unchanged in shape: A = 38, B = 21, C = 0, D = 0.

**Is cell A vacuous?** No. 10 of the 42 uniform-parity records have **two or more** distinct maximal sizes, i.e. they are *not* graded and therefore exercise the sufficient direction non-trivially (the maximal sizes differ, only their parity agrees): `PG(2,7) s=2`, `PG(2,8) s=2`, `PG(2,3) s=3`, `PG(2,4) s=3`, `AG(2,4) s=2`, `AG(2,8) s=2`, `W_22 s=4`, `W_23 s=5`, `W_23 s=6`, `GQ(2,2) doily s=1`. All 21 mixed-parity records have at least two maximal sizes by definition.

If the one circular record is also removed (PG(2,8) s=2, see §4.2), A = 37, B = 21 - the shape of the table is unchanged.

## 4. Failure list

### 4.1 Genuine counterexamples

**None.** No record in the corpus has uniform maximal parity with a Grundy value `>= 2`, and none has mixed maximal parity with all Grundy values in `{0,1}`.

### 4.2 Data insufficiency / provenance caveats (not counterexamples)

| record | issue | consequence |
|---|---|---|
| PG(2,8) s=2 | no Grundy DP exists; `{0,1}` is derived from even-uniform parity via K1298 | **circular**: consistent by construction, cannot be counted as evidence |
| W_24 s=8 | maximal distribution (`24 (1)`) exists only in the K1293 table; no dump in the repo | usable only as a trivial consistency row |
| AG(2,9) s=2 | Grundy distribution is machine-readable, but the terminal counts `6:92, 7:1050, 8:1659, 9:7, 10:36` occur only in the K1358 artifact note | usable (the parity class is not in doubt) but the maximal column has no dump-level provenance |
| M(4) inversive s=3 | no maximal-by-size column; `{5: 2040}` is **derived** from `max_safe_size = min_maximal_size = 5` and the non-empty layer 5 | derived, not observed |
| the 32 records with a **single** maximal size | the hypothesis holds by *gradedness* - there is only one parity class because there is only one size | weak evidence: they exercise the sufficient direction only trivially and cannot distinguish the two directions |

**Single-size records** (hypothesis holds by gradedness): `PG(2,2) s=2`, `PG(2,3) s=2`, `PG(2,4) s=2`, `PG(2,5) s=2`, `PG(2,2) s=3`, `AG(2,2) s=2`, `AG(2,3) s=2`, `W_22 s=3`, `W_23 s=1`, `W_23 s=2`, `W_23 s=3`, `W_23 s=4`, `W_23 s=7`, `W_24 s=1`, `W_24 s=2`, `W_24 s=3`, `W_24 s=4`, `W_24 s=5`, `W_24 s=6`, `W_24 s=8`, `W_11 s=3`, `W_11 s=4`, `W_12 s=3`, `W_12 s=4`, `W_12 s=5`, `AG(3,2) s=3`, `AG(4,2) s=3`, `grid3x3 s=1`, `AG(2,3) s=1`, `PG(2,2) s=1`, `M(3) inversive s=3`, `M(4) inversive s=3`.

Records that would have been **unusable** (one column missing entirely) were excluded by construction; the corpus is unusual in that essentially every recorded spectrum publishes both columns. The only complete-table record with no dump at all is W_24 s=8.

### 4.3 Records dropped for missing columns (data insufficiency)

The following recorded spectra were **not** admitted because one of the two columns is missing - they are data gaps, not counterexamples:

| spectrum | what is recorded | what is missing |
|---|---|---|
| AG(2,3) 4-concyclic game | `safe 274`, `K = 5`, `min maximal = 5`, Grundy `{0:129, 1:145}` (`research/experiments/finite-field-kyouen-20261120/README.md`, §3 table) | the **count** of maximal 5-sets (size is known, distribution is not) |
| AG(2,5) 4-concyclic game | `safe 29,226`, `K = 6`, `min maximal = 3`, Grundy `{0:11,825, 1:9,301, 2:8,100}` (same table) | per-size maximal counts. The parity class is certainly **mixed** (a maximal 3-set and a 6-set both exist) and max Grundy is 2, so the row would land in cell B - but the size distribution is unrecorded |
| PG(2,5) s=3 blocking game | `K_3 = 11` from the ILP (`K1295`, K_3 table) | the full spectrum (no Grundy DP for q=5) |
| M(q) inversive for q >= 11 | `K` only (e.g. `K(19) = 14`, `K(17) = 13`) | any Grundy or maximal-size distribution |

Neither partial AG-circle row would change the 2x2 shape: one is a single-size (uniform) row with max Grundy 1, the other a mixed row with max Grundy 2.

## 5. What the criterion does *not* say: two sharpness caveats

### 5.1 The pointwise strengthening is false

The criterion is a statement about the **board** (equivalently, about a position together with its whole subtree). The naive pointwise reading "position S has mixed local parity => Grundy(S) >= 2" is **false**, and the corpus documents this explicitly:

* K1298 records 6,757 of 20,539 examined positions where the maximal extensions of `S` are parity-mixed yet `Grundy(S) <= 1` (its counterexample: n=5, s=2, blocks `{(0,2),(0,4),(1,2),(2,4),(1,3,4),(0,2,3,4)}`, `S = {}`, six maximal extensions of mixed parity, `Grundy(S) = 1`). The `>= 2` value appears strictly below `S`.
* The GQ(2,2) doily data of this experiment makes the same point quantitatively (§5.2): at size 4, **1,125 positions have mixed local parity yet Grundy 0**.

So the correct local statement is: *mixed local parity of S  <=>  some descendant of S has Grundy >= 2*, while `Grundy(S)` itself may be 0 or 1. In the doily at size 5 the same split shows up one level down: the 1,566 mixed-parity 5-sets carry Grundy 1 and 2, and only the 720 with Grundy 2 are witnesses of the mix.

### 5.2 Aggregate local audit (GQ(2,2) doily, the only record publishing per-size parity classes)

`doily_spectrum.json` publishes, for every size `k`, how many positions have even / odd / mixed maximal-extension parity, together with the Grundy distribution per size. Aggregated per size, "some position of size `k` has mixed local parity" should coincide with "some position of size `>= k` has Grundy `>= 2`".

| s | sizes checked | agreements |
|---|---:|---:|
| 1 | 6 | 6 |
| 2 | 11 | 11 |

GQ(2,2) s=1 detail:

| size | positions | mixed local parity | max G at size >= k | consistent |
|---:|---:|---:|---:|---|
| 0 | 1 | 0 | 1 | yes |
| 1 | 15 | 0 | 1 | yes |
| 2 | 60 | 0 | 1 | yes |
| 3 | 80 | 0 | 1 | yes |
| 4 | 30 | 0 | 1 | yes |
| 5 | 6 | 0 | 0 | yes |

GQ(2,2) s=2 detail:

| size | positions | mixed local parity | max G at size >= k | consistent |
|---:|---:|---:|---:|---|
| 0 | 1 | 1 | 3 | yes |
| 1 | 15 | 15 | 3 | yes |
| 2 | 105 | 105 | 3 | yes |
| 3 | 440 | 440 | 3 | yes |
| 4 | 1,185 | 1,125 | 3 | yes |
| 5 | 2,058 | 1,566 | 3 | yes |
| 6 | 2,215 | 1,020 | 3 | yes |
| 7 | 1,380 | 240 | 2 | yes |
| 8 | 465 | 0 | 1 | yes |
| 9 | 75 | 0 | 1 | yes |
| 10 | 6 | 0 | 0 | yes |

This is an *aggregate* check (the dumps do not record per-position subtrees), but it is strictly finer than the board-level table: it confirms the local form at every intermediate size, including sizes where local parity is uniform although the board as a whole is mixed.

## 6. Max Grundy versus the number of distinct maximal sizes

### 6.1 Grouped by number of distinct maximal sizes

| distinct maximal sizes | records | parity-uniform | parity-mixed | max G (uniform) | max G (mixed) | mixed max-G values |
|---:|---:|---:|---:|---:|---:|---|
| 1 | 32 | 32 | 0 | 1 | - | - |
| 2 | 16 | 9 | 7 | 1 | 3 | [2, 2, 2, 2, 2, 2, 3] |
| 3 | 8 | 1 | 7 | 1 | 4 | [2, 2, 3, 3, 3, 4, 4] |
| 4 | 5 | 0 | 5 | - | 3 | [2, 2, 3, 3, 3] |
| 5 | 2 | 0 | 2 | - | 5 | [3, 5] |

Reading: **a wider maximal-size spread does not by itself raise the Grundy values.** The widest uniform-parity records have several maximal sizes and still max out at 1:

| board | s | maximal sizes | distinct | spread | max G |
|---|---:|---|---:|---:|---:|
| AG(2,8) | 2 | 6 (959,616), 8 (20,160), 10 (12,544) | 3 | 4 | 1 |
| PG(2,8) | 2 | 6 (2,060,352), 10 (32,704) | 2 | 4 | 1 |
| W_23 | 6 | 12 (16,744), 16 (253) | 2 | 4 | 1 |
| AG(2,4) | 2 | 4 (120), 6 (48) | 2 | 2 | 1 |
| GQ(2,2) doily | 1 | 3 (20), 5 (6) | 2 | 2 | 1 |
| PG(2,3) | 3 | 7 (234), 9 (13) | 2 | 2 | 1 |
| PG(2,4) | 3 | 7 (360), 9 (11,480) | 2 | 2 | 1 |
| PG(2,7) | 2 | 6 (625,632), 8 (16,758) | 2 | 2 | 1 |
| W_22 | 4 | 8 (61,050), 10 (616) | 2 | 2 | 1 |
| W_23 | 5 | 9 (7,590), 11 (1,288) | 2 | 2 | 1 |

Conversely, mixed parity already produces `>= 2` with as few as **two** maximal sizes (e.g. AG(2,4) s=3 at 8/9, AG(2,5) s=2 at 5/6, W_24 s=7 at 12/13, M(5) at 5/6), so the number of sizes is neither necessary nor sufficient for a large Grundy value.

### 6.2 Among mixed-parity records

| board | s | maximal sizes | distinct | spread | max G |
|---|---:|---|---:|---:|---:|
| AG(2,4) | 3 | 8 (120), 9 (1,120) | 2 | 1 | 2 |
| AG(2,5) | 2 | 5 (600), 6 (1,000) | 2 | 1 | 2 |
| AG(2,7) circle | 3 | 5 (10,584), 6 (1,103,872) | 2 | 1 | 2 |
| M(5) inversive | 3 | 5 (10,400), 6 (5,200) | 2 | 1 | 2 |
| M(7) inversive | 3 | 5 (11,760), 6 (1,254,400) | 2 | 1 | 2 |
| W_24 | 7 | 12 (1,020,096), 13 (30,912) | 2 | 1 | 2 |
| grid3x3 | 2 | 5 (9), 6 (6) | 2 | 1 | 3 |
| AG(2,5) | 3 | 9 (12,500), 10 (28,000), 11 (9,000) | 3 | 2 | 4 |
| AG(2,5) | 4 | 14 (1,500), 15 (6,600), 16 (28,375) | 3 | 2 | 3 |
| AG(2,7) | 2 | 6 (271,656), 7 (2,352), 8 (6,174) | 3 | 2 | 2 |
| M(8) inversive | 3 | 5 (4,368), 6 (3,669,120), 7 (1,048,320) | 3 | 2 | 2 |
| PG(2,5) | 3 | 9 (93,000), 10 (248,000), 11 (65,100) | 3 | 2 | 4 |
| Sz(8) inversive | 3 | 5 (1,456), 6 (4,469,920), 7 (1,077,440) | 3 | 2 | 3 |
| W_22 | 5 | 11 (1,344), 12 (22,176), 15 (352) | 3 | 4 | 3 |
| M(9) inversive | 3 | 6 (5,667,840), 7 (9,564,480), 8 (797,040), 9 (29,520) | 4 | 3 | 3 |
| GQ(2,2) doily | 2 | 6 (10), 8 (60), 9 (15), 10 (6) | 4 | 4 | 3 |
| PG(2,4) | 4 | 12 (280), 13 (10,080), 14 (360), 16 (21) | 4 | 4 | 3 |
| PG(2,9) | 2 | 6 (707,616), 7 (2,021,760), 8 (5,307,120), 10 (58,968) | 4 | 4 | 2 |
| AG(2,8) circle | 3 | 3 (448), 6 (6,121,472), 7 (28,672), 8 (3,584) | 4 | 5 | 2 |
| AG(2,9) | 2 | 6 (92), 7 (1,050), 8 (1,659), 9 (7), 10 (36) | 5 | 4 | 3 |
| AG(2,9) circle | 3 | 3 (1,512), 6 (2,140,992), 7 (8,610,624), 8 (929,232), 9 (53,136) | 5 | 6 | 5 |

| spread (max - min maximal size) | mixed records | max-G values | mean max G |
|---:|---:|---|---:|
| 1 | 7 | [2, 2, 2, 2, 2, 2, 3] | 2.14 |
| 2 | 6 | [2, 2, 3, 3, 4, 4] | 3.0 |
| 3 | 1 | [3] | 3.0 |
| 4 | 5 | [2, 3, 3, 3, 3] | 2.8 |
| 5 | 1 | [2] | 2.0 |
| 6 | 1 | [5] | 5.0 |

Spearman rank correlation on the 21 mixed records: `rho(n_distinct_sizes, max G) = 0.49`, `rho(spread, max G) = 0.46`. Both are weak-to-moderate and clearly non-monotone at the small sample size, and there are explicit inversions:

* **grid3x3 s=2** has only two maximal sizes (5 and 6, spread 1) but reaches max Grundy **3**.
* **AG(2,5) s=3** has three maximal sizes (9/10/11, spread 2) and reaches **4**, more than **PG(2,4) s=4** (four sizes, spread 4, max 3) and **PG(2,9) s=2** (four sizes, spread 4, max 2).
* The corpus maximum **5** occurs at **AG(2,9) circle s=3**, which needs five maximal sizes - but the same count of five does not occur elsewhere, so this is a single data point, not a trend.

**Conclusion for the sharpness question.** Parity is the exact discriminator (0 failures in 63 records, matching the proof). Beyond the yes/no threshold, the *magnitude* of the maximum Grundy value is not explained by how many maximal sizes exist or by how wide the size spread is; it is a property of the board's block structure (compare M(8) and Sz(8), same 65 points and same three maximal sizes 5/6/7, but max Grundy 2 versus 3).

## 7. Evidence paths

| path | role |
|---|---|
| `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` | maximal sizes and/or Grundy set for `PG(2,2) s=2` |
| `research/experiments/gq22-spread-blocking-20261201/output/small_boards.json` | maximal sizes and/or Grundy set for `PG(2,2) s=2` |
| `research/experiments/pg2q7-cap-game-20261125/output/grundy_pg2q7_s2.txt` | maximal sizes and/or Grundy set for `PG(2,7) s=2` |
| `research/experiments/pg2q8-cap-game-20261125/output/census_pg2q8.txt` | maximal sizes and/or Grundy set for `PG(2,8) s=2` |
| `research/experiments/pg2q9-cap-game-20261125/output/census_pg2q9.txt` | maximal sizes and/or Grundy set for `PG(2,9) s=2` |
| `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q2.txt` | maximal sizes and/or Grundy set for `PG(2,2) s=3` |
| `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q3.txt` | maximal sizes and/or Grundy set for `PG(2,3) s=3` |
| `research/experiments/pg2q3-s3-20261128/independent/verification.json` | maximal sizes and/or Grundy set for `PG(2,3) s=3` |
| `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q4.txt` | maximal sizes and/or Grundy set for `PG(2,4) s=3` |
| `research/experiments/pg2q4-s3-20261128/independent_corrected/stage5.json` | maximal sizes and/or Grundy set for `PG(2,4) s=3` |
| `research/experiments/s-parameter-kyouen-20261125/output/grundy_pg2q5_s3.txt` | maximal sizes and/or Grundy set for `PG(2,5) s=3` |
| `research/experiments/pg2q5-s3-20261128/output/gsize_pg2q5_s3.txt` | maximal sizes and/or Grundy set for `PG(2,5) s=3` |
| `research/experiments/pg2q5-s3-20261128/independent/out/python_full_dp.txt` | maximal sizes and/or Grundy set for `PG(2,5) s=3` |
| `research/experiments/s-parameter-kyouen-20261125/output/stats_pg2q4_s4.txt` | maximal sizes and/or Grundy set for `PG(2,4) s=4` |
| `research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q4_s3.txt` | maximal sizes and/or Grundy set for `AG(2,4) s=3` |
| `research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q5_s2.txt` | maximal sizes and/or Grundy set for `AG(2,5) s=2` |
| `research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q5_s3.txt` | maximal sizes and/or Grundy set for `AG(2,5) s=3` |
| `research/experiments/ag2q5-s4-20261128/output/gsize_ag2q5_s4.txt` | maximal sizes and/or Grundy set for `AG(2,5) s=4` |
| `research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q7_s2.txt` | maximal sizes and/or Grundy set for `AG(2,7) s=2` |
| `research/experiments/pg2q7-cap-game-20261125/output/grundy_ag2q7_s2.txt` | maximal sizes and/or Grundy set for `AG(2,7) s=2` |
| `research/experiments/ag2q-methodology-20261129/output/grundy_ag2q7_s2_reproduced.txt` | maximal sizes and/or Grundy set for `AG(2,7) s=2` |
| `research/experiments/ag2q-methodology-20261129/output/grundy_ag2q8_s2.txt` | maximal sizes and/or Grundy set for `AG(2,8) s=2` |
| `research/experiments/ag2q9-cap-game-20261128/output/ag2q9_spectrum.json` | maximal sizes and/or Grundy set for `AG(2,9) s=2` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w22.txt` | maximal sizes and/or Grundy set for `W_22 s=3` |
| `research/experiments/design-parity-census-20261129/output/w22_s3_stats.txt` | maximal sizes and/or Grundy set for `W_22 s=3` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w22_s4.txt` | maximal sizes and/or Grundy set for `W_22 s=4` |
| `research/experiments/w22-s4-game-20261128/output/stats_dp.txt` | maximal sizes and/or Grundy set for `W_22 s=4` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w22_s5.txt` | maximal sizes and/or Grundy set for `W_22 s=5` |
| `research/experiments/s-parameter-kyouen-20261125/output/stats_w22_s5.txt` | maximal sizes and/or Grundy set for `W_22 s=5` |
| `research/experiments/w22-s5-layer-structure-20261128/output/stats_dp.txt` | maximal sizes and/or Grundy set for `W_22 s=5` |
| `research/experiments/w23-s56-game-20261129/output/w23_s1_stats.txt` | maximal sizes and/or Grundy set for `W_23 s=1` |
| `research/experiments/w23-s56-game-20261129/output/w23_s2_stats.txt` | maximal sizes and/or Grundy set for `W_23 s=2` |
| `research/experiments/w23-s56-game-20261129/output/w23_s3_stats.txt` | maximal sizes and/or Grundy set for `W_23 s=3` |
| `research/experiments/w23-s56-game-20261129/output/w23_s4_stats.txt` | maximal sizes and/or Grundy set for `W_23 s=4` |
| `research/experiments/w23-s56-game-20261129/output/w23_s5_stats.txt` | maximal sizes and/or Grundy set for `W_23 s=5` |
| `research/experiments/w23-s56-game-20261129/output/w23_s6_stats.txt` | maximal sizes and/or Grundy set for `W_23 s=6` |
| `research/experiments/w23-s56-game-20261129/output/w23_s7_stats.txt` | maximal sizes and/or Grundy set for `W_23 s=7` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s1.txt` | maximal sizes and/or Grundy set for `W_24 s=1` |
| `research/experiments/witt-s-spectrum-20261125/independent/out/c_full_s1.txt` | maximal sizes and/or Grundy set for `W_24 s=1` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s2.txt` | maximal sizes and/or Grundy set for `W_24 s=2` |
| `research/experiments/witt-s-spectrum-20261125/independent/out/c_full_s2.txt` | maximal sizes and/or Grundy set for `W_24 s=2` |
| `research/experiments/witt-s-spectrum-20261125/output/spectrum.json` | maximal sizes and/or Grundy set for `W_24 s=2` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s3.txt` | maximal sizes and/or Grundy set for `W_24 s=3` |
| `research/experiments/witt-s-spectrum-20261125/independent/out/c_full_s3.txt` | maximal sizes and/or Grundy set for `W_24 s=3` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s4.txt` | maximal sizes and/or Grundy set for `W_24 s=4` |
| `research/experiments/witt-s-spectrum-20261125/independent/out/c_full_s4.txt` | maximal sizes and/or Grundy set for `W_24 s=4` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s5.txt` | maximal sizes and/or Grundy set for `W_24 s=5` |
| `research/experiments/witt-s-spectrum-20261125/independent/out/c_full_s5.txt` | maximal sizes and/or Grundy set for `W_24 s=5` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s6.txt` | maximal sizes and/or Grundy set for `W_24 s=6` |
| `research/experiments/witt-s-spectrum-20261125/independent/out/c_full_s6.txt` | maximal sizes and/or Grundy set for `W_24 s=6` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s7.txt` | maximal sizes and/or Grundy set for `W_24 s=7` |
| `research/experiments/witt-s-spectrum-20261125/independent/out/c_full_s7.txt` | maximal sizes and/or Grundy set for `W_24 s=7` |
| `research/knowledge/items/K1293-design-kyouen-witt.md` | maximal sizes and/or Grundy set for `W_24 s=8` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w11_s3.txt` | maximal sizes and/or Grundy set for `W_11 s=3` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w11_s4.txt` | maximal sizes and/or Grundy set for `W_11 s=4` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s3.txt` | maximal sizes and/or Grundy set for `W_12 s=3` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s4.txt` | maximal sizes and/or Grundy set for `W_12 s=4` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s5.txt` | maximal sizes and/or Grundy set for `W_12 s=5` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_ag32.txt` | maximal sizes and/or Grundy set for `AG(3,2) s=3` |
| `research/experiments/design-kyouen-witt-20261125/output/grundy_ag42.txt` | maximal sizes and/or Grundy set for `AG(4,2) s=3` |
| `research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json` | maximal sizes and/or Grundy set for `GQ(2,2) doily s=1` |
| `research/experiments/finite-field-kyouen-20261120/output/grundy_q3.txt` | maximal sizes and/or Grundy set for `M(3) inversive s=3` |
| `research/experiments/finite-field-kyouen-20261120/output/inv_grundy_q34.json` | maximal sizes and/or Grundy set for `M(3) inversive s=3` |
| `research/experiments/finite-field-kyouen-20261120/output/grundy_q5_recheck.txt` | maximal sizes and/or Grundy set for `M(5) inversive s=3` |
| `research/experiments/finite-field-kyouen-20261120/output/grundy_q7.txt` | maximal sizes and/or Grundy set for `M(7) inversive s=3` |
| `research/experiments/finite-field-kyouen-20261120/output/grundy_q8.txt` | maximal sizes and/or Grundy set for `M(8) inversive s=3` |
| `research/experiments/finite-field-kyouen-20261120/output/grundy_q9.txt` | maximal sizes and/or Grundy set for `M(9) inversive s=3` |
| `research/experiments/finite-field-kyouen-20261120/output/grundy_tits_q8.txt` | maximal sizes and/or Grundy set for `Sz(8) inversive s=3` |
| `research/experiments/finite-field-kyouen-20261120/output/grundy_ag_q7.txt` | maximal sizes and/or Grundy set for `AG(2,7) circle s=3` |
| `research/experiments/finite-field-kyouen-20261120/output/grundy_ag_q8.txt` | maximal sizes and/or Grundy set for `AG(2,8) circle s=3` |
| `research/experiments/finite-field-kyouen-20261120/output/grundy_ag_q9.txt` | maximal sizes and/or Grundy set for `AG(2,9) circle s=3` |

Knowledge items used: `K1298` (the criterion, proof and small-board verification), `K1058`, `K1253`, `K1254`, `K1293`, `K1295`, `K1300`, `K1333`, `K1335`, `K1339`, `K1340`, `K1341`, `K1342`, `K1343`, `K1352`, `K1354`, `K1355`, `K1356`, `K1357`, `K1358`, `K1361`, `K1364`, `K1376`, `K1381`, `K1385`, `K1386`, `K1388`.

## 8. Reproduction

```powershell
python research/experiments/gq22-spread-blocking-20261201/independent_meta/build_meta.py
```

The script re-parses every cited dump and raises `AssertionError` on any mismatch, then rewrites `meta.json` and this file. `scan_all_dumps.py` is the exploratory reader used to find the records (a broad scan of `research/experiments/*/output` found 88 `SIZE`+`GRUNDY` dumps; the 63 records here are the distinct `(board, s)` games among them, plus the table-only W_24 s=8 row and the records whose Grundy set is published in JSON rather than in `GRUNDY` rows (the cap-game censuses PG(2,8)/PG(2,9), the AG(2,9) cone spectrum, the doily / grid3x3 / s=1 small boards, and M(4)).

