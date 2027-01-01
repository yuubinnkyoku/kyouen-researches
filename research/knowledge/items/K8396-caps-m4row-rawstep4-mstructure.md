---
id: K8396
title: "CAPS クロス除数問題 m=4 行: RAW-STEP-4 証明書ファミリーの M 依存性構造調査 + **Lemma DELTA4-ORIGIN (全称・全 M ≥ 2・証明済み): Δ₄(0,0) = 20(M+4)!(M+5)! > 0** (Ψᵤ(0,0) = −u(M+1+u)!・Ψᵤ(0,1) = −(u+1)(M+1+u)! の点評価から導出・M=1 は唯一の例外で b00(1) = 2·20·5!·6!)・b00 比は (M+5)(M+6) の系として全 M ≥ 2 で確定・**センサス: Δ₄ offset-0 象限は M ∈ {1..30} 全てで全非負 (M=0 のみ 14 個の負係数・R-MONO 機構は M=0 を除いて一切崩れない・境界スライス M ∈ {1..4} でも単調性は健全で失敗はアンカー margin(2,2) ≤ 1 のみ)**・Ψ₃/Ψ₄ e0=1 象限は M ∈ {3..30} 全てで全非負 (b00 < 0 はちょうど M ∈ {0,1,2})・D₄-exact は M ∈ {1..30} 全てで全係数非負 (M=0 は全 15 係数が負)・次数はそれぞれ 2M+10・M+4/M+5・3M+18 (M=0 のみ 14)・アンカー margin(2,2)(M) を M ∈ {1..40} で厳密計算 (a = 3M+1): M ∈ {1..4} で ≤ 1・M ∈ {5..40} で > 1・[2..40] で狭義単調増加 (M=1→2 で dipping のみ非単調)・M ∈ {5..12} は K8390/K8391/K8392 公開アンカーと厳密一致 — **新予想 RAW-STEP-4-GEN (a)〜(d): (a)+(b)+(c)+(d) と証明済みチェーン (P3)〜(P6) から RAW-STEP-4 が全 M ≥ 5 で従う (予想 RAW-STEP-4-M≥5 の完全解決ルート)・残差は証明書 3 ファミリーの M 非負性のみ**"
kind: experiment
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, rawstep4-family, m-dependence, certificate-families, delta4-origin-lemma, closed-form-evaluation, b00-closed-form, census, conjecture-rawstep4-gen, general-m-induction-design, r-monotonicity, v-monotonicity, quadrant-coordinates, anchor-monotonicity, cross-kit-regression]
relations:
  - extends K8392
  - extends K8391
  - extends K8390
  - extends K8389
  - extends K8384
  - supports K8394
  - supports K8393
artifacts:
  - research/experiments/caps-m4row-rawstep4-mstructure-20270101/README.md
  - research/experiments/caps-m4row-rawstep4-mstructure-20270101/scripts/verify_rawstep4_mstructure.py
  - research/experiments/caps-m4row-rawstep4-mstructure-20270101/output/rawstep4_mstructure_verification.json
  - research/experiments/caps-m4row-rawstep4-mstructure-20270101/MANIFEST.sha256
