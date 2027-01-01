---
id: K8438
title: "CAPS クロス除数問題 Conjecture TT-POSITIVITY (K8406) の t∈[4,12] 完全解決と定義域の決定: Theorem TT-POS-4-12 (全整数 t∈[4,12]・a≥max(6,t+1)・整数 v≥⌊(a−1−t)/t⌋+1 で NumL_a(a,t,v)>0・K8406 の t∈{1,2,3} と合わせ t∈[1,12] で予想完全証明) + Lemma G-SUB (置換 z:=tv−(a−1−t) で公開 Q 公式の全因子が整数線形形式に帰着し G_t(a,z) が整数係数2変数多項式になる・z≥1⟺v≥閾値+1) + Corollary DOMAIN-SHARP (予想の文字通りの「a≥6」は偽: NumL(5,4,v)<0 (∀v≥1)・NumL(6,10,1)=−50803200・NumL(t,t,1)<0 (t∈{6,7}) の境界反例を記録し正しい定義域 a≥max(6,t+1) が K8406 G3 センサス定義域（18306点・再計算で一致確認）と恰好一致することを確定) + 再帰的单調性証明書（実数上の p′>0 閾値の再帰的証明と有限区間の直接評価による完全決定手続き・Sturm 列不要）"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, tt-positivity, conjecture-resolution, domain-refinement, integer-lattice-substitution, bivariate-polynomial, monotonicity-certificate, sign-structure, machine-certificate, boundary-counterexamples]
relations:
  - resolves K8406
  - extends K8406
  - extends K8417
  - extends K8409
  - extends K8411
  - extends K8436
  - depends-on K8400
artifacts:
  - research/experiments/caps-m4row-ttpos-20270101/README.md
  - research/experiments/caps-m4row-ttpos-20270101/scripts/verify_ttpos.py
  - research/experiments/caps-m4row-ttpos-20270101/output/ttpos_verification.json
  - research/experiments/caps-m4row-ttpos-20270101/MANIFEST.sha256
