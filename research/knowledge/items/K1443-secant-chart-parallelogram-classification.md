---
id: K1443
title: "正規形hyperovalの内部チャート（hinf=2）のチャート平行四辺形の完全分類: tangent chart は零和 u-集合（計数 q(q−1)(q−2)/24・全 h）[PROVEN・定理T]、conic-secant chart は μ₃-コセット ∪ {N}（計数 (q−1)/3 ⟺ h 偶数）[PROVEN・定理S]"
kind: theorem
status: proven
topics: [geometry]
aliases:
- "[PROVEN・全称] H={P(t)=(t²,t,1)}∪{INF=(1,0,0),N=(0,1,0)}、チャート平行四辺形の定義は K1442 と同一。内部チャート (|ℓ∞∩H|=2) は H の安定化群 (conic の PGL(2,q) は nucleus を保つ) のもとでちょうど 2 軌道: tangent chart (ℓ∞=P(t₀) の接線、{N,P(t₀)} を含む) と conic-secant chart (ℓ∞=2 conic 点を通る直線、N を含まない)。計数は軌道内でチャート非依存 [補題 O・PROVEN]。"
- "[PROVEN・全称] 定理T (tangent chart): u-座標 u(P(t))=1/(t+t₀) (有限 t≠t₀)、u(INF)=0 は チャートの H 点と GF(q) を全単射し、secant 方向は dir(x,y)=Φ(u_x+u_y) (Φ 単射) [補題T1]。chart-parallelogram ⟺ u 値の零和 4-集合。計数 q(q−1)(q−2)/24 (全 h・h 偶奇非依存)。型内訳: 4 有限点 (q−1)(q−2)(q−4)/24、INF+3 有限点 (q−1)(q−2)/6。"
- "[PROVEN・全称] 定理S (conic-secant chart・正規形 {0,1}: ℓ∞: X+Y=0): A-座標 A(P(t))=(t+1)/t (t∉{0,1})、A(INF)=1。方向公式 D1: dir(P(s),P(t))=A_sA_t+1、D2: dir(x,INF)=A_x+1、D3: dir(x,N)=(A_x+1)²、D4: dir(INF,N)=0 [補題S0]。chart-parallelogram は {x: A(x)∈λμ₃}∪{N} (μ₃=GF(q)* の 3 乗根群の乗法コセット λ ごとに 1 個) ちょうど。4 有限点・INF+3 有限点の場合は解なし (すべての平行四辺形が N を含む)。計数 h 偶数なら (q−1)/3 (N+3 有限点 (q−4)/3 + INF+N+2 有限点 1={P(ω),P(ω²),INF,N})、h 奇数なら 0。"
- "[FINITE・bookkeeping] brute 全 4-部分集合 (直接 PG 幾何) q=2..128: tangent 0/1/14/140/1240/10416/85344、secant 0/1/0/5/0/21/0 — 事前登録表と偏差ゼロ。min 決定方向数: tangent (q≥4) 3 → max_u(4)=q−2、secant h 偶数 3 → q−2、secant h 奇数 5 (q=8,32 実測) → max_u(4)=q−4 (external h 偶数 q=64 の 60=q−4 と同値・有限観察)。"
relations:
- type: resolves
  target: K1442
  note: K1442 残務「内部チャート (hinf≠0) の平行四辺形分類」を解決。external (h 奇数 (q+1)/3) と conic-secant (h 偶数 (q−1)/3) の相補的「3 で割る」構造を観察として記録 (全称的説明は未提出)。
- type: extends
  target: K1440
  note: チャート一般論 (hinf 区分) の内部側 (hinf=2) の平行四辺形構造を完全決定。|ℓ∞∩H|∈{0,2} につき正規形 H の全チャートクラスの平行四辺形分類は external (K1442) + 本項で完結。
- type: related
  target: K1441
  note: 'K1441 は external 側の max_u(t) 表。本項は内部側の t=4 セル (tangent: 全 h で平行四辺形あり max_u(4)=q−2、secant: h 依存) を与える。'
- type: related
  target: K1437
  note: 同一の u(S)=決定方向数 の定義体系。内部チャートでは ℓ∞∩H の 2 点は決して secant 方向にならない (3 点共線排除・機械検証済み)。
