---
id: K3474
title: "Semiregular-balanced C8 slice: 明示symplectic order8 element t（points 8^50、lines 1²2³8⁴⁹）の49 long orbitsから各2本＋short poolから2本を選ぶ全C(8,2)=28通り×5元素=140/140 CP-SAT INFEASIBLE、元素0は独立HiGHS MILPも28/28 INFEASIBLE。既知pseudo orbit10080中balanced coverは0/10080（23–47 long orbitsがdeviant）→仮に解れば新規explicit、しかし解なし。C4 slice未実行"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no balanced C8 orbit 2cover for five sampled semiregular order8 elements
- known10080 covers have zero balanced weight profiles over C8 long line orbits
- explicit order8 symplectic matrix point cycles8^50 line cycles1^2 2^3 8^49
relations:
- type: related
  target: K3446
  note: "既知全対称2cover10080のbalanced weight calibration0。balanced sliceは既知cenusと交わらないため、もし解けば新規explicit; balanceはinvarianceでなくtの対称性を課さないので非対称も排除しない"
- type: related
  target: K3458
  note: "round18 asymmetric-only探索は既知orbitのみ。round19はMuse提案のsemiregular-balanced新sliceを初実装し全negative。両者は別sliceのbounded結果"
- type: related
  target: K3473
  note: "同じround19の独立進展: a19 trade compact消去。balanced C8負は新2cover非存在を意味しない"
- type: related
  target: K3477
  note: "round21でC4版完了: 明示order4 8元素×28choices=224/224 CP-SAT・HiGHS両方INFEASIBLE、known10080 balanced0 each。C8/C4とも新規候補0"
artifacts:
- path: research/experiments/w37-balanced-c8-round19-20261226/README.md
  role: source
  note: "C8 balanced slice要約:明示行列、orbit構造、known10080 calibration0、5elements×28=140INF、HiGHS crosscheck、limits"
- path: research/experiments/w37-balanced-c8-round19-20261226/REPORT.md
  role: source
  note: "詳細報告: matrix/tranvection product、calibration hist、CP-SAT/MILP encoding、C4未実行"
- path: research/experiments/w37-balanced-c8-round19-20261226/results_summary.json
  role: certificate
  note: "element/order/orbits/calibration/140 INF status集計/independent MILP28 INF"
- path: research/experiments/w37-balanced-c8-round19-20261226/output/element_and_calibration.json
  role: certificate
  note: "t_matrix, projective_order8,scalar6,point_orbits50×8,line_orbits1²2³8⁴⁹,short_lines,known10080 weight distribution/balanced0"
- path: research/experiments/w37-balanced-c8-round19-20261226/output/c8_pilot10_results.json
  role: certificate
  note: "element0全28 short choices CP-SAT INFEASIBLE10秒"
- path: research/experiments/w37-balanced-c8-round19-20261226/output/c8_e1_results.json
  role: certificate
  note: "element1全28 INF。e2/e3/e4も同dir各28 INF"
- path: research/experiments/w37-balanced-c8-round19-20261226/output/crosscheck_milp_e0.json
  role: certificate
  note: "独立SciPy milp/HiGHS元素0全28 INFEASIBLE7.48秒"
- path: research/experiments/w37-balanced-c8-round19-20261226/output/order4_elements.json
  role: data
  note: "point-semireg order4 8元素、全line type2⁴4⁹⁸。C4 CP-SATは実行中断で結果なし主張しない"
- path: research/experiments/w37-balanced-c8-round19-20261226/solve_c8.py
  role: solver
  note: "392 bool long lines、49 orbit sum2、400 residual point eqs、28 short choices"
- path: research/experiments/w37-balanced-c8-round19-20261226/element_and_calibration.py
  role: verifier
  note: "explicit t検証・orbit分類・known10080 weights calibration"
