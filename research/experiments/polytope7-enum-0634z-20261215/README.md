# polytope7-enum-0634z-20261215

7頂点tri/rect多面体の完全列挙（POLYTOPE7-TYPEWALK）とRECT-LIN・
MOD2-CSP排除・RECT-TAU補題の検証kit。定理の主張と証明は知識item
本文にある。本kitは列挙パイプライン全体と線形代数・F2組合せ
探索・恒等式を認証する。

## 内容

- `scripts/polytope7.py`: 列挙器。stdlibのみ・float不使用・
  決定論的（乱数不使用）。
  - Part A: Tutte頂点分割（vertex split）による3-connected型生成
    K4→n=5→6→7。分割は (頂点v, 割当f: N(v)→{0,1,2}) の自己同型
    orbit単位（all-0/all-1は次数1で不採用、all-2は辺収縮の逆として
    保持）。生成の完全性はTutteの収縮定理+ n=5,6での全ラベル付き
    グラフbrute-force一致で検証（3型/17型）。
  - Part B: 平面性はKuratowski細分の完全列挙（n≤7で厳密:
    K5細分は細分点≤2、K3,3細分は≤1を全列挙）。
  - Part C: 面構造はTutteのperipheral cycle定理（3-connected
    planarの面境界 ⟺ 誘導的+非分離サイクル）で直接構成し、
    辺正確2被覆・Euler・頂点リンク単一サイクル・dualの
    3-connectivity（Whitneyの一意性）で検証。
  - Part D: tri/rect型の分類 (F3,F4)・次数列・面格子。
  - 検証: 平面型数 2/7/34 = A000944、単体的型数 1/2/5 = A000109、
    K2382の縮退立方体・box-minus-cornerグラフの存在と面構造一致。
- `scripts/rectlin.py`: RECT-LIN検証器+RECT-TAU補題検証。
  stdlibのみ・Fraction・決定論的。
  - 各型の矩形面对角関係 q0+q2=q1+q3 の関係行列MのQ-行空間に
    サポート≤2（頂点一致）または=3（3点共線）の強制アフィン
    従属があるかを厳密に判定（rref・rowspace所属判定・カーネル）。
  - クロスチェック: 縮退立方体=線形排除再現・box-minus-corner=
    OPEN-LIN（K2382の幾何排除と整合）・正四角錐=OPEN-LIN
    （r=5∈ach(3)で実現可能）。
  - Part T: RECT-TAU補題の機械検証。恒等式
    |ρ(e)−c0|²−|e−c0|² = 4τh_e（ρ=2m−e, h_e=(e−m)·n,
    c0=m+τn）を直交整数対の矩形×τ∈{±3/2,±1,±1/2,0}×
    格子点e の全組合せ（約2.6万例）で厳密検証。τ=0でρが球面を
    保存し固定点がm∉L、Z³立方体witness（τh_e>0・反射点は厳格
    球外）、金字塔反例方位（τh_e<0・反射点は厳格球内=空性違反、
    (1,1,0)も球内でDelaunay胞でない）を認証。
- `scripts/mod2csp.py`: MOD2-CSP検証器。stdlibのみ・決定論的。
  - P1: r=7のon点はmod 2Lでpairwise distinct（K2380
    PARITY-BOUND）⟹ 7点がF2³の8クラス中7個を占有。
  - P2: 矩形面の4クラス和=0（対角関係のmod 2）。
  - 必要条件: φ: V→F2³∖{0} 全単射・全矩形面で和=0 が存在するか
    （ker_F2(M)の3次元部分空間Wの評価写像が全単射になるか）を
    全数探索。
  - クロスチェック: 正四角錐=MOD2-SAT（実現可能）・octahedron
    系=MOD2-SAT。
  - 独立検証: 全7!=5040全単射のブルートフォース（別パス・線形
    代数不使用）で28/28型の判定が一致（kit実行とは別セッション
    で実施・README開示）。
- `output/{polytope7,rectlin,mod2csp}-log.json`: 実行ログ（JSON）。
  polytope7: 28型の(F3,F4)・次数列・面格子（mask=正準形）。
  rectlin: 36型（n=5,6,7）の関係・rank・kernel次元・witness・
  判定。mod2csp: 36型のdimK・nW・判定。
- `output/run{1,2,3}.{log,err}`: 3回実行のstdout/stderr
  （各runで3スクリプトを順次実行・連結）。

## 結果

- `checks=222 failures=0`（polytope7）・`checks=26909 failures=0`
  （rectlin）・`checks=5 failures=0`（mod2csp）。
- 3回byte-identical（各スクリプトのstdout・JSONログとも）・
  stderr空・~9秒/run（3スクリプト合計）。
- 列挙: 7頂点tri/rect型は28型 = (10,0)×5, (8,1)×8, (6,2)×9,
  (4,3)×5, (2,4)×1。3-connected型はn=5,6,7で3/17/136型、
  平面型 2/7/34、単体的 1/2/5。
- 排除: RECT-LINで3型（縮退立方体の再現+新規2型: (4,3)の
  一致強制・中点強制）、MOD2-CSPで新規3型（(6,2)）。

## 開示

- 本kitは列挙と6型排除（+K2382幾何排除1型の整合）を認証する
  ものであり、r=7全体の不在証明ではない（21型open）。
- 生成の完全性はTutteの収縮定理（古典・外部依存）に基づく。
  実装はn=5,6のbrute-force一致と平面型数34=A000944一致で
  検証済みだが、n=7の3-connected型総数136自体は外部参照なし。
- 5040全単射ブルートフォース検証はkit実行外で実施（本READMEに
  開示・結果28/28一致）。
- kitのJSON/logに知識item番号は含めない（K2378の慣例）。