artifacts:
- path: research/experiments/ag2q-secant-chart-parallelogram-classification-20261130/PROOF.md
  role: proof
  note: 補題O (軌道分割)・補題T1・定理T・補題S0 (D1..D4)・定理S (場合分類 (i)-(iv))・計数 (ペア和ヒストグラム + partition-lattice Möbius の二重導出)・限界・開発バグ開示
- path: research/experiments/ag2q-secant-chart-parallelogram-classification-20261130/probe_k1443.js
  role: probe
  note: 決定的 (SEED=73006 未使用)。P1/P2 brute q≤128、P3/P4 軌道不変性 (全チャート q≤8/16・抽出 q≤32)、P5 代数的特徴づけとの全集合照合、P6 方向公式全ペア照合 q≤256、P7 構成的コセット PG 検証 q≤2048、P8 ヒストグラム計数 q≤2048、P9 H 点方向到達不能性
- path: research/experiments/ag2q-secant-chart-parallelogram-classification-20261130/verify_k1443.py
  role: verifier
  note: 完全独立実装 (桁ごと多項式環 GF・行簡約による直線/交点計算・別 brute)。V1..V11 計 22+ checks ALL_OK、2 走 byte 同一 (sha256 543a34b2…)
- path: research/experiments/ag2q-secant-chart-parallelogram-classification-20261130/out/probe_k1443.json
  role: data
  note: 公式出力・2 走 byte 一致 (sha256 dc34fc2d…)・宣言の事前登録表と実測の偏差ゼロ
- path: research/experiments/ag2q-secant-chart-parallelogram-classification-20261130/MANIFEST.md
  role: manifest
  note: 全 8 ファイルの sha256 表
- path: research/experiments/ag2q-secant-chart-parallelogram-classification-20261130/fresh_run.sh
  role: reproduce
  note: FRESH-RUN OK (probe 2 走 + verifier 2 走 byte 同一・計約 12 秒・全決定性)
scope: 定理は正規形 (conic+nucleus) hyperoval のチャートに限る。LS・monomial hyperoval への拡張は残務。secant h 奇数の min 決定方向数 5 は有限実測 (q=8,32) で全称主張ではない。方向公式の全ペア照合は q≤256、構成的コセット検証は q≤2048、brute は q≤128。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果も有限幾何 bookkeeping のみ)。
evidence: 宣言 a88e7d02 (HEAD pin 15ffa970・事前登録表・事前実行の開示つき) → kit 9ed3c729 (8 file fetch-back byte-exact) → 完了log + 本 item。probe 2 走 byte 一致・独立 verifier ALL_OK (2 走 byte 同一)・fresh_run 再実行 byte 同一・宣言の事前登録表 (brute 計数・型内訳・コセット計数・ヒストグラム値・minDet bookkeeping) と実測の偏差ゼロ。
---

# K1443: 内部チャート（hinf=2）のチャート平行四辺形の完全分類

## 主張

1. **軌道分割 [補題 O・PROVEN・全称]**: 内部チャートは tangent chart
   （ℓ∞ = P(t₀) 接線、ℓ∞∩H = {N, P(t₀)}）と conic-secant chart
   （ℓ∞ = P(t₁)P(t₂)、N を含まない）の 2 軌道のみ。conic の PGL(2,q) 作用は
   nucleus を保つので計数は軌道内でチャート非依存。
2. **定理 T [PROVEN・全称]**: tangent chart で u(P(t))=1/(t+t₀)、u(INF)=0
   とおくと平行四辺形 ⟺ u 値の零和 4-集合（方向は Φ(u_x+u_y) の単射像）。
   **計数 q(q−1)(q−2)/24（全 h）**。
3. **定理 S [PROVEN・全称]**: conic-secant chart（正規形 ℓ∞: X+Y=0）で
   A(P(t))=(t+1)/t、A(INF)=1 とおくと平行四辺形 = **{A ∈ λμ₃} ∪ {N}**
   （μ₃ の乗法コセットごとに 1 個）。**h 偶数なら (q−1)/3 個、h 奇数なら 0 個**。
   4 有限点・INF+3 有限点の平行四辺形は存在しない（すべて N を含む）。
   h 偶数のうち INF を含むのはただ一つ {P(ω), P(ω²), INF, N}。