scope: "5個の明示point-semiregular projective order8元素各28 short choicesのC8 balanced sliceのみ。全order8元素/共役類を網羅せず、C4は未実行。既知10080 calibrationは全数だが、balanced sliceに解がないことは全2cover非存在を意味しない。CP-SAT status依存、DRATなし。"
evidence: |
  **(1) 明示semiregular elementとorbit構造**
  worker balanced19がrandom transvection productから明示matrix
  ```
    t = [[4,5,0,3],
         [5,6,6,3],
         [5,6,0,1],
         [3,1,1,4]] mod7
  ```
  を得た。15 transvection積、`t^T J t=J`、projective order8（t^8=6I）。
  - 400 points: **50 orbits全てsize8**。
  - 400 lines: **1²2³8⁴⁹** = fixed lines2本、size2 orbits3個、size8 orbits49個。
    short orbits `[[65,287],[73,317],[118,188],[143],[196]]`、short pool8行
    `[65,73,118,143,188,196,287,317]`。
  更にseed1..5で5個のpoint-semireg order8 elementsを保存、全件同じline type
  `1²2³8⁴⁹`（round18では1989/47285標本全て同じtype）。order4点semireg元素も
  8個保存したが全line type `2⁴4⁹⁸`、C4 CP-SATはpilotがrunner割込みで
  結果なし、C4については何も主張しない。

  **(2) 既知10080のweight calibration: balanced0**
  tracked K3446 normalizer closureの全distinct10080 100-line masksを
  tの49 size8 line orbitsごとに重み付け。**49全ての重みが2（balanced）の
  既知coverは0/10080**。既知coversのdeviant long orbits数（重み≠2）は
  最小23・最大47、distribution:
  ```
  23:8,25:36,26:72,27:112,28:136,29:280,30:544,31:656,32:916,33:800,
  34:1128,35:1168,36:1036,37:1052,38:692,39:580,40:360,41:256,42:136,
  43:40,44:24,45:12,46:24,47:12
  ```
  （全10080保存）。よってC8 balanced sliceは既知censusとliteralに交わらず、
  仮に有効解が出れば新規explicit cover（ただし対称性を課さないので
  非対称とは限らない）。

  **(3) C8 balanced CP-SAT: 5元素×28 choices=140/140 INFEASIBLE**
  C8 line orbits long49個。各long orbitからちょうど2本=98本を選び、
  short pool8本からちょうど2本追加して合計100本。short choice C(8,2)=28を
  全列挙。各choiceでshort寄与を固定し、残り392 long linesにbinary x_l、
  49制約 `Σ_{l∈orbit}x_l=2`、400点で `Σ_{l∋p}x_l=2−short_load_p`。
  ```
    tested element indices   short choices each   CP-SAT result
    pilot element0           28                   28/28 INFEASIBLE
    element1                 28                   28/28 INFEASIBLE
    element2                 28                   28/28 INFEASIBLE
    element3                 28                   28/28 INFEASIBLE
    element4                 28                   28/28 INFEASIBLE
    合計 5 elements          140                  140/140 INFEASIBLE, FOUND0, UNKNOWN0
  ```
  各element wall約46–56秒（8 parallel processes×2workers）。timeoutなし。
  全feasible solution0なのでprofile/Aut解析対象なし。
  **独立cross-check**: element0をSciPy `milp`/HiGHSで再encodeし
  **28/28 INFEASIBLE**、7.48秒。CP-SAT statusと整合。

  **(4) 限界**
  負は明示5個のorder8要素のbalanced sliceに限定。全order8元素/全共役類を
  網羅せず、C4は未実行。balanced条件はt-invarianceではないが、別の隠れた
  対称性を持つ解を排除しない。新2cover・非対称2cover・固定Y0非存在の
  証明ではない。DRATなし。tracked `w37-balanced-c8-round19-20261226`0.79MB。
---

## 要約

Muse round18提案のsemiregular-balanced SATを初実装しました。明示symplectic
t（projective order8、points 8^50、lines1²2³8⁴⁹）の49 long orbits各2本＋
short pool2本からなるC8 balanced sliceは、5元素×全28 short choices =
**140/140 CP-SAT INFEASIBLE**（元素0は独立HiGHS MILPも28/28）、timeoutなし。
既知10080 coversはこのC8 balanced条件を**0/10080**しか満たさず（23–47 long
orbitsがdeviant）、sliceは既知censusと交わらない新規領域でしたが有効解は
得られませんでした。C4は未実行、全order8元素網羅でなく、新2cover非存在の
証明ではありません。
