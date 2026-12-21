# K1461 / K1462 / K1463 独立整合性監査

対象:

- `research/knowledge/items/K1461-gq22-blocking-number-and-s1-parity.md`
- `research/knowledge/items/K1462-gq22-kouen-spectrum-and-small-board-catalog.md`
- `research/knowledge/items/K1463-w33-s1-partial-ovoid-spectrum.md`

各項目の数値主張を行単位で抽出し、JSON/テキスト artifact の該当フィールドと比較した。行番号と引用文はディスク上のファイルから機械的に取得しており、手写しはしていない。artifact の再計算（solver の再実行）は行っていない（既存ファイルを上書きしないため）。

## 判定基準

| 判定 | 意味 |
|---|---|
| MATCH | 主張値が artifact の値と一致する。記録済みの盤パラメータからの厳密な算術・組合せで直ちに従う場合も含む（各主張の備考に導出を明記） |
| MISMATCH | artifact、または項目自身の表と矛盾する（数値・量化・検証範囲のいずれも対象） |
| UNVERIFIABLE | 数値を記録した JSON/テキスト artifact がなく、記録済みパラメータからも従わない |

証拠列は `<実験>/<相対パス>#<locator>`。`GQ22/` = `research/experiments/gq22-spread-blocking-20261201/`、`W33/` = `research/experiments/w33-ovoid-20261201/`。証拠が `arithmetic` の主張は artifact ファイルを持たず、記録済みパラメータからの厳密計算のみ（備考参照）。

## サマリ

| 項目 | kind / status | 主張数 | MATCH | MISMATCH | UNVERIFIABLE | 内部整合性 | YAML |
|---|---|---:|---:|---:|---:|---|---|
| K1461 | proposition/proved | 26 | 26 | 0 | 0 | all 3 pass | PASS |
| K1462 | computation/computed | 61 | 58 | 3 | 0 | all 9 pass | PASS |
| K1463 | computation/computed | 36 | 32 | 2 | 2 | all 5 pass | PASS |
| **合計** | | **123** | **116** | **5** | **2** | **all 17 pass** | |

## K1461

`research/knowledge/items/K1461-gq22-blocking-number-and-s1-parity.md` — kind `proposition`, status `proved`

### 主張 → 判定 → 証拠

| ID | 行 | 主張 | 証拠 | 主張値 | 実測値 | 判定 |
|---|---:|---|---|---|---|---|
| K1461-C01 | 48 | board parameters: 15 points, 15 lines, 3 points/line, 3 lines/point, 45 collinear pairs, 60 non-collinear pairs, <=1 line per point pair | `GQ22/output/doily_spectrum.json#board.points/lines/points_per_line[0]/lines_per_point[0]/distinct_collinear_pairs/non_collinear_pairs/max_lines_through_point_pair` | [15, 15, 3, 3, 45, 60, 1] | [15, 15, 3, 3, 45, 60, 1] | **MATCH** |
| K1461-C02 | 54 | blocking number is 5 | `GQ22/independent_structure/result.json#blocking_number` | 5 | 5 | **MATCH** |
| K1461-C03 | 54 | the size-5 minimal blocking sets are exactly the spreads/ovoids (6 of them) | `GQ22/independent_structure/result.json#minimal_blocking_sets_of_size_5_are_the_spreads; minimal_blocking_sets_by_size.5` | [true, 6] | [true, 6] | **MATCH** |
| K1461-C04 | 55 | exactly 6 ovoids | `GQ22/output/doily_identify.json#s1_maximal_counts['ovoid(star)']; independent_structure.spreads` | [6, 6] | [6, 6] | **MATCH** |
| K1461-C05 | 59 | incidence bound: b=5 gives 3b = 15 = #lines | `arithmetic#3*5` | [15] | [15] | **MATCH** |
| K1461-C06 | 61 | a non-collinear 5-set covers all 15 lines exactly once | `GQ22/independent_structure/result.json#cross_checks.spread_meets_every_line_exactly_once; 5*3` | [15, true] | [15, true] | **MATCH** |
| K1461-C07 | 65 | maximum line-free set has size 10 | `GQ22/independent_structure/result.json#blocking_number (15 - 5)` | 10 | 10 | **MATCH** |
| K1461-C08 | 66 | exactly 6 extremal line-free sets, and they are the ovoid complements | `GQ22/output/doily_identify.json#s2_size10_equals_complement_ovoids` | [6, true] | [6, true] | **MATCH** |
| K1461-C09 | 71 | every set of 11 or more points contains a line | `GQ22/independent_structure/result.json#blocking_number=5 => max line-free=10; 11 > 10` | true | true | **MATCH** |
| K1461-C10 | 74 | a 1-factor of K6 is disjoint from 8 other 1-factors | `GQ22/independent_structure/result.json#board.lines_disjoint_from_a_given_line` | 8 | 8 | **MATCH** |
| K1461-C11 | 73 | a single line is not a blocking set | `GQ22/independent_structure/result.json#board.lines_disjoint_from_a_given_line > 0` | true | true | **MATCH** |
| K1461-C12 | 92 | exactly 26 maximal safe sets at s=1 | `GQ22/output/doily_spectrum.json#s1.maximal_by_size (sum); independent_desc.B.described` | 26 | 26 | **MATCH** |
| K1461-C13 | 92 | 20 maximal safe sets of size 3 | `GQ22/output/doily_spectrum.json#s1.maximal_by_size.3` | 20 | 20 | **MATCH** |
| K1461-C14 | 93 | 6 maximal safe sets of size 5 | `GQ22/output/doily_spectrum.json#s1.maximal_by_size.5` | 6 | 6 | **MATCH** |
| K1461-C15 | 98 | 6 stars and C(6,3)=20 triangles | `GQ22/output/doily_identify.json#s1_maximal_counts; C(6,3)` | [6, 20, 20] | [6, 20, 20] | **MATCH** |
| K1461-C16 | 100 | 192 safe positions at s=1 | `GQ22/output/doily_spectrum.json#s1.n_safe` | 192 | 192 | **MATCH** |
| K1461-C17 | 103 | Grundy(S) = (\|S\|+1) mod 2 on every size layer | `GQ22/output/doily_spectrum.json#s1.M_by_size_grundy: unique Grundy per size k=0..5` | [1, 0, 1, 0, 1, 0] | [1, 0, 1, 0, 1, 0] | **MATCH** |
| K1461-C18 | 106 | Grundy values are {0,1}; nothing >= 2 | `GQ22/output/doily_spectrum.json#s1.grundy_values; s1.max_grundy` | [[0, 1], 1] | [[0, 1], 1] | **MATCH** |
| K1461-C19 | 110 | N_k row k=0..5 | `GQ22/output/doily_spectrum.json#s1.N_by_size` | [1, 15, 60, 80, 30, 6] | [1, 15, 60, 80, 30, 6] | **MATCH** |
| K1461-C20 | 111 | Grundy row k=0..5 | `GQ22/output/doily_spectrum.json#s1.M_by_size_grundy` | [1, 0, 1, 0, 1, 0] | [1, 0, 1, 0, 1, 0] | **MATCH** |
| K1461-C21 | 117 | 30 size-4 partial spreads, all extend to a star; N_4 = 6*C(5,4) = 30 | `GQ22/output/doily_spectrum.json#partial_spreads_by_size.4; independent_structure.extendable_partial_spreads_by_kind['4:star']; 6*C(5,4)` | [30, 30, 30] | [30, 30, 30] | **MATCH** |
| K1461-C22 | 122 | s=2 maximal sizes are 6,8,9,10 and Grundy reaches 3 | `GQ22/output/doily_spectrum.json#s2.maximal_by_size; s2.max_grundy` | [[6, 8, 9, 10], 3] | [[6, 8, 9, 10], 3] | **MATCH** |
| K1461-C23 | 124 | AG(2,3) s=1: 9 points, 10 safe sets, so all C(9,2)=36 pairs are collinear | `GQ22/output/small_boards.json#key AG(2,3) s=1: n_points; n_safe; C(9,2)` | [9, 10, 36] | [9, 10, 36] | **MATCH** |
| K1461-C24 | 30 | YAML artifact note: 192 and 7,945 positions | `GQ22/output/doily_spectrum.json#s1.n_safe; s2.n_safe` | [192, 7,945] | [192, 7,945] | **MATCH** |
| K1461-C25 | 36 | YAML artifact note: independent_s1 recomputed 192 positions and 26 maximal sets | `GQ22/independent_s1/result.json#n_safe; maximal_by_size` | [192, 26] | [192, 26] | **MATCH** |
| K1461-C26 | 38 | the independent s=1 implementation reproduces the same 192-position Grundy table | `GQ22/independent_s1/result.json#n_safe; M_by_size_grundy (non-zero entries) equality with doily_spectrum s1` | [192, true] | [192, true] | **MATCH** |