scope: |
  K8390/K8391/K8392 で RAW-STEP-4 (s₄ > (M+5)s₃) の証明済み帯域が
  M ∈ {5..12} になった直後、**一般 M 証明に必要な証明書ファミリーの
  M 依存性**を厳密整数演算で測定し、**1 つの全称補題を証明し**、
  残る一般化予想を センサス裏付けつきで定式化した。

  **Lemma DELTA4-ORIGIN (全称・全 M ≥ 2・証明済み)**:
  Δ₄(0,0) = 20(M+4)!(M+5)! > 0。ただし Δ₄ は一般 M 閉形式
  (K8384 スコープ) の R-MONO 比較多項式
  Δ₄ = (4v+c+5)Ψ₄(v,c)Ψ₃(v,c+1) − (3v+c+4)Ψ₄(v,c+1)Ψ₃(v,c)。
  **証明** (build_psi 積構造からの代数導出・全ステップを G2/G3
  ゲートで機械横断検証): t = M+1+u として v = 0 で評価すると
  (i) A(0,c) = (t−4)!・Q4 = Q3 = 0 (両者とも因子 T = tv を持つ)
  より Br(0,c) = t·(−(u+c))·(t−1)(t−2)(t−3)・
  (ii) B(0,c) = Π_{k=−M+1..u}(c+k) は因子 k = −c を含むため
  c ∈ {0,1} で 0 (M ≥ 1 / M ≥ 2)・
  (iii) よって **Ψᵤ(0,0) = −u·t! = −u(M+1+u)!**・
  **Ψᵤ(0,1) = −(u+1)·t! = −(u+1)(M+1+u)!** (u ∈ {3,4})。
  代入すると Δ₄(0,0) = 5·(−4)(M+5)!·(−4)(M+4)! −
  4·(−5)(M+5)!·(−3)(M+4)! = (80−60)(M+4)!(M+5)! = 20(M+4)!(M+5)!。
  **系**: offset-0 象限 Newton テーブルの b00(M) = 20(M+4)!(M+5)!・
  b00(M+1)/b00(M) = (M+5)(M+6) (全 M ≥ 2)。**M=1 は唯一の例外**
  (B(0,1) に零因子がなく b00(1) = 3456000 = 2·20·5!·6!)・
  M=0 は b00(0) = 207360。

  **センサス事実 (機械検証済み有限帯域・全称主張ではない)**:
  - Δ₄ offset-0 象限: M=0 で 14 個の負・**M ∈ {1..30} 全てで 0 個**
    (R-MONO 機構は M=0 を除いて一切崩れない。境界スライス
    M ∈ {1..4} でも単調性は健全で、RAW-STEP-4 の失敗は
    アンカー margin(2,2) ≤ 1 のみ)。次数 2M+10。
  - Ψ₃/Ψ₄ e0=1 象限: 負の個数 6/9 (M=0)・2/2 (M=1)・1/1 (M=2)・
    **M ∈ {3..30} 全てで 0 個**。b00 < 0 はちょうど M ∈ {0,1,2}
    (正値性の崩壊は象限の原点から始まる)。次数 M+4 / M+5。
  - D₄-exact: M=0 で全 15 係数が負 (b0 = −71383767417667584000)・
    **M ∈ {1..30} 全てで 0 個**。次数 3M+18 (M=0 のみ 14)。
  - アンカー margin(2,2)(M) (盤面 a = 3M+1) を M ∈ {1..40} で
    厳密計算: M ∈ {1..4} で ≤ 1・M ∈ {5..40} で > 1・
    **[2..40] で狭義単調増加** (非単調は M=1→2 の dipping のみ)。
    M ∈ {5..12} は K8390/K8391/K8392 の公開アンカーと厳密一致。
  - **M=0 は唯一の完全汚染スライス** (4 ファミリーすべてが負を
    持つ)。M ∈ {1,2} は Ψ 象限のみ汚染。M ∈ {3,4} は証明書は
    完全に清浄だがアンカー ≤ 1。M ≥ 5 は完全清浄 + アンカー > 1。

  **新予想 RAW-STEP-4-GEN (センサス裏付け・K8396 で定式化)**:
  (a) Δ₄ offset-0 象限は全 M ≥ 1 で全非負
      [センサス M ∈ {1..30}・原点は M ≥ 2 で全称証明済み]
  (b) D₄-exact は全 M ≥ 1 で全係数非負 [センサス M ∈ {1..30}]
  (c) Ψ 象限 (e0=1) は全 M ≥ 3 で全非負 [センサス M ∈ {3..30}]
  (d) margin(2,2)(M) は M ≥ 2 で狭義単調増加 [センサス M ∈ {2..40}]。
  **(a)〜(d) と証明済みチェーン (P3)〜(P6) から RAW-STEP-4 が
  全 M ≥ 5 で従う** (予想 RAW-STEP-4-M≥5 の完全解決ルート)。
  残差は証明書 3 ファミリーの M に関する非負性のみで、各ファミリー
  の M 構造 (次数 2M+10・M+4/M+5・3M+18) と原点の全称値は確定済み。

  **クロスレーン注記**: 本実験の実行中に 0415z fast-lane が
  RAW-STEP-3-M7/M8 (K8393) と RAW-STEP-3-M9..M12 (K8394) を出版。
  K8388 (M ≤ 6) と合わせ、K8391/K8392 が条件付きとしていた
  D(p,4) の位数 3 条件が解消され、**D(p,4) 全行正値性は
  M ∈ {6..12} で無条件確定**となった。

  いつもの通り: check.py/build.py 未実行 (本セッションは PC 到達不可)・
  11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep4-mstructure-20270101/
  (README.md・scripts/verify_rawstep4_mstructure.py・
  output/rawstep4_mstructure_verification.json・MANIFEST.sha256):
  7 ゲート **2,185 チェック・0 失敗・ALL GATES PASS・決定論的
  (再実行で全数値完全一致・elapsed のみ変動)・stdlib のみ・厳密
  整数/Fraction・fail-closed (~81 秒)**。G1 は閉形式の生エンジン
  恒等検証 (M ∈ {1..12}・v ∈ [2,10] 全 c・s₃/s₄)。G2 は補題の
  点評価 Ψᵤ(0,0) = −u(M+1+u)!・Ψᵤ(0,1) = −(u+1)(M+1+u)! を
  M ∈ [2,30]・u ∈ {3,4} で検証。G3 は Δ₄(0,0) = 20(M+4)!(M+5)! を
  M ∈ [2,30] で直接評価検証 + M=1 例外ピン + 比率系。G4 は
  Δ₄ offset-0 象限を M ∈ [0,30] で newton2d 再構成し負係数個数
  (M=0: 14・それ以外 0)・次数 2M+10・b00 (G3 の直接評価と
  テーブル経由の二重導出) を検証。G5 は Ψ₃/Ψ₄ e0=1 象限の
  負係数パターン・次数・b00 符号パターンを M ∈ [0,30] で検証。
  G6 は D₄-exact の負係数パターン (M=0: 全 15 係数負・b0 ピン)・
  次数 3M+18 を検証。G7 はアンカー margin(2,2)(M) の pinned
  厳密値 40 点 (M ∈ [1,40])・gt1 ⟺ M ≥ 5 パターン・[2..39] の
  狭義単調性・K8390/K8391/K8392 公開アンカー回帰を検証。
