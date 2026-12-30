id: K8198
title: CAPS τ_j(w) 爆発則 — 定理T1 (R(∞;w,j) = lim(g−At) の完全閉形式、s2 分母の (w−2)t 修正により K8187 W1 の O(1) 項を明示化)・定理T2 (第二次係数 c(w,j) の閉形式、g = At+R(∞)+c/t+O(t⁻²))・系T2b (w=4 の P 厳密公式 P = [9j−15/2−4r(3+σ₁)]/(1+4r) と偏差の因数分解 d_j = (2/3)^{j−3}(j²−115j+66)/(3(1+4r))、符号反転は j=114/115 境界)・補題T3 (任意開始点 t₀ の明示的残差評価 |e₂| ≤ E₁(t₀)/t、幾何テール全定数明示)・定理T4 (τ 両側窓 min(j,⌈P−1−E₂/(Am)⌉) ≤ τ ≤ max(j,m,⌈P+1+(E₂+1)/(Am)⌉,⌈log₃((j+7)/A)⌉+1)、E₂ = |c|+E₁、ε しきい値は C(N−3,t−1) ≥ 3^{t−1} で処理)・定理T5 (**τ_j(4) = 9j−8 for all j ≥ 21**、per-j 厳密証明書 C1–C5 を j=21..2000 の全 1980 組で機械検証 + j≥2001 の一様尾部評価、3 区間分割 [j,3j) 粗い積評価/[3j,6j)/[6j,9j−9] 補題適用 + c>0 による t=9j−8 下界)・観察 (|τ−P|<1 が 71/71、τ=z 173例、τ₄=τ₅=⌈P⌉、精密則 t* は負結果)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: [caps-tau-explosion]
relations:
- type: extends
  target: K8187
  note: 残課題3「τ_j(w) の一般項・爆発則」の解決。W1 の g = At+O(1) を g = At+R(∞)+c/t+O(t⁻²) に精密化し O(1) 項を閉形式化。W5 の τ データ (τ₄..τ₁₀) は回帰ゲート G6 で完全再現。W3 の楔 (j≥6 は w≤w*(j)) と整合するグリッド (A>0 の 71 組) で窓と観察を確立
- type: extends
  target: K8186
  note: N0 積比率形式が Laurent 展開の基盤 (因子 ((w−2)t−p_i)/((w−1)t−q_i) の 1/t 展開)。N6 の τ 観察データを法則化: |τ−P|<1 は N6 データを含む 71 組で成立。s2 の分母が ((w−2)t−1)·((w−2)t) である点を確認 (2 を引くと O(1) 項が 0.576 ずれる — W1 の閉形式化の鍵)
- type: related
  target: K8188
  note: N5 (τ₅ の二次境界) の漸近形の独立再導出: P(5,w) = w²−3w+35/4−7/(2w)+O(w⁻²)、τ₅(w) = ⌈P⌉ (w≥4 観察)。35/4 定数は K8188 の境界式 w²−3w+8/9 と整合
- type: related
  target: K8185
  note: T4A (τ₄(w) = w+1) との照合: P(4,w)−w ∈ (0,1) 単調減少 → 0⁺、τ₄ = ⌈P⌉
- type: related
  target: K8195
  note: 残課題2「τ への両側評価の接続」の解決 (T4)。E₂ = |c|+E₁ の窓は全グリッドで τ を幅 O(E₂/(Am)) に局所化
- type: related
  target: K8197
  note: 同時刻の並走 fast-lane (2113z j45-nalt)。行レベル N_alt 構造 (k 方向) と本項の t→∞ 楔開始点 τ (t 方向) は相補的。K番号衝突の記録: K8197 は同レーンが 95d2f59a で先出版、本項は宣言 (840642f3) 後に K8198 へ採番変更 (03ec91a5 の amendment と整合)
artifacts:
- path: research/experiments/caps-tau-explosion-20261230/README.md
  role: proof
  note: T1/T2/T2b/T3/T4/T5 の完全手証明 (Laurent 係数抽出、E₁ 補題の導出、窓定理の両側、T5 の 3 区間分割と一様尾部 U1–U5)、観察の区別明示、検証器ゲート説明、エピステミック開示
- path: research/experiments/caps-tau-explosion-20261230/scripts/verify_tau_explosion.py
  role: verifier
  note: G0–G9 fail-closed 検証 (標準ライブラリのみ、int/Fraction 厳密、決定論的、~47秒、8,269 チェック 0 失敗)。G1 は級数算術による Laurent 係数の証明グレード抽出。G9 は T5 の per-j 証明書 1980 枚
- path: research/experiments/caps-tau-explosion-20261230/output/output_tau_explosion.json
  role: evidence
  note: 全ゲート報告 (all_pass: true、total_checks: 8269、total_failures: 0、ゲート別件数・最悪比込み)
- path: research/experiments/caps-tau-explosion-20261230/MANIFEST.sha256
  role: manifest
scope: 定理T1/T2/T2b/T3/T5 は全称 (手証明、w ≥ 4、j ≥ 4、t > (j−2)/(w−2))。T4 は A(w,j) > 0 かつ R(∞;w,j) < 0 を仮定 (R<0 は全グリッド 71 組で観察、一般未証明 — A>0 かつ R≥0 の組は適用外)。T5 は w=4・j ≥ 21 の全称 (j=19,20 は直接検査で成立も定理範囲外、j ≤ 18 は不成立)。有限部 (j=21..2000 の証明書、j=19..120 の τ 探索、71 組グリッド) は機械検証、尾部 (j ≥ 2001) は一様評価 (U1)–(U5) により (2/3)^{j−3} の指数的減衰が全マージンを支配)。観察 O1/O2/O3 は有限グリッドの観察であり全称主張しない (τ=z の正確な判定条件 τ=z ⟺ F(z) ≥ j+7 は自明な恒等式だが「常に成立」は観察)。τ は D<0 が続く場合未定義 (楔なし) — K8187 W3 の楔と整合し本項の主張は A>0 の組に限る。11×11 判定 (verdicts 不消費)・ゲーム勝敗には一切主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 機械検証 G0–G9 ALL PASS (標準ライブラリのみ、int/Fraction 厳密、8,269 チェック 0 失敗、~47秒): G0 N0 積比率 ≡ 二項係数 (180)、G1 Laurent 係数の級数算術抽出 ≡ 閉形式 A/R(∞)/c (117 組 × 6、証明グレード)、G2 収束 t|e| ≤ |c|+E₁ (142)、G3/G3b 補題T3 の t₀=3j/6j 検査 (6532、最悪比 0.076)、G4 窓定理全グリッド (355)、G5 |τ−P|<1・τ=z 71/71 (355)、G6 既知 τ 完全回帰 + 楔外全負 (41)、G7 T2b 符号構造・τ_j(4)=9j−8 j=19..120・τ₄/τ₅ 漸近 (422)、G9 T5 証明書 C1..C5+C3a/C4a 1980 組全 PASS (13860)。数値一致: R(∞) 残差 ~0.0003 @ t=6000 (初期ずれ 0.576 は s2 分母修正で解消)。直接 τ 探索: τ_j(4) = 9j−8 は j=19..120 全 102 値で厳密成立 (j=15..18 は漸近前で不一致)、既知 τ データ (τ₄=w+1、τ₅=w²−3w+8/9、τ₆={20,43,104,393}、τ₇={30,117}、τ₈={42,876}、τ₉(4)=54、τ₁₀(4)=67) 完全再現。