### 内部整合性（合計・列和・相補対応）

| ID | 検査 | 期待 | 実測 | 判定 |
|---|---|---|---|---|
| K1461-I1 | sum of N_k equals n_safe (s=1) | 192 | 192 | **MATCH** |
| K1461-I2 | maximal counts sum to the stated total 26 | 26 | 26 | **MATCH** |
| K1461-I3 | every size layer is single-valued and equals (k+1) mod 2 | [1, 0, 1, 0, 1, 0] | [1, 0, 1, 0, 1, 0] | **MATCH** |

### 注記（MATCH だが表現・導出に注意）

- `K1461-C05`（行 59）: exact arithmetic on the recorded 15 lines / 3 lines per point; no artifact file needed

## K1462

`research/knowledge/items/K1462-gq22-kouen-spectrum-and-small-board-catalog.md` — kind `computation`, status `computed`

### 主張 → 判定 → 証拠

| ID | 行 | 主張 | 証拠 | 主張値 | 実測値 | 判定 |
|---|---:|---|---|---|---|---|
| K1462-C01 | 68 | s=2 N_k row k=0..10 | `GQ22/output/doily_spectrum.json#s2.N_by_size` | [1, 15, 105, 440, 1,185, 2,058, 2,215, 1,380, 465, 75, 6] | [1, 15, 105, 440, 1,185, 2,058, 2,215, 1,380, 465, 75, 6] | **MATCH** |
| K1462-C02 | 69 | s=2 g=0 row | `GQ22/output/doily_spectrum.json#s2.M_by_size_grundy[*]['0']` | [1, 0, 105, 0, 1,185, 0, 1,075, 300, 330, 15, 6] | [1, 0, 105, 0, 1,185, 0, 1,075, 300, 330, 15, 6] | **MATCH** |
| K1462-C03 | 70 | s=2 g=1 row | `GQ22/output/doily_spectrum.json#s2.M_by_size_grundy[*]['1']` | [0, 15, 0, 440, 0, 1,338, 180, 840, 135, 60, 0] | [0, 15, 0, 440, 0, 1,338, 180, 840, 135, 60, 0] | **MATCH** |
| K1462-C04 | 71 | s=2 g=2 row | `GQ22/output/doily_spectrum.json#s2.M_by_size_grundy[*]['2']` | [0, 0, 0, 0, 0, 720, 0, 240, 0, 0, 0] | [0, 0, 0, 0, 0, 720, 0, 240, 0, 0, 0] | **MATCH** |
| K1462-C05 | 72 | s=2 g=3 row | `GQ22/output/doily_spectrum.json#s2.M_by_size_grundy[*]['3']` | [0, 0, 0, 0, 0, 0, 960, 0, 0, 0, 0] | [0, 0, 0, 0, 0, 0, 960, 0, 0, 0, 0] | **MATCH** |
| K1462-C06 | 74 | 7,945 safe positions = 24.2% of 32,768 subsets | `GQ22/output/doily_spectrum.json#s2.n_safe; independent_structure.board.universe_subsets; ratio` | [7,945, 32,768, 24.2] | [7,945, 32,768, 24.2] | **MATCH** |
| K1462-C07 | 75 | Grundy totals 3017 / 3008 / 960 / 960 | `GQ22/output/doily_spectrum.json#column sums of s2.M_by_size_grundy` | [3,017, 3,008, 960, 960] | [3,017, 3,008, 960, 960] | **MATCH** |
| K1462-C08 | 76 | max Grundy 3; values >= 2 occur at sizes 5,6,7 | `GQ22/output/doily_spectrum.json#s2.max_grundy; sizes with a g>=2 entry` | [3, [5, 6, 7]] | [3, [5, 6, 7]] | **MATCH** |
| K1462-C09 | 77 | g=3: 960, all at size 6; g=2: 720 at size 5 and 240 at size 7 | `GQ22/output/doily_spectrum.json#s2.M_by_size_grundy['6']['3']; ['5']['2']; ['7']['2']` | [960, 720, 240] | [960, 720, 240] | **MATCH** |
| K1462-C10 | 78 | k<=4 single-valued in the order (0,1,0,1,0) | `GQ22/output/doily_spectrum.json#s2.M_by_size_grundy[k], one key for k=0..4` | [0, 1, 0, 1, 0] | [0, 1, 0, 1, 0] | **MATCH** |
| K1462-C11 | 79 | every size k>=5 has more than one Grundy value (lines 78-79) | `GQ22/output/doily_spectrum.json#s2.M_by_size_grundy[k] for k=5..10` | mixed at k=5,6,7,8,9,10 | {5: [1, 2], 6: [0, 1, 3], 7: [0, 1, 2], 8: [0, 1], 9: [0, 1], 10: [0]} | **MISMATCH** |
| K1462-C12 | 79 | maximal sizes 6,8,10 (even) and 9 (odd): parity mixed | `GQ22/output/doily_spectrum.json#s2.maximal_by_size keys; parity set` | [[6, 8, 9, 10], true] | [[6, 8, 9, 10], true] | **MATCH** |
| K1462-C13 | 81 | all positions of size 0..3 have mixed extension parity (1,15,105,440) | `GQ22/output/doily_spectrum.json#s2.parity_class_by_size[k].mixed, k=0..3` | [1, 15, 105, 440] | [1, 15, 105, 440] | **MATCH** |
| K1462-C14 | 83 | 91 maximal safe sets: 6:10, 8:60, 9:15, 10:6 | `GQ22/output/doily_spectrum.json#s2.maximal_by_size (sum and dict)` | [91, {6: 10, 8: 60, 9: 15, 10: 6}] | [91, {6: 10, 8: 60, 9: 15, 10: 6}] | **MATCH** |
| K1462-C15 | 84 | the 6 size-10 maximal sets are exactly the ovoid complements | `GQ22/output/doily_identify.json#s2_size10_equals_complement_ovoids` | true | true | **MATCH** |
| K1462-C16 | 90 | minimal blocking sets of size 5..9: 6,15,60,0,10 | `GQ22/independent_structure/result.json#minimal_blocking_sets_by_size[5..9]` | [6, 15, 60, 0, 10] | [6, 15, 60, 0, 10] | **MATCH** |
| K1462-C17 | 92 | size-5 minimal blocking sets are the ovoids | `GQ22/independent_structure/result.json#minimal_blocking_sets_of_size_5_are_the_spreads` | true | true | **MATCH** |
| K1462-C18 | 93 | size 6 = E(K4): C(6,4)=15 | `GQ22/independent_structure/result.json#minimal_blocking_structure['6'].count; C(6,4)` | [15, 15] | [15, 15] | **MATCH** |
| K1462-C19 | 96 | size 7 = E(K5)-E(K3): 6 choices x 10 triangles = 60 | `GQ22/independent_structure/result.json#minimal_blocking_structure['7'].count; 6*10` | [60, 60] | [60, 60] | **MATCH** |
| K1462-C20 | 97 | size 9 = K_{3,3} over a 3+3 split: 10 splits | `GQ22/independent_structure/result.json#minimal_blocking_structure['9'].count; C(6,3)/2` | [10, 10] | [10, 10] | **MATCH** |
| K1462-C21 | 99 | no minimal blocking set of size 8; the sizes sum to 91 | `GQ22/independent_structure/result.json#minimal_blocking_sets_by_size.8; sum` | [0, 91] | [0, 91] | **MATCH** |
| K1462-C22 | 105 | maximal size 6: 10 sets = unions of two edge-disjoint triangles | `GQ22/output/doily_spectrum.json#s2.maximal_by_size.6; independent_desc.A1` | [10, 10] | [10, 10] | **MATCH** |
| K1462-C23 | 106 | maximal size 8: 60 sets = star_v + triangle | `GQ22/output/doily_spectrum.json#s2.maximal_by_size.8; independent_desc.A2` | [60, 60] | [60, 60] | **MATCH** |
| K1462-C24 | 107 | maximal size 9: 15 sets = K_{2,4}+uv | `GQ22/output/doily_spectrum.json#s2.maximal_by_size.9; independent_desc.A3` | [15, 15] | [15, 15] | **MATCH** |
| K1462-C25 | 108 | maximal size 10: 6 sets = E(K5) | `GQ22/output/doily_spectrum.json#s2.maximal_by_size.10; independent_desc.A4` | [6, 6] | [6, 6] | **MATCH** |
| K1462-C26 | 110 | the 6 ovoids meet pairwise in exactly 1 point (all C(6,2)=15 pairs) | `GQ22/independent_structure/result.json#spread_pairwise_intersections.1; C(6,2)` | [15, 15] | [15, 15] | **MATCH** |
| K1462-C27 | 110 | each of the 15 points lies in exactly 2 ovoids | `GQ22/independent_structure/result.json#spreads_through_point.{2} = 15` | [2, 15] | [2, 15] | **MATCH** |
| K1462-C28 | 111 | the ovoids cover each of the 60 non-collinear pairs exactly once; 6*C(5,2)=60 | `GQ22/independent_structure/result.json#spreads_through_noncollinear_pair.1; 6*C(5,2)` | [60, 60] | [60, 60] | **MATCH** |
| K1462-C29 | 112 | no ovoid contains a collinear pair (all 45 collinear pairs at multiplicity 0) | `GQ22/independent_structure/result.json#spreads_through_collinear_pair: all 45 pairs have multiplicity 0` | [45, 0] | [45, 0] | **MATCH** |
| K1462-C30 | 119 | catalogue row PG(2,2) s=1: points, lines, s, safe positions, maximal sizes(count), max Grundy | `GQ22/output/small_boards.json#key PG(2,2) s=1: n_points/n_lines/s/n_safe/maximal_by_size/max_grundy` | [7, 7, 1, 8, {1: 7}, 1] | [7, 7, 1, 8, {1: 7}, 1] | **MATCH** |
| K1462-C31 | 120 | catalogue row PG(2,2) s=2: points, lines, s, safe positions, maximal sizes(count), max Grundy | `GQ22/output/small_boards.json#key PG(2,2) s=2: n_points/n_lines/s/n_safe/maximal_by_size/max_grundy` | [7, 7, 2, 64, {4: 7}, 1] | [7, 7, 2, 64, {4: 7}, 1] | **MATCH** |
| K1462-C32 | 121 | catalogue row grid3x3 s=1: points, lines, s, safe positions, maximal sizes(count), max Grundy | `GQ22/output/small_boards.json#key grid3x3 s=1: n_points/n_lines/s/n_safe/maximal_by_size/max_grundy` | [9, 6, 1, 34, {3: 6}, 1] | [9, 6, 1, 34, {3: 6}, 1] | **MATCH** |
| K1462-C33 | 122 | catalogue row grid3x3 s=2: points, lines, s, safe positions, maximal sizes(count), max Grundy | `GQ22/output/small_boards.json#key grid3x3 s=2: n_points/n_lines/s/n_safe/maximal_by_size/max_grundy` | [9, 6, 2, 265, {5: 9, 6: 6}, 3] | [9, 6, 2, 265, {5: 9, 6: 6}, 3] | **MATCH** |
| K1462-C34 | 123 | catalogue row AG(2,3) s=1: points, lines, s, safe positions, maximal sizes(count), max Grundy | `GQ22/output/small_boards.json#key AG(2,3) s=1: n_points/n_lines/s/n_safe/maximal_by_size/max_grundy` | [9, 12, 1, 10, {1: 9}, 1] | [9, 12, 1, 10, {1: 9}, 1] | **MATCH** |
| K1462-C35 | 124 | catalogue row AG(2,3) s=2: points, lines, s, safe positions, maximal sizes(count), max Grundy | `GQ22/output/small_boards.json#key AG(2,3) s=2: n_points/n_lines/s/n_safe/maximal_by_size/max_grundy` | [9, 12, 2, 172, {4: 54}, 1] | [9, 12, 2, 172, {4: 54}, 1] | **MATCH** |
| K1462-C36 | 125 | catalogue row doily s=1: points, lines, s, safe positions, maximal sizes(count), max Grundy | `GQ22/output/doily_spectrum.json#s1: board + n_safe + maximal_by_size + max_grundy` | [15, 15, 1, 192, {3: 20, 5: 6}, 1] | [15, 15, 1, 192, {3: 20, 5: 6}, 1] | **MATCH** |
| K1462-C37 | 126 | catalogue row doily s=2: points, lines, s, safe positions, maximal sizes(count), max Grundy | `GQ22/output/doily_spectrum.json#s2: board + n_safe + maximal_by_size + max_grundy` | [15, 15, 2, 7,945, {6: 10, 8: 60, 9: 15, 10: 6}, 3] | [15, 15, 2, 7,945, {6: 10, 8: 60, 9: 15, 10: 6}, 3] | **MATCH** |
| K1462-C38 | 128 | 3x3 rook: 9 cells, 6 lines, 2 lines per point, collinear pairs 12+12 = 24 | `GQ22/independent_grid33/result_s1.json#board.line_masks -> 6 lines of size 3; collinear pairs = 6*C(3,2) = 18 (9 row + 9 column)` | [9, 6, 2, 24] | [9, 6, 2, 18] | **MISMATCH** |
| K1462-C39 | 131 | integer-lattice family: the 8-point board reaches Grundy 2 | `GQ22/independent_scan/SCAN.md#section 1: smallest board with Grundy >= 2 is 8 points (2x4 lattice q=4, max 2)` | [8, 2] | [8, 2] | **MATCH** |
| K1462-C40 | 132 | the 15-point 3x5 lattice at q=5 reaches Grundy 7 | `GQ22/independent_scan/SCAN.md#row 78: 3x5 lattice q=5, s=4, 15 points, max 7` | [15, 7] | [15, 7] | **MATCH** |
| K1462-C41 | 134 | Fano at s=1 and s=2: maximal size uniform, max Grundy 1 | `GQ22/output/small_boards.json#keys PG(2,2) s=1 and s=2: maximal_by_size / max_grundy` | [[{1: 7}, {4: 7}], [1, 1]] | [[{1: 7}, {4: 7}], [1, 1]] | **MATCH** |
| K1462-C42 | 135 | AG(2,3): 4 directions / 12 lines, maximal size 4 uniform, max Grundy 1 | `GQ22/output/small_boards.json#key AG(2,3) s=2: n_lines=12; maximal_by_size; max_grundy` | [4, 12, {4: 54}, 1] | [4, 12, {4: 54}, 1] | **MATCH** |
| K1462-C43 | 136 | 3x3 rook s=2: maximal sizes 5 (odd) and 6 (even), max Grundy 3 | `GQ22/output/small_boards.json#key grid3x3 s=2: maximal_by_size; max_grundy` | [{5: 9, 6: 6}, 3] | [{5: 9, 6: 6}, 3] | **MATCH** |
| K1462-C44 | 137 | AG(2,3) s=2: every 5-set contains a line (max safe size 4); 3x3 rook s=2: some 5-set does not (max safe size 6) | `GQ22/output/small_boards.json#largest maximal safe size: AG(2,3) s=2 = 4, grid3x3 s=2 = 6` | [4, 6] | [4, 6] | **MATCH** |
| K1462-C45 | 138 | smallest geometric board with Grundy 3 is the 9-point 3x3 rook at s=2 | `GQ22/independent_scan/SCAN.md#section 1: smallest board with Grundy >= 3 is 9 points (3x3 rook s=2, max 3); section 6: no 8-point board reaches 3` | [9, 3] | [9, 3] | **MATCH** |
| K1462-C46 | 139 | the Fano board never exceeds Grundy 1 at s=1/s=2 | `GQ22/output/small_boards.json#keys PG(2,2) s=1 and s=2: max_grundy` | 1 | 1 | **MATCH** |
| K1462-C47 | 139 | a 15-point integer-lattice board reaches 7 | `GQ22/independent_scan/SCAN.md#row 78: 3x5 lattice q=5, 15 points, max 7` | [15, 7] | [15, 7] | **MATCH** |
| K1462-C48 | 140 | abstract residual games reach Grundy 3 at 4-7 vertices (K0437 etc.) | `GQ22/independent_scan/SCAN.md#section 5: 4-vertex graph, 5-vertex tree, 6-vertex hypergraph, 7-point triple family` | [4, 7, 3] | [4, 7, 3] | **MATCH** |
| K1462-C49 | 142 | L=3 gives s=1 and s=L-1=2 | `arithmetic#L=3 -> 3-1` | [3, 2] | [3, 2] | **MATCH** |
| K1462-C50 | 145 | 3x3 rook s=1: 34 = 1+9+18+6 and the 6 maximal sets of size 3 are the permutation matrices | `GQ22/independent_grid33/result_s1.json#n_safe; N_by_size; maximal_by_size` | [34, [1, 9, 18, 6], {3: 6}] | [34, [1, 9, 18, 6], {3: 6}] | **MATCH** |
| K1462-C51 | 152 | the three named independent implementations reproduce all tables | `GQ22/independent_s1/result.json#coverage: independent_s1 (doily s=1), independent_s2 (doily s=2), independent_grid33 (grid3x3 s=1/s=2)` | all tables of the item | 4 of the 8 catalogue rows; PG(2,2) s=1/s=2 and AG(2,3) s=1/s=2 are not covered by these three, and the minimal-blocking / maximal-structure tables come from independent_structure and independent_desc (not among the three) | **MISMATCH** |
| K1462-C52 | 153 | independent_s2 reproduces 7,945 positions, the Grundy totals and the 91 maximal sets | `GQ22/independent_s2/result.json#n_safe; column sums of M_by_size_grundy; maximal_by_size sum` | [7,945, [3,017, 3,008, 960, 960], 91] | [7,945, [3,017, 3,008, 960, 960], 91] | **MATCH** |
| K1462-C53 | 154 | 3,433 uniformly-parity positions, 0 exceptions to G=(M-\|S\|) mod 2 | `GQ22/output/doily_signature.json#s2.localised_parity_checked; s2.localised_parity_failures` | [3,433, 0] | [3,433, 0] | **MATCH** |
| K1462-C54 | 160 | limits: integer lattice reaches 2 at 8 points; abstract residual games reach 3 at 4 points | `GQ22/independent_scan/SCAN.md#section 1 (8 points, max 2) and section 5 (4-vertex graph, Grundy 3)` | [8, 2, 4, 3] | [8, 2, 4, 3] | **MATCH** |
| K1462-C55 | 20 | YAML relation note: duality confirmed on 91 minimal blocking sets | `GQ22/independent_structure/result.json#totals.sum_minimal_blocking_sets` | 91 | 91 | **MATCH** |
| K1462-C56 | 30 | YAML artifact note: 192 / 7,945 size-by-Grundy decomposition | `GQ22/output/doily_spectrum.json#s1.n_safe; s2.n_safe` | [192, 7,945] | [192, 7,945] | **MATCH** |
| K1462-C57 | 42 | YAML artifact note: independent_s2 recomputed 7,945 positions with an identical Grundy table | `GQ22/independent_s2/result.json#n_safe; M_by_size_grundy equality with doily_spectrum s2 on k=0..10` | [7,945, true] | [7,945, true] | **MATCH** |
| K1462-C58 | 45 | YAML artifact note: independent_grid33 s=2 recomputed 265 positions, max Grundy 3 | `GQ22/independent_grid33/result_s2.json#n_safe; max_grundy` | [265, 3] | [265, 3] | **MATCH** |
| K1462-C59 | 39 | YAML artifact note: 8 small-board cases of at most 15 points | `GQ22/output/small_boards.json#6 keys + 2 doily rows = 8 cases; max n_points = 15 (doily)` | [8, 15] | [8, 15] | **MATCH** |
| K1462-C60 | 54 | YAML artifact note: smallest boards for Grundy 2, 3, 4 are recorded | `GQ22/independent_scan/SCAN.md#section 1 answers for >=2, >=3, >=4` | [2, 3, 4] | [2, 3, 4] | **MATCH** |
| K1462-C61 | 55 | scope: 4 boards, 8 cases of at most 15 points | `GQ22/output/small_boards.json#3 boards x 2 + doily x 2 = 4 boards, 8 cases` | [4, 8] | [4, 8] | **MATCH** |