4. **external との相補性**: external chart の平行四辺形は h 奇数で (q+1)/3
   （K1442）、conic-secant 内部チャートは h 偶数で (q−1)/3。tangent chart は
   全 h で q(q−1)(q−2)/24。正規形 H の全チャートクラス（external・tangent・
   conic-secant）の平行四辺形分類はこれで完結。

## 証明の骨子 (PROOF.md 参照)

- 方向の等しい 2 secant は頂点を共有しない（共有すれば同一直線で 3 点共線）
  ので、u=3 ⟺ K4 の 3 つの 1-因子の matching 方程式がすべて成立（頂点順非依存）。
- 定理T: t₀=0 正規形で dir(P(s),P(t))=(0,st,s+t)、dir(P(s),INF)=(0,s,1) は
  どちらも Φ(u_s+u_t)=1/(u_s+u_t) で、3 方程式が各々「u 総和 = 0」に同値。
  計数は「和 σ のペア数 m_σ=q/2 (σ≠0)、m_0=0・同じ和のペアは頂点共有しない」
  によるヒストグラム法と、partition-lattice Möbius（順序つき零和 distinct
  4 組 = q(q−1)(q−2)）の二重導出。
- 定理S: 方向公式 D1..D4 を直接計算で確定し、INF/N 含有で 4 ケースに分類。
  (i) 4 有限点: A_aA_b=A_cA_d 等から A_a=A_d が強制され矛盾。
  (ii) INF+3 有限点: A_a²=1 ⟹ A_a=1 ⟹ INF で矛盾。
  (iii) N+3 有限点: (A_b/A_c)³=1 ⟹ 原始 3 乗根 (h 偶数) で {A} = λμ₃。
  (iv) INF+N+2 有限点: A_s³=1、A_s≠1 ⟹ {P(ω),P(ω²),INF,N} の 1 個。

## 機械確認 [FINITE]

- brute（直接 PG 幾何・全 4 部分集合）q=2..128 が事前登録表と全一致
  （tangent 0/1/14/140/1240/10416/85344・secant 0/1/0/5/0/21/0、型内訳も）。
- 軌道不変性: 全 tangent（q≤16）・全 secant（q≤8）・tangent at INF・
  secant {∞,0}（q≤64）・抽出 20 secant（q=16,32）が同一計数。
- 代数的特徴づけ（零和集合・コセット集合）が brute の全集合と一致
  （q≤4 は集合として byte 照合）。
- 方向公式 D1..D4・T1 を全ペアで直接 PG 幾何と照合（q≤256）。
- 構成的コセット PG 検証（h 偶数 q≤2048・計数 1/5/21/85/341）。
- ℓ∞∩H の 2 点は決して secant 方向にならない（3 点共線排除・全チャート q≤32）。
- 独立検証器 V1..V11（別 GF 実装・行簡約幾何）ALL_OK・2 走 byte 同一。

## 残務 (次の高速レーン候補)

- LS・monomial hyperoval への拡張（K1441 の LS q=16 で 8 個/14 個の観察に
  対する型分類。正規形の A-座標/coset 構造の類似物があるか）。
- external (h 奇数 (q+1)/3) と conic-secant (h 偶数 (q−1)/3) の相補性の
  全称的説明。
- secant h 奇数の min 決定方向数 5（max_u(4)=q−4）の一般化・証明
  （external h 偶数 q=64 の 60=q−4 と同じ値・有限観察）。
- 予想 B（2t−3 則・K1441）の一般証明に向けた内部チャート側の max_u(t) 表拡張。

## 開示

- 宣言前実行（draft・probe・verifier・すべて決定的）は宣言 `a88e7d02` で開示済み。
- 開発バグ 2 件: (a) probe 初版の射影点正規化が実数除法で GF-比例点を別キー化
  （brute と閉形式の不一致で検出し GF 除法に修正）、(b) verifier V8 の
  h 奇数剰余チェック誤記（初回 FAIL で検出）。
