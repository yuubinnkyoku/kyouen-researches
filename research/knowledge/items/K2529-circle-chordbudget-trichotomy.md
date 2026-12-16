---
id: K2529
title: "弦予算三分法による Jarník 円上界の改良: maxCircle(n) < n（n ≥ 664）と M(n)=n の全称範囲 [17,136]∪[664,∞)・奇数 open [137,663]（264 個）への縮小・s_n ≥ LB'(n) の有効域 [664,∞) への拡張"
kind: theorem
status: proved
topics:
- curve-size-census
- counting-bound
- geometry
- universal-theorem
- circle-lattice-points
- minimum-maximal-size
aliases:
- chord budget trichotomy wrap fits caseA
- universal chord budget 2pi sqrt(2/3) n
- maxCircle(n) < n universal n >= 664
- M(n) = n all n >= 664 both parities
- odd open range 137..663 finite 264
- wrap lemma Theta >= 2pi/3 two-cluster
relations:
- type: extends
  target: K2486
  note: 弦予算 (102/7)n = 14.571n を 2π√(2/3)·n ≈ 5.130n に改良し閾値 4913 → 664。補題 1（弦の区別）・補題 2（短弦パッキング）は変更なく引用。K2486 補題 3〜5（flip 計数・成分長・ラン統合）は三分法で置換され不要に
- type: extends
  target: K2482
  note: M(n)=n の全称範囲を [17,136]∪[4913,∞) から [17,136]∪[664,∞) へ拡張。奇数 open を [137,4911]（2388 個）から [137,663]（264 個）へ 9.04 分の 1 に縮小。s_n universal 表のレジーム構成（n ≥ 664 は exact・奇数 137..663 は safe M ≤ n+1）を継承
- type: extends
  target: K2478
  note: s_n ≥ LB'(n) = min{k ≥ 4 : n²−k ≤ C(k,3)(n−3)} の M(n)=n による供給域を [4913,∞) から [664,∞) へ拡張（s_664 ≥ 17・LB'(4913)=32 は K2486 と整合）
- type: related
  target: K0776
  note: 奇数 137..663 では M(n) ≤ n+1（K0776 経由）が safe 側のレジームとして残存
artifacts:
- path: research/experiments/circle-chordbudget-cap-1535z-20261216/scripts/circle_chordbudget_cap.js
  role: verifier
  note: 4565 チェック（π≤355/113 の Machin 型証明書・√2/√3 有理境界・n=3..12 全列挙 633,708 円での三分法・純粋形合成探索 30 万試行 wrap 4711 件侵犯 0・閾値 n₀=664 のグリッド決定・LB' 表・変異 5 点 kill）。BigInt 有理数・決定論的・約 2.3 秒
- path: research/experiments/circle-chordbudget-cap-1535z-20261216/output/log.json
  role: data
  note: 全検査結果（allPass=true・3 回 byte-identical・sha256 38d96400…）と s_n レンジ表（k=17..32・n ∈ [664,4913]）
- path: research/experiments/circle-chordbudget-cap-1535z-20261216/README.md
  role: documentation
  note: 証明（三分法・wrap 補題 B・閾値決定・単調チェーン）と K2486 との差分表
scope: 標準 n×n 整数格子盤（任意 n ≥ 3）。定理は初等幾何のみの全称命題で、有限実験・センサス・P(w) 表のいずれにも依存しない。解析的入力は π ≤ 355/113（Machin 型機械証明）・√2 ≤ 577/408・√3 ≥ 265/153・arcsin の凸性（arcsin x ≤ (π/2)x）のみ
evidence: universal_elementary_proof_with_exact_rational_machine_verification_of_the_constant_chain_and_threshold
---

# 弦予算三分法による Jarník 円上界の改良

## 定義

K2478/K2482/K2486 と同一: **M(n) := n×n 標準整数格子盤内の単一の直線または円が
載せる格子点数の最大値**、maxCircle(n) := 円の側の最大、M(n) = max(n, maxCircle(n))。
d = n√2 は盤の対角線 (n−1)√2 の上界（盤内 2 点の距離は ≤ d）。

## 主定理（全称・証明つき）

**maxCircle(n) < n（全 n ≥ 664）。** したがって **M(n) = n（全 n ≥ 664・奇数も含む）**。

### 証明