### 内部整合性（合計・列和・相補対応）

| ID | 検査 | 期待 | 実測 | 判定 |
|---|---|---|---|---|
| K1462-I1 | sum of N_k equals n_safe (s=2) | 7,945 | 7,945 | **MATCH** |
| K1462-I2 | Grundy totals sum to the position count | 7,945 | 7,945 | **MATCH** |
| K1462-I3 | per-size Grundy rows sum to N_k | [1, 15, 105, 440, 1,185, 2,058, 2,215, 1,380, 465, 75, 6] | [1, 15, 105, 440, 1,185, 2,058, 2,215, 1,380, 465, 75, 6] | **MATCH** |
| K1462-I4 | maximal counts sum to the stated total 91 | 91 | 91 | **MATCH** |
| K1462-I5 | minimal blocking counts sum to the same 91 | 91 | 91 | **MATCH** |
| K1462-I6 | maximal size k corresponds to minimal-blocking size 15-k | {5: 6, 6: 15, 7: 60, 9: 10} | {5: 6, 6: 15, 7: 60, 9: 10} | **MATCH** |
| K1462-I7 | catalogue row PG(2,2) s=2: Grundy layers sum to n_safe | 64 | 64 | **MATCH** |
| K1462-I8 | catalogue row AG(2,3) s=2: Grundy layers sum to n_safe | 172 | 172 | **MATCH** |
| K1462-I9 | catalogue row grid3x3 s=2: Grundy layers sum to n_safe | 265 | 265 | **MATCH** |

