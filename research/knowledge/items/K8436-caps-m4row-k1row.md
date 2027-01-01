---
id: K8436
title: "CAPS クロス除数問題 t=0 列 k=1 行の完全閉形式と零点・符号の完全特徴づけ: Theorem K1-ROW-CLOSED (d_1(0)|(a,v) = NumL(a,1,v) = 3(a−5)·Π_{i=0}^{a−2}(v−i)・全 a ≥ 5・全 v ≥ 0・t=1 での t2/t6 の (t−1) 因子消滅と共通因子 F=Π_{i=0}^{a−2}(v−i) への帰着で括弧 [4(v−3)−2v+(a−1)−2(v−a+1)]=3(a−5) に閉じる手証明・engine 2,201点+係数リスト恒等 a∈[5,30] で機械検証) + Corollary K1-ZEROSET (a=5 は全 v で恒等的 0・K8435 A5-ZERO の1行再証明・a ≥ 6 では零点集合はちょうど v ∈ [0, a−2]) + Corollary K1-SIGN (a ≥ 6 で v ≥ a−1 のとき常に正・k=1 行は t=0 列で初めて閉形式・零点・符号がすべて完全決定された行・対角近傍行の v 階段構造と対極の明示的積公式)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, k1-row, closed-form, product-formula, zero-set, sign-structure, machine-certificate, structural-zero]
relations:
  - extends K8435
  - extends K8434
  - extends K8425
  - depends-on K8400
  - depends-on K8406
artifacts:
  - research/experiments/caps-m4row-k1row-20270101/README.md
  - research/experiments/caps-m4row-k1row-20270101/scripts/verify_k1row.py
  - research/experiments/caps-m4row-k1row-20270101/output/k1row_verification.json
  - research/experiments/caps-m4row-k1row-20270101/MANIFEST.sha256
scope: |
  K8435 の開放課題 (b) は k=1 行の一般 a での零点構造
  （NumL(a,1,v) の零点）だった。走査の結果、k=1 行が
  3(a−5)·Π_{i=0}^{a−2}(v−i) という単一の積公式で書けることが
  分かり、手証明・機械検証の両方で確定した。t=0 列の行のうち
  k=1 は初めて「閉形式・零点集合・符号」がすべて完全決定された。

  **Theorem K1-ROW-CLOSED (hand proof・機械検証)**: 全整数 a ≥ 5・
  全整数 v ≥ 0 について
    d_1(0)|(a,v) = NumL(a,1,v) = 3(a−5)·Π_{i=0}^{a−2}(v−i)。
  手証明: t=1 では t2 = (t−1)t·... と t6 = (t−1)t·... が (t−1) 因子で
  消える。残る4項は F := Π_{j=1}^{a−1}(v+1−j) = Π_{i=0}^{a−2}(v−i) を
  共通因子として持ち、
    t1 = 4·Π_{i=3}^{a−2}(v−i)·Π_{i=0}^{3}(v−i) = 4F(v−3)
    −2t3 = −2vF、−t4 = (a−1)F、−2t5 = −2F(v−a+1)
  なので NumL(a,1,v) = F·[4(v−3) − 2v + (a−1) − 2(v−a+1)]
  = F·(3a−15) = 3(a−5)·Π_{i=0}^{a−2}(v−i)。括弧の4項は v の一次式と
  して恒等的に 3a−15 に縮約する（v の係数 4−2−2 = 0、定数項
  −12+(a−1)+2(a−1)... 正確には −12+(a−1)−2(−a+1) = −12+a−1+2a−2
  = 3a−15）。検証: engine との数値照合 a∈[5,40]×v∈[0,60] + sparse
  （a=60, v=1000 まで）2,201点、および手証明の因数分解を v の
  係数リスト多項式として再構築する恒等確認 a∈[5,30]（kit G2、
  零多項式の正規化に注意: a=5 では両辺とも零でリスト長が異なる
  ため末尾ゼロを除去して比較）。

  **Corollary K1-ZEROSET**: a=5 では 3(a−5) = 0 により全 v で
  恒等的 0（K8435 A5-ZERO の1行再証明）。a ≥ 6 では
  3(a−5) > 0 で Π_{i=0}^{a−2}(v−i) の根はちょうど
  v ∈ {0, 1, ..., a−2}、よって零点集合はちょうど [0, a−2]
  （kit G3 が a∈[6,40] で零点と非零点の両側を列挙検証）。

  **Corollary K1-SIGN**: a ≥ 6・v ≥ a−1 では全因子 (v−i) > 0 かつ
  3(a−5) > 0 より d_1(0)|(a,v) > 0（kit G4 が a∈[6,40]×
  v∈[a−1, a+40] で検証）。つまり k=1 行は零点集合の外でいたる
  ところ正であり、対角近傍行（k = a−O(1)、K8430/K8432/K8434/
  K8435 の v 階段符号地図）と対極の、階段のない明示的積構造を
  持つ。t=0 列の「行の完全決定」は k=1 が最初である。

  **K8434/K8435 との接続**: j=5 スライスの a=5 全 v 零点
  （A5-ZERO）は本定理の a=5 インスタンスそのものであり、
  j=4 スライスの v=1, a=5 零点（K8434）は k=2 行の同系の
  小 a 機構の現れ。K8425 AK1-UNIV の a=k+1 例外行（k=1 では
  a=2 で定義域外だが、k=2 では a=3、...）との一般関係は
  次課題。

  **開発中の実際の誤り（記録）**: (i) kit G2 の初回実装は零
  多項式の係数リスト長の違い（[0]×6 vs [0]×4）で a=5 が
  「不一致」となり、末尾ゼロ除去の正規化で解決。

  **開放課題**:
  (a) k=2 行（d_2(0)|(a,v) = NumL の2次差分）の同種の積公式
      探索: k=1 で (t−1) 因子による項消滅が鍵だったが、k=2 では
      t=0,1 の2点評価が必要で単純な積構造にはならない可能性が
      高い。有限走査で構造を確認する価値あり。
  (b) K1-ROW-CLOSED の v 方向の読み替え: 固定 v で a が動くとき
      d_1(0)|(a,v) = 0 ⟺ a ≤ v+2（a ≥ 6）という a 方向零点
      半平面。これは AK1-UNIV の例外行構造の v≥4 側の補完に
      なるか。
  (c) j=6 スライス（K8435 開放課題 (c) から継続）。