円 C（半径 R）が盤内の格子点 m ≥ 3 点を載せるとする（m ≤ 2 は自明に m < n）。
格子点を円周順に並べ、弦ベクトル v_i = P_{i+1} − P_i（mod m）とする。
Θ := 2 arcsin(d/(2R)) ∈ (0, π]（弦 = 2R sin(γ/2) ≤ d ⟺ min(γ, 2π−γ) ≤ Θ）。

**補題 A（弦予算三分法）**: 

- **(a) R ≤ d/2**: 内接多角形の周長 ≤ 円周より Σ|v_i| ≤ 2πR ≤ πd。
- **(b) R > d/2 かつ fits**（点集合がある Θ 弧に収まる ⟺ 最大間隔 γ_max ≥ 2π−Θ）:
  Θ 弧内の弦の和 ≤ 弧長 RΘ（|v| = 2R sin(γ/2) ≤ Rγ）+ 閉じ弦 ≤ d。
  arcsin の凸性（arcsin x ≤ (π/2)x）より RΘ ≤ πd/2。
  Σ|v_i| ≤ (1+π/2)d。
- **(c) R > d/2 かつ wrap**: 補題 B より Θ ≥ 2π/3 ⟹ sin(Θ/2) ≥ √3/2 ⟹ R ≤ d/√3。
  Σ|v_i| ≤ 2πR ≤ (2π/√3)d。

万有予算: **Σ|v_i| ≤ (2π/√3)d = 2π√(2/3)·n ≈ 5.130199n**
（max(π, 1+π/2, 2π/√3) = 2π/√3）。K2486 の (102/7)n = 14.571n の 2.84 分の 1。∎

**補題 B（wrap ⟹ Θ ≥ 2π/3・2 クラスタ論法）**: wrap と仮定（点集合はどの Θ 弧にも
収まらない ⟺ γ_max < 2π−Θ）。点 A を固定すると全点は A から距離 ≤ d、すなわち
中心角で [0,Θ] ∪ [2π−Θ, 2π] の 2 クラスタに属す。一方のクラスタが空なら
全点は 1 つの Θ 弧に収まり fits、矛盾。ゆえに両クラスタ非空。
クラスタ間の間隔は ≥ 2π−2Θ。各隣接間隔 γ は弦 ≤ d から γ ≤ Θ または γ ≥ 2π−Θ を
満たすが、wrap は後者を排除するので全間隔 ≤ Θ。よって 2π−2Θ ≤ Θ、
すなわち **Θ ≥ 2π/3**。∎

**Jarník 統合**: K2486 補題 1（弦は互いに異なる非零格子ベクトル）・補題 2
（|v| ≤ D の格子ベクトルは π(D+√2/2)² 個以下）と万有予算から

**m ≤ π(D+√2/2)² + (2π/√3)·n/D =: F_n(D)（任意 D > 0）。**

**閾値の決定**: 有理定数（π ≤ 355/113・√2/2 ≤ 577/816・
2π√(2/3) ≤ 2·(355/113)·(577/408)·(153/265) = 122901/23956 ≈ 5.130281）で
F_n(D) を BigInt 有理数で厳密評価。D グリッド k/64（k = 256..896）で最小化すると

- **n₀ = 664**: min F_664 = 7159223977561343/10783042523136 ≈ 663.9336 < 664
  （D* = 507/64・余裕 ≈ 0.0664）。n = 600..663 では min F_n ≥ n（境界の正直性）。
- **単調チェーン**: F_n(D*) は n の一次関数で傾き b/D* ≈ 0.6476 < 1
  （1 − b/D* = 356669/1012141 > 0）なので F_n(D*) − n は増大。
  F_664(D*) < 664 から全 n ≥ 664 で F_n(D*) < n（n ∈ [664,864] 全数 + 標本 ≤ 10⁶ を
  直接検証）。

ゆえに maxCircle(n) < n（全 n ≥ 664）。∎

### 系 1（M(n) の全称範囲・奇数 open の縮小）

行は常に n 点を載せるので M(n) ≥ n。K2482（M(n) = n・17 ≤ n ≤ 136・K2520 の
P(85)=34 反映）と合わせて **M(n) = n の全称範囲は [17,136] ∪ [664,∞)
（奇数も含む）**。奇数 open は **[137,663] の 264 個**に縮小
（K2486 単独では [137,4911] の 2388 個・9.04 分の 1）。
そこでは K2482 定理 3 の M(n) ≤ n+1 が有効。∎

### 系 2（s_n 全称下界の有効域拡張）