### 注記（MATCH だが表現・導出に注意）

- `K1462-C08`（行 76）: g=3 itself occurs only at size 6 (960 positions); the value 2 occurs at sizes 5 (720) and 7 (240)
- `K1462-C42`（行 135）: '4 directions' is not a recorded field; it is forced by AG(2,3): 12 lines / 3 per parallel class = 4
- `K1462-C49`（行 142）: exact arithmetic; no artifact file needed

## K1463

`research/knowledge/items/K1463-w33-s1-partial-ovoid-spectrum.md` — kind `computation`, status `computed`

### 主張 → 判定 → 証拠

| ID | 行 | 主張 | 証拠 | 主張値 | 実測値 | 判定 |
|---|---:|---|---|---|---|---|
| K1463-C01 | 57 | board: 40 points, 40 lines, 4 points/line, 4 lines/point | `W33/output/w33_s1_spectrum.json#board.points/lines/points_per_line[0]/lines_per_point[0]` | [40, 40, 4, 4] | [40, 40, 4, 4] | **MATCH** |
| K1463-C02 | 60 | 12 collinear partners per point, 240 collinear pairs, <=1 line per pair | `W33/output/w33_s1_spectrum.json#board.collinear_partners[0]; board.collinear_pairs; board.max_lines_through_point_pair` | [12, 240, 1] | [12, 240, 1] | **MATCH** |
| K1463-C03 | 67 | 2^40 ~ 1.1e12 subsets | `arithmetic#2**40; 2**40/1e12` | [1,099,511,627,776, 1.1] | [1,099,511,627,776, 1.1] | **MATCH** |
| K1463-C04 | 67 | 40,055 safe positions | `W33/output/w33_s1_spectrum.json#n_positions` | 40,055 | 40,055 | **MATCH** |
| K1463-C05 | 73 | N_k row k=0..7 | `W33/output/w33_s1_spectrum.json#N_by_size` | [1, 40, 540, 3,240, 9,450, 13,824, 10,080, 2,880] | [1, 40, 540, 3,240, 9,450, 13,824, 10,080, 2,880] | **MATCH** |
| K1463-C06 | 74 | g=0 row | `W33/output/w33_s1_spectrum.json#M_by_size_grundy[*]['0']` | [0, 40, 0, 2,880, 90, 13,824, 0, 2,880] | [0, 40, 0, 2,880, 90, 13,824, 0, 2,880] | **MATCH** |
| K1463-C07 | 75 | g=1 row | `W33/output/w33_s1_spectrum.json#M_by_size_grundy[*]['1']` | [1, 0, 540, 0, 9,360, 0, 10,080, 0] | [1, 0, 540, 0, 9,360, 0, 10,080, 0] | **MATCH** |
| K1463-C08 | 76 | g=2 row | `W33/output/w33_s1_spectrum.json#M_by_size_grundy[*]['2']` | [0, 0, 0, 360, 0, 0, 0, 0] | [0, 0, 0, 360, 0, 0, 0, 0] | **MATCH** |
| K1463-C09 | 78 | 40,055 positions; Grundy totals 19,714 / 19,981 / 360 | `W33/output/w33_s1_spectrum.json#n_positions; grundy_totals` | [40,055, 19,714, 19,981, 360] | [40,055, 19,714, 19,981, 360] | **MATCH** |
| K1463-C10 | 79 | Grundy(empty) = 1 | `W33/output/w33_s1_spectrum.json#M_by_size_grundy['0']['1']` | 1 | 1 | **MATCH** |
| K1463-C11 | 80 | maximal safe sets: 4 (90) and 7 (2880); sizes 5 and 6 do not occur | `W33/output/w33_s1_spectrum.json#maximal_by_size; absent sizes 5 and 6` | [{4: 90, 7: 2,880}, [5, 6]] | [{4: 90, 7: 2,880}, [5, 6]] | **MATCH** |
| K1463-C12 | 81 | maximal sizes have mixed parity (4 even, 7 odd), so Grundy >= 2 exists | `W33/output/w33_s1_spectrum.json#max_grundy; number of parities among maximal sizes` | [2, true] | [2, true] | **MATCH** |
| K1463-C13 | 82 | only Grundy 2 occurs among values >= 2 | `W33/output/w33_s1_spectrum.json#grundy_values; max_grundy` | [[0, 1, 2], 2] | [[0, 1, 2], 2] | **MATCH** |
| K1463-C14 | 83 | no ovoid of size 10 exists (q^2+1 = 10; computed max = 7) | `W33/independent_maximal/result.json#max_size; 3**2+1` | [10, 7] | [10, 7] | **MATCH** |
| K1463-C15 | 84 | maximum partial ovoid here is q^2-q+1 = 7 | `W33/independent_maximal/result.json#3**2-3+1; max_size` | [7, 7] | [7, 7] | **MATCH** |
| K1463-C15b | 83 | for every odd q, W(3,q) has no ovoid of q^2+1 points (general theorem, lines 83-84) | `W33/independent_maximal/result.json#only q=3 is computed (max_size 7 < 10); no artifact covers q>3` | no q^2+1 ovoid for any odd q | n/a (no artifact) | **UNVERIFIABLE** |
| K1463-C16 | 85 | doily (q=2) has ovoids of exactly q^2+1 = 5 points | `GQ22/output/doily_spectrum.json#s1.maximal_by_size key 5 (6 ovoids); 2**2+1` | [5, 5] | [5, 5] | **MATCH** |
| K1463-C17 | 89 | the 90 maximal 4-ovoids are exactly the 90 non-isotropic 2-spaces | `W33/output/w33_identify.json#maximal_4_ovoids; nonisotropic_2spaces; identification_holds` | [90, 90, true] | [90, 90, true] | **MATCH** |
| K1463-C18 | 92 | G=2 occurs exactly on the 360 triples | `W33/output/w33_identify.json#size3_grundy2; w33_s1_spectrum.M_by_size_grundy['3']['2']` | [360, 360] | [360, 360] | **MATCH** |
| K1463-C19 | 94 | 360 = 90*C(4,3), each triple in exactly one maximal 4-ovoid | `W33/output/w33_identify.json#90*C(4,3); max_triple_multiplicity` | [360, 1] | [360, 1] | **MATCH** |
| K1463-C20 | 97 | for k<=2 the single Grundy value is (7-k) mod 2 | `W33/output/w33_s1_spectrum.json#single-value M_by_size_grundy[k], k=0,1,2` | [1, 0, 1] | [1, 0, 1] | **MATCH** |
| K1463-C21 | 98 | all 540 size-2 positions have E(S) = {4,7} | `W33/output/w33_signature.json#signature['2'] = {'E=4,7': {'1': 540}}; N_by_size.2` | [540, 540] | [540, 540] | **MATCH** |
| K1463-C22 | 99 | 90*C(4,2) = 540 equals all 2-point pairs | `W33/output/w33_s1_spectrum.json#N_by_size.2 = 540 = non-collinear pairs; C(40,2) = 780 total pairs; collinear_pairs = 240` | 540 = all 2-point pairs | all 2-point pairs = C(40,2) = 780; 540 = non-collinear pairs (= N_2) | **MISMATCH** |
| K1463-C23 | 100 | single-E classes: k=3 E=7 2880 (g=0); k=4 E=4 90 (g=0) and E=7 9360 (g=1); k=5,6,7 each a single E | `W33/output/w33_signature.json#single-E keys only: keys 3..7 flattened as [k, E, count, grundy]` | [[3, E=7, 2,880, 0], [4, E=4, 90, 0], [4, E=7, 9,360, 1], [5, E=7, 13,824, 0], [6, E=7, 10,080, 1], [7, E=7, 2,880, 0]] | [[3, E=7, 2,880, 0], [4, E=4, 90, 0], [4, E=7, 9,360, 1], [5, E=7, 13,824, 0], [6, E=7, 10,080, 1], [7, E=7, 2,880, 0]] | **MATCH** |
| K1463-C24 | 101 | the local form (p-\|S\|) mod 2 holds for every single-E class | `W33/output/w33_signature.json#k=3 E=7; k=4 E=4; k=4 E=7; k=5; k=6; k=7 against (p-\|S\|) mod 2` | [0, 0, 1, 0, 1, 0] | [0, 0, 1, 0, 1, 0] | **MATCH** |
| K1463-C25 | 102 | the only deviation (a size with more than one Grundy value) is the 360 G=2 triples at k=3 | `W33/output/w33_s1_spectrum.json#M_by_size_grundy['3']; M_by_size_grundy['4']` | only k=3 (360 positions, G=2) | {3: {0: 2,880, 2: 360}, 4: {0: 90, 1: 9,360}} | **MISMATCH** |
| K1463-C26 | 106 | independent_maximal reproduces 4:90 and 7:2880 (Bron-Kerbosch + direct check) | `W33/independent_maximal/result.json#maximal_by_size; total_maximal` | [{4: 90, 7: 2,880}, 2,970] | [{4: 90, 7: 2,880}, 2,970] | **MATCH** |
| K1463-C27 | 107 | max clique 7 confirmed by branch and bound | `W33/independent_maximal/verify_independent.json#max_clique_branch_and_bound` | 7 | 7 | **MATCH** |
| K1463-C28 | 50 | evidence: size counts 1,40,540,3240,9450,13824,10080,2880 | `W33/output/w33_s1_spectrum.json#N_by_size` | [1, 40, 540, 3,240, 9,450, 13,824, 10,080, 2,880] | [1, 40, 540, 3,240, 9,450, 13,824, 10,080, 2,880] | **MATCH** |
| K1463-C29 | 50 | both independent implementations reproduce 90 and 2,880 | `W33/independent_altmodel/result.json#altmodel.maximal_by_size; independent_maximal.maximal_by_size` | [{4: 90, 7: 2,880}, {4: 90, 7: 2,880}] | [{4: 90, 7: 2,880}, {4: 90, 7: 2,880}] | **MATCH** |
| K1463-C30 | 3 | title: 40,055 positions, max Grundy 2, 360 G=2 triples | `W33/output/w33_s1_spectrum.json#n_positions; max_grundy; w33_identify.size3_grundy2` | [40,055, 2, 360] | [40,055, 2, 360] | **MATCH** |
| K1463-C31 | 36 | YAML artifact note: identification gives 90 and 360 | `W33/output/w33_identify.json#nonisotropic_2spaces; size3_grundy2` | [90, 360] | [90, 360] | **MATCH** |
| K1463-C32 | 39 | YAML artifact note: independent_maximal gives 4:90, 7:2880 | `W33/independent_maximal/result.json#maximal_by_size` | [{4: 90, 7: 2,880}] | [{4: 90, 7: 2,880}] | **MATCH** |
| K1463-C33 | 42 | YAML artifact note: dual Q(4,3) model gives 90 and 2,880 | `W33/independent_altmodel/result.json#maximal_by_size.4; .7` | [90, 2,880] | [90, 2,880] | **MATCH** |
| K1463-C34 | 69 | the complete computation takes a few seconds | `W33/README.md#line 40 '決定的。所要時間は数秒。' (qualitative; no timing log)` | a few seconds | n/a (no artifact) | **UNVERIFIABLE** |
| K1463-C35 | 91 | the 4 points of a non-isotropic 2-space are pairwise non-collinear and maximal (no 5th point can be added) | `W33/output/w33_s1_spectrum.json#points 40; 40-1-12 = 27 non-collinear partners; maximal_by_size.4 = 90` | [4, 40, 27] | [4, 40, 27] | **MATCH** |