scope: |
  K8406 T-FACTOR は NumL = W·Q の積分解を確立し、t∈{1,2,3} の
  THRESHOLD を証明したが、Conjecture TT-POSITIVITY (t≥4) は
  「Q_{a,t} の符号解析が開放課題」として残っていた。本項目は
  これを t∈[4,12] で完全に解決し、さらに予想の定義域が
  文字通りには偽であることを反例で示し、正しい（かつセンサス
  定義域と恰好一致する）形 a≥max(6,t+1) を確定する。

  **Theorem TT-POS-4-12 (機械証明書 + hand 構成)**: 全整数
  t∈[4,12]、全整数 a≥max(6,t+1)（t=4: a≥6、t∈[5,12]: a≥t+1）、
  全整数 v≥⌊(a−1−t)/t⌋+1 について NumL_a(a,t,v) > 0。
  K8406 の t∈{1,2,3} と合わせ、Conjecture TT-POSITIVITY は
  t∈[1,12] で完全証明。

  証明構成（各ステップは kit で機械検証）:
  (P1) NumL = W·Q（K8406 出版 hand proof。kit G1 が per-(t,a)
      厳密多項式除算で再検証: t∈[4,12]×a∈[定義域,t+22] 197件、
      剰余ゼロ+商が公開 Q 公式と多項式として一致）。
  (P2) W>0（hand）: 各因子 tv−m (0≤m≤a−1−t) は
      tv−m ≥ tv−(a−1−t) ≥ 1。
  (P3) **Lemma G-SUB**: 置換 z := tv−(a−1−t)。整数 v≥閾値+1
      ⟺ 整数 z≥1（t·⌊y/t⌋ ≥ y−(t−1) による hand 計算）。
      公開 Q 公式の全因子は tv−i→a+z−1−t−i、tv+s→a+z−1−t+s、
      t(v+1)−a−s→z−1−s、t(a−t−2v)→(t−2)a−2z−t²+2t+2 と
      すべて整数線形形式になり、G_t(a,z) :=
      Q_{a,t}(v)|_{tv=a−1−t+z} は整数係数2変数多項式
      （スケール因子 t^{t−1} 不要）。kit G2 が単変数 Q 公式との
      4080点グリッド照合で確認。
  (P4) 係数ゲート: t∈[5,12] の全 z-係数 D_{t,k}(a) は整数
      a≥t+3 で非負、リード [z^{t−1}]G = 3t(a−5)>0（K8417
      Q-LEAD の 3t^t(a−5)/t^{t−1} と整合、kit G3 が恒等式
      p=[−15t,3t] を直接検証）。t=4 は a≥6 で全係数非負
      （z²係数は (a−6)(a−4) 型で a=6 でちょうど0）。よって
      z≥1（実数でも可）で G>0。
  (P5) 例外行: a=t+1, t+2（t∈[5,12]）では閾値+1=1 であり、
      単変数 Q_{a,t}(v) が全整数 v≥1 で正（kit G4、16行）。
      t=4 は a=6 が (P4) に含まれるため例外なし。
  (P6) 結論: NumL = W·Q > 0（kit G5 センサス 19,174件 +
      a=200/500/1000 スパース点）。

  **再帰的单調性証明書**: (P4)(P5) の各正値性主張は
  「p(a)>0 (∀整数 a≥A₀)」を、lead(p)>0・p′>0 (∀実数 x≥A₁)
  の再帰的証明書・[A₀,max(A₁,A₀)] の直接厳密評価、で閉じる
  完全決定手続きで証明する。Sturm 列・根の隔離・浮動小数点
  いずれも不要で、stdlib の整数/Fraction 演算のみ。

  **Corollary DOMAIN-SHARP**: K8406 の予想の文字通り「a≥6」は
  偽。境界反例（kit G6 が記録的事実として検証）:
  - t=4, a=5 (=t+1): NumL(5,4,v) < 0 for ALL v≥1（a=5 退化
    スライス、K8417 (iii) の lead 消滅と整合）。
  - a≤t: NumL(6,10,1)=−50803200、NumL(6,12,1)<0 など多数。
  - a=t: v=0 は構造的零（t4 の前置因子 t−a=0 かつ他5項は
    すべて tv 因子を持つ）。v=1 は t∈{6,7} で負、t∈[8,12] で
    正（a=t 行の符号は t によって分岐する記録的事実）。
  正しい定義域 a≥max(6,t+1) は K8406 G3 センサスの実際の
  定義域（t∈[1,10]、a∈[max(6,t+1),40]、v∈[⌊(a−1−t)/t⌋+1,60]）
  と恰好一致し、点数 18306 の再計算が一致（kit G6）。
  t≤5 では max(6,t+1)=6 であり元の言い方がそのまま正しい。

  **開発中の実際の誤り（記録）**: (i) 単変数 Q 公式実装が最初
  C_t 項の因子 t を落とし、2変数 G 構築との交差検証グリッドが
  (a−t−2v)C_t=0 の点以外で不一致を検出して発覚。
  (ii) NumL_poly の t4 項に過剰な v 因子と符号誤り（G1 の商
  不一致で発覚）。(iii) センサス点数計算のオフバイワン
  （61−thr vs 60−thr）。

  **開放課題**:
  (a) t≥13 への延長: 同じパイプライン（G-SUB + 係数非負
      証明書 + 例外行証明書）は t によらず動くはずで、
      残るは係数多項式の非負性が a≥t+3 で全 t で成り立つか
      （t∈[4,12] では例外は a=t+2 のみと確認済み）。
      **Conjecture TT-GEN**: 全 t≥4 で (i) D_{t,k}(a)≥0
      (整数 a≥t+3)、(ii) G_{t+2,t}(z)>0 (整数 z≥t−1)、
      (iii) G_{t+1,t}>0 (v≥1)。これが真なら TT-POSITIVITY は
      全 t で a≥max(6,t+1) で成立。
  (b) a=t 行の符号の t 分岐（t∈{6,7} 負 vs t≥8 正）の構造。
  (c) a=t+1 行の奇数 t での正の重根現象（sympy Sturm で
      t∈{5,7,9,11} に正実根1個（重根）を観測、整数 v では
      零点なし）の一般特徴づけ。