K2478 の計数必要条件（k ≥ 4 の極大安全集合は n²−k ≤ C(k,3)(M(n)−3) を要求）に
M(n) = n（n ≥ 664）を供給して **s_n ≥ LB'(n) = min{k ≥ 4 : n²−k ≤ C(k,3)(n−3)}
（全 n ≥ 664）**。閾値表（k → 最小 n）: 17→664・18→678・19→814・20→967・
21→1138・22→1328・23→1538・24→1769・25→2022・26→2298・27→2598・28→2923・
29→3274・30→3652・31→4058・32→4493。LB'(4913) = 32 は K2486 と整合
（レジーム境界で連続）。奇数 137..663 は safe 側（M ≤ n+1）の LB'' が残存。∎

## 上界の明示形

maxCircle(n) ≤ π(D*+√2/2)² + b·n/D*（D* = 507/64・b = 122901/23956・n ≥ 664）。
漸近形は K2486 と同一の O(n^{2/3}) で定数が 2.84 分の 1。真の漸近は n^{o(1)} 程度と
予想される（n = 26..33 で 24 点の 650 円など）。

## 位置づけ・限界

- 定理・系は**全称命題**。証明は初等幾何のみ（積和公式・面積比較・凸性・場合分け）。
  解析的入力は π ≤ 355/113（Machin 型公式の BigInt 有理数証明書）・√2 ≤ 577/408・
  √3 ≥ 265/153・arcsin の凸性の 4 点。数値判断（定数チェーン・閾値・s_n 表・
  単調チェーン）はすべて BigInt 有理数で機械検証（4565 チェック・allPass・
  3 回 byte-identical・変異 5 点 kill）。
- wrap 場合の実在性は純粋形（箱なし・仮定は全 pairwise ≤ d のみ）で検証:
  正の対照（R=0.55·d・角度 {0°,125°,232°,355°}・厳密 wrap・核心 3R² ≤ d² 成立）+
  ランダム反証探索 30 万試行（wrap 4711 件・核心・予算侵犯 0 件）。
  小盤（n ≤ 12）の格子円 633,708 個に wrap は 0 件（円が盤を 2 弧以上で横切る
  構成が必要なため・caseA/fits のみ）。
- n₀ < 664 の更なる低下は定数側ではほぼ枯渇（有理上界の損失は 1.6×10⁻⁴ オーダー）。
  構造的には補題 2 の π(D+√2/2)² の精密化（真値 ~πD²+O(D)）が次の候補。
- 奇数 n ∈ [137,663] の M(n) の決定、P(w) の w ≥ 86、s_n の上界には一切触れない。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。

## 検証キット

research/experiments/circle-chordbudget-cap-1535z-20261216/
（scripts 1 点・output 1 点・README・MANIFEST-sha256・計 5 ファイル）。
実行 `node scripts/circle_chordbudget_cap.js`（依存なし・決定論的・約 2.3 秒）。

## 追記（2026-12-16・1540z 実行・K2532 による閾値の更なる低下と本項キットの第三者 xcheck）

K2532（短ベクトル和）が本項の万有弦予算（補題B・b = 122901/23956）を継承し、
弦ベクトルの本数側を短ベクトル和下界（相異なる m 本の非零格子ベクトルの
長さ総和 ≥ S(m)）で支配することで、**maxCircle(n) < n の閾値を本項の 664 から
182 に改善**した（3.65 分の 1）。三分法（caseA/fits/wrap）と arcsin の凸性は
新しい証明には不要になり、解析的入力は π・√2・√3 の 3 定数に減った。
奇数 open は [137,663]（264 個）から [137,181]（23 個）へ、s_n ≥ LB'(n) の
有効域は [664,∞) から [182,∞) へ。本項の s_n レンジ表の N_12..N_16 = 664 は
domain-clip（n ≥ 664 の範囲で評価したことによるクリップ）で、真値は
N_12=182・N_13=218・N_14=284・N_15=362・N_16=453・N_17=558（K2532 が決定）。

また本項の検証キットに対する第三者 xcheck を
research/experiments/circle-chordbudget-xcheck-1540z-20261216/ に実施・出版した:
X0 fetch 正本の再 hash 3/3 PASS・git blob SHA 4 件のローカル再計算一致・
X1 出版スクリプト 3 回再実行が出版 output/log.json と byte-identical・
X2 外部変異 3 種（π 証明書定数・予算分子・予算分母）すべて CHK で kill・
X3 出版主張（n₀=664・D*=507/64・checkCount=4565・奇数 open 264 個）と整合。
SUMMARY PASS=7 BAD=0・3 回実行 byte-identical。