### 内部整合性（合計・列和・相補対応）

| ID | 検査 | 期待 | 実測 | 判定 |
|---|---|---|---|---|
| K1463-I1 | sum of N_k equals n_positions | 40,055 | 40,055 | **MATCH** |
| K1463-I2 | Grundy totals sum to the position count | 40,055 | 40,055 | **MATCH** |
| K1463-I3 | per-size Grundy rows sum to N_k | [1, 40, 540, 3,240, 9,450, 13,824, 10,080, 2,880] | [1, 40, 540, 3,240, 9,450, 13,824, 10,080, 2,880] | **MATCH** |
| K1463-I4 | 90*C(4,3) = 360 | 360 | 360 | **MATCH** |
| K1463-I5 | maximal counts 90 + 2880 = total_maximal 2970 | 2,970 | 2,970 | **MATCH** |

### 注記（MATCH だが表現・導出に注意）

- `K1463-C03`（行 67）: exact arithmetic; no artifact file needed
- `K1463-C24`（行 101）: k=3, E=7 -> (7-3) mod 2 = 0; k=4, E=4 -> (4-4) mod 2 = 0; k=4, E=7 -> (7-4) mod 2 = 1; k=5 -> 0; k=6 -> 1; k=7 -> 0
- `K1463-C35`（行 91）: Numbers match and maximality is recorded (maximal_by_size.4 = 90). The phrasing 'exhausts the non-collinear points' is loose: each point has 27 non-collinear partners, so it must be read as 'no point is non-collinear to all four'.

## 不一致一覧（原文はディスク上の行テキスト）

不一致は 5 件。

### M1. K1462-C11 — quantifier-internal

- 項目: `research/knowledge/items/K1462-gq22-kouen-spectrum-and-small-board-catalog.md` 行 79
- 主張: every size k>=5 has more than one Grundy value (lines 78-79)
- 原文（exact、行番号付き）:

```text
78: - k ≤ 4 では各サイズ層の Grundy が単一値（0, 1, 0, 1, 0 の順）だが、k ≥ 5 では
79:   同一サイズ内に複数の Grundy 値が混在する。極大サイズが 6, 8, 10（偶数）と 9（奇数）で
```

- 主張値: `mixed at k=5,6,7,8,9,10`
- 実測値: `{5: [1, 2], 6: [0, 1, 3], 7: [0, 1, 2], 8: [0, 1], 9: [0, 1], 10: [0]}`
- 証拠: `research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json` — s2.M_by_size_grundy[k] for k=5..10
- 説明: k=10 carries a single Grundy value: M_by_size_grundy['10'] = {'0': 6}. The item's own table row g=0 at k=10 is 6 and all other g rows are 0 there, so the universal 'k >= 5 is mixed' fails at k=10.

### M2. K1462-C38 — numeric

- 項目: `research/knowledge/items/K1462-gq22-kouen-spectrum-and-small-board-catalog.md` 行 128
- 主張: 3x3 rook: 9 cells, 6 lines, 2 lines per point, collinear pairs 12+12 = 24
- 原文（exact、行番号付き）:

```text
128: 3x3 rook 盤は 9 セル上に 3 行と 3 列の 6 直線を置いた盤（1 点 2 直線、共線対 12+12）。
```

- 主張値: `[9, 6, 2, 24]`
- 実測値: `[9, 6, 2, 18]`
- 証拠: `research/experiments/gq22-spread-blocking-20261201/independent_grid33/result_s1.json` — board.line_masks -> 6 lines of size 3; collinear pairs = 6*C(3,2) = 18 (9 row + 9 column)
- 説明: Derived from the recorded line masks (rows 7,56,448; cols 73,146,292): 6 lines x C(3,2) = 18 collinear pairs, 9 from rows and 9 from columns, and no pair lies on two lines. 12+12 = 24 has no support. '1 point 2 lines' is correct.

### M3. K1462-C51 — coverage

- 項目: `research/knowledge/items/K1462-gq22-kouen-spectrum-and-small-board-catalog.md` 行 152
- 主張: the three named independent implementations reproduce all tables
- 原文（exact、行番号付き）:

```text
152: - 独立実装 3 本がすべての表を再現した（`independent_s1`、`independent_s2`、`independent_grid33`）。
```

- 主張値: `all tables of the item`
- 実測値: `4 of the 8 catalogue rows; PG(2,2) s=1/s=2 and AG(2,3) s=1/s=2 are not covered by these three, and the minimal-blocking / maximal-structure tables come from independent_structure and independent_desc (not among the three)`
- 証拠: `research/experiments/gq22-spread-blocking-20261201/independent_s1/result.json` — coverage: independent_s1 (doily s=1), independent_s2 (doily s=2), independent_grid33 (grid3x3 s=1/s=2)
- 説明: Literal reading ('all tables of the item') is false. Narrow reading ('the four size-by-Grundy tables of doily s=1/s=2 and grid3x3 s=1/s=2') holds; independent_scan/verify_small_boards.json does recompute the whole catalogue, but it is not one of the named three.

### M4. K1463-C22 — wording-numeric

- 項目: `research/knowledge/items/K1463-w33-s1-partial-ovoid-spectrum.md` 行 99
- 主張: 90*C(4,2) = 540 equals all 2-point pairs
- 原文（exact、行番号付き）:

```text
98:   実際 `E(S) = {4,7}` で混在している（2 点は必ず 90 個の極大 4-ovoid のいずれかに含まれる。
99:   `90 × C(4,2) = 540` が全 2 点対に一致する）。
```

- 主張値: `540 = all 2-point pairs`
- 実測値: `all 2-point pairs = C(40,2) = 780; 540 = non-collinear pairs (= N_2)`
- 証拠: `research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json` — N_by_size.2 = 540 = non-collinear pairs; C(40,2) = 780 total pairs; collinear_pairs = 240
- 説明: 540 is correct as the number of safe 2-sets: 780 - 240 = 540. But 'all 2-point pairs' is C(40,2) = 780, so the sentence as written identifies 540 with 780. The intended object is 'all non-collinear pairs'.

### M5. K1463-C25 — quantifier-internal

- 項目: `research/knowledge/items/K1463-w33-s1-partial-ovoid-spectrum.md` 行 102
- 主張: the only deviation (a size with more than one Grundy value) is the 360 G=2 triples at k=3
- 原文（exact、行番号付き）:

```text
102:   逸脱（同一サイズで複数の Grundy 値）は `E={4,7}` が混在する k=3 の 360 個（G=2）だけである。
```

- 主張値: `only k=3 (360 positions, G=2)`
- 実測値: `{3: {0: 2,880, 2: 360}, 4: {0: 90, 1: 9,360}}`
- 証拠: `research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json` — M_by_size_grundy['3']; M_by_size_grundy['4']
- 説明: Under the item's own parenthetical definition (same size, several Grundy values) size 4 also qualifies: M_by_size_grundy['4'] = {'0': 90, '1': 9360}. The substantive claim (only k=3 deviates from the local parity law) is true, but the 'only' as glossed is false.

## 検証不能（artifact なし）

2 件。

### U1. K1463-C15b

- 項目: `research/knowledge/items/K1463-w33-s1-partial-ovoid-spectrum.md` 行 83
- 原文（exact、行番号付き）:

```text
83: - **W(3,3) にサイズ 10 の ovoid は存在しない**。奇 q の W(3,q) では
84:   `q²+1` 点の ovoid が作れず、最大 partial ovoid はここでは `q²−q+1 = 7`。
```

- 説明: Standard theorem (W(3,q) has ovoids only for even q), but no artifact in the repo records it for q>3. Consistent with the q=3 computation (max_size = 7 < 10), which is itself checked by K1463-C14.
- 近い証拠: `research/experiments/w33-ovoid-20261201/independent_maximal/result.json` — only q=3 is computed (max_size 7 < 10); no artifact covers q>3

### U2. K1463-C34

- 項目: `research/knowledge/items/K1463-w33-s1-partial-ovoid-spectrum.md` 行 69
- 原文（exact、行番号付き）:

```text
69: （`scripts/w33_s1_game.py`、数秒）。
```

- 説明: No machine-readable timing exists; README.md repeats the same qualitative claim, so it is not an independent check. No numeric value is asserted, so nothing can be compared.
- 近い証拠: `research/experiments/w33-ovoid-20261201/README.md` — line 40 '決定的。所要時間は数秒。' (qualitative; no timing log)

## YAML front matter 判定

必須フィールドは `id, title, kind, status, topics, aliases, relations, artifacts`（`research/knowledge/SCHEMA.md`）。kind/status は `research/knowledge/VOCABULARY.yaml` の `status_by_kind` で検査。

| 項目 | 必須 8 項目 | id/ファイル名 | kind | status（kind 別） | topics | aliases | relations | artifacts | 未引用 `: ` | 判定 |
|---|---|---|---|---|---|---|---|---|---|---|
| K1461 | OK | OK | OK | OK | OK | OK | OK | OK | OK | **PASS** |
| K1462 | OK | OK | OK | OK | OK | OK | OK | OK | OK | **PASS** |
| K1463 | OK | OK | OK | OK | OK | OK | OK | OK | OK | **PASS** |

### K1461

- ファイル: `research/knowledge/items/K1461-gq22-blocking-number-and-s1-parity.md`（front matter 39 lines including delimiters、YAML パース成功）
- 必須フィールド: id, title, kind, status, topics, aliases, relations, artifacts — すべて存在（`id,title,kind,status,topics,aliases,relations,artifacts all present`）
- id/ファイル名: `K1461` = ファイル名接頭辞（`id=K1461 filename prefix=K1461`）
- kind/status: `proposition` / `proved` — kind は語彙内、status は `status_by_kind[proposition]` の許容値内。proposition の proved は許容（全称証明）
- topics: geometry, maximum-safe, maximal-safe, grundy — すべて語彙内
- aliases: ['doily blocking number 5', 'largest line-free set in GQ(2,2) has 10 points', 'partial spread game on the doily is pure parity']
- relations: 4 件、type は語彙内、target は K1298, K1358, K1365, K1462（実在）
- artifacts: 4 件
  - `research/experiments/gq22-spread-blocking-20261201/scripts/doily_game.py` — role `solver`、5,756 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json` — role `data`、2,878 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/scripts/doily_identify.py` — role `verifier`、4,772 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/independent_s1/result.json` — role `certificate`、849 bytes、存在
- 任意フィールド: scope, evidence
- 未引用スカラー内の `: `（コロン+空白）: 検出なし
- **判定: PASS**

### K1462

- ファイル: `research/knowledge/items/K1462-gq22-kouen-spectrum-and-small-board-catalog.md`（front matter 57 lines including delimiters、YAML パース成功）
- 必須フィールド: id, title, kind, status, topics, aliases, relations, artifacts — すべて存在（`id,title,kind,status,topics,aliases,relations,artifacts all present`）
- id/ファイル名: `K1462` = ファイル名接頭辞（`id=K1462 filename prefix=K1462`）
- kind/status: `computation` / `computed` — kind は語彙内、status は `status_by_kind[computation]` の許容値内。computation に proved はない
- topics: grundy, geometry, statistics, maximal-safe — すべて語彙内
- aliases: ['doily Kyouen spectrum', 'GQ(2,2) s=2 game attains Grundy 3', 'small board catalog for maximum Grundy']
- relations: 4 件、type は語彙内、target は K1298, K1358, K1365, K1461（実在）
- artifacts: 10 件
  - `research/experiments/gq22-spread-blocking-20261201/scripts/doily_game.py` — role `solver`、5,756 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json` — role `data`、2,878 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/scripts/doily_identify.py` — role `verifier`、4,772 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/scripts/small_boards.py` — role `solver`、4,306 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/output/small_boards.json` — role `data`、2,364 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/independent_s2/result.json` — role `certificate`、4,195 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/independent_grid33/result_s2.json` — role `certificate`、2,031 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/independent_structure/result.json` — role `certificate`、8,886 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/independent_desc/result.json` — role `certificate`、619 bytes、存在
  - `research/experiments/gq22-spread-blocking-20261201/independent_scan/SCAN.md` — role `data`、37,689 bytes、存在
- 任意フィールド: scope, evidence
- 未引用スカラー内の `: `（コロン+空白）: 検出なし
- **判定: PASS**

### K1463

- ファイル: `research/knowledge/items/K1463-w33-s1-partial-ovoid-spectrum.md`（front matter 51 lines including delimiters、YAML パース成功）
- 必須フィールド: id, title, kind, status, topics, aliases, relations, artifacts — すべて存在（`id,title,kind,status,topics,aliases,relations,artifacts all present`）
- id/ファイル名: `K1463` = ファイル名接頭辞（`id=K1463 filename prefix=K1463`）
- kind/status: `computation` / `computed` — kind は語彙内、status は `status_by_kind[computation]` の許容値内。computation に proved はない
- topics: grundy, geometry, statistics, maximum-safe — すべて語彙内
- aliases: ['W(3,3) partial ovoid game spectrum', 'complete Grundy spectrum of GQ(3,3) s=1', 'Grundy 2 triples are the triples of non-isotropic 2-spaces']
- relations: 4 件、type は語彙内、target は K1298, K1358, K1461, K1462（実在）
- artifacts: 8 件
  - `research/experiments/w33-ovoid-20261201/scripts/w33_s1_game.py` — role `solver`、5,742 bytes、存在
  - `research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json` — role `data`、859 bytes、存在
  - `research/experiments/w33-ovoid-20261201/scripts/w33_identify.py` — role `verifier`、4,102 bytes、存在
  - `research/experiments/w33-ovoid-20261201/output/w33_identify.json` — role `data`、219 bytes、存在
  - `research/experiments/w33-ovoid-20261201/independent_maximal/result.json` — role `certificate`、495 bytes、存在
  - `research/experiments/w33-ovoid-20261201/independent_altmodel/result.json` — role `certificate`、1,113 bytes、存在
  - `research/experiments/w33-ovoid-20261201/scripts/w33_signature.py` — role `solver`、2,683 bytes、存在
  - `research/experiments/w33-ovoid-20261201/output/w33_signature.json` — role `data`、430 bytes、存在
- 任意フィールド: scope, evidence
- 未引用スカラー内の `: `（コロン+空白）: 検出なし
- **判定: PASS**

## 監査の限界

- solver / verifier は再実行していない（既存出力の上書き禁止のため）。「script がその出力を書く」という主張は script 内の `write_text(...)` の静的確認にとどまる。
- 数値の一致は arithmetic の一致であり、ゲームの完全性や証明の妥当性の再検証ではない。
- 導出値（3x3 rook の共線対 18、全 2 点対 780 など）は artifact に記録された盤パラメータからの厳密計算であり、artifact に同名フィールドがあるわけではない。
- 「限界」「注意」節の定性的記述（機構が未解決、など）は数値主張ではないため判定対象外。

