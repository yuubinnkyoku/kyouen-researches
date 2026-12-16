---
id: K2533
title: "原始方向接頭和による Jarník 円上界の改良: maxCircle(n) < n（n ≥ 116）と M(n)=n の全称確定（全 n ≥ 17・奇数 open 完全消滅）・s_n ≥ LB'(n) の exact レジームの全 n ≥ 17 への拡張・N_12 = 163（K2532 の 182 から改善）・K2532/K2529 キットの第三者再現"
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
- primitive direction prefix sum cap P(k)
- oriented direction distinctness primitive vectors
- maxCircle(n) < n universal n >= 116
- M(n) = n all n >= 17 odd open eliminated
- chord vector primitive decomposition t_i w_i
- prefix average monotonicity P(k)/k
- N_12 = 163 exact s_n regime all n >= 17
- K2532 threshold 182 third-party reproduction
relations:
- type: extends
  target: K2532
  note: 補題V（K2486 補題1）のうち K2532 が使ったのは弱い帰結（ベクトル相異性 → S(m)）のみ。本項は補題V の本体（有向方向の相異性）を原始ベクトルの分解 v_i = t_i·w_i に落として S → P（原始方向接頭和）で閾値 182 → 116（b·(n−1) 規約・1.57 分の 1）。K2532 の閾値 182・S_lo(182)・b·181・最小性 S_hi(181) < b·180 を第三者として完全再現
- type: extends
  target: K2529
  note: 万有弦予算（補題B・b = 122901/23956）を (n−1) 規約で継承。K2529 の閾値 664 のグリッド最小値 min F_664 = 7159223977561343/10783042523136（D* = 507/64）と n=600..663 の正直性を第三者として完全再現
- type: extends
  target: K2486
  note: 補題 1（弦の方向区別・μ_i の厳密増加と全変動 < 2π）を計数側で完全に活用。K2486 の閾値 4913 → 664（K2529）→ 182（K2532）→ 116（本項）。逆向き平行弦は幾何的に可能（θ_j = θ_i + π）なので各無向方向は高々 2 本、P の二重列挙はこの制約下でタイト
- type: extends
  target: K2482
  note: M(n)=n の全称範囲を [17,136]∪[182,∞) から [17,∞)（奇数も含む）へ確定。奇数 open [137,181]（23 個）が完全消滅し、K2482 定理 3 の M(n) ≤ n+1（奇数 n ≥ 133）は今後不要。s_n の exact レジームが全 n ≥ 17 に拡張（N_12 = 163）
- type: extends
  target: K2478
  note: s_n ≥ LB'(n) = min{k ≥ 4 : n²−k ≤ C(k,3)(n−3)} の M(n)=n による供給域を [182,∞) から全 n ≥ 17 へ拡張。N_12 は 182 → 163 に改善、他の行（N_13..N_32 = 218..4493）は K2532 と一致
artifacts:
- path: research/experiments/circle-primitive-direction-cap-1615z-20261216/scripts/circle_primitive_direction_cap.js
  role: verifier
  note: 41 チェック（π≤355/113 Machin 型証明書・√2/√3 有理境界・原始/全体ベクトル列挙と r₂・Möbius 交叉・閾値 118/184/116/182 のピンと正直性・NM1 範囲 [116,117] とワイド [116,2000]・平均単調・[118,10⁵] 全数・K2529 min F_664 有理数完全一致・LB' 表・小盤全列挙 633,708 円で方向区別・予算・P/S 境界侵犯 0（平方根和の代数厳密比較・等号 790 例記録）・合成対照 40 万試行・wrap 正の対照・変異 6 点 kill）。BigInt 有理数・決定論的・約 30 秒
- path: research/experiments/circle-primitive-direction-cap-1615z-20261216/output/log.json
  role: data
  note: 全検査結果（allPass=true・41 checks・3 回 byte-identical・md5 ee9c63e9…）・s_n 3 表（新 exact・旧複合・改善行 k=12/16）・K2529/K2532 クロス値
- path: research/experiments/circle-primitive-direction-cap-1615z-20261216/README.md
  role: documentation
  note: 証明全文（補題V・B・P・A・閾値決定・有向 vs 無向のタイト性の注意）と導出値一覧
scope: 標準 n×n 整数格子盤（任意 n ≥ 3）。定理は初等幾何のみの全称命題で、有限実験・センサスに依存しない。解析的入力は π ≤ 355/113（Machin 型機械証明）・√2 ≤ 577/408・√3 ≥ 265/153 のみ（arcsin 凸性・三分法は不要）
evidence: universal_elementary_proof_with_exact_rational_machine_verification_of_the_primitive_direction_prefix_sum_threshold
---

# 原始方向接頭和による Jarník 円上界の改良

## 定義

K2478/K2482/K2486/K2529/K2532 と同一: **M(n) := n×n 標準整数格子盤内の単一の
直線または円が載せる格子点数の最大値**、maxCircle(n) := 円の側の最大、
M(n) = max(n, maxCircle(n))。**P(k)** := 互いに異なる「有向」方向を持つ原始
格子ベクトル（gcd(a,b)=1・(a,b) と (−a,−b) は別要素）の長さの昇順接頭和、
**S(k)** := 互いに異なる非零格子ベクトル（K2532 の短ベクトル和・比較対照）、
**b** = 2π√(2/3) の有理上界 122901/23956。

## 主定理（全称・証明つき）

**maxCircle(n) < n（全 n ≥ 116）。** したがって **M(n) = n（全 n ≥ 116・奇数も
含む）**。K2482/K2520 の [17,136] と合わせて **M(n) = n（全 n ≥ 17・奇数も
含む）**。**M(n)=n プログラムの奇数 open 区間は完全消滅**
（K2486 [137,4911] → K2529 [137,663] → K2532 [137,181] → 空）。

### 証明

**補題V（K2486 補題 1）**: 円周順の弦ベクトル v_i = 2R sin((α_{i+1}−α_i)/2)·
(−sin μ_i, cos μ_i)、μ_i = (α_i+α_{i+1})/2 は厳密増加・μ_m−μ_1 < 2π。
よって **m 本の弦の有向方向（角度 mod 2π）は互いに異なり**、v_i は互いに
異なる非零格子ベクトル。

**注意（タイト性）**: 補題V は逆向き平行（θ_j = θ_i + π）を禁じない
（同一円上に中心角 0°,10°,180°,190° の 4 点 → 2 本の弦が逆向き平行）。
各無向方向には高々 2 本。P の二重列挙（両向きを別要素）はこの制約下で
ちょうどタイト。無向重複まで禁じた半空間列挙（閾値 57）は根拠なし。

**補題B（K2529 万有弦予算・K2532 規約）**: Σ|v_i| ≤ 2π√(2/3)·(n−1) ≤ b·(n−1)。

**補題P（原始方向接頭和・新規）**: Σ|v_i| ≥ P(m)。
証明: v_i = t_i·w_i（w_i は v_i 方向の原始格子ベクトル・t_i ≥ 1 整数）と分解
すると |v_i| = t_i|w_i| ≥ |w_i| で、w_i は互いに異なる有向方向を持つ。
K2532 補題S と同じ順序論法で Σ|w_i| ≥ P(m)。∎

**補題A（K2532 補題A と同一）**: P(k)/k は広義単調増加。

**閾値（BigInt 有理数・2⁻⁶⁰ 固定小数点）**: b·(n−1) 規約で
P_lo(116) > b·115（余裕 3582587480496068283305/1726211722772601634816 =
2.07540…）・最小性 P_up(115) ≤ b·114（−0.60456）。b·n 規約では
n₀ = 118（余裕 7958050965183766834199/3452423445545203269632 = 2.30506…・
最小性 P_up(117) ≤ b·117）。n ∈ {116,117} は直接検査、n ≥ 118 は補題A から
P(n)/n ≥ P(118)/118 > b。m ≥ n と仮定すると補題P・B で
b·(n−1) ≥ Σ|v_i| ≥ P(m) ≥ P(n) > b·(n−1) となり矛盾。∎

## 系

1. **M(n) = n の全称範囲は [17,∞)**（K2482/K2520 の [17,136] ∪ 本項の
   [116,∞)・奇数も含む）。奇数 open は完全消滅。K2482 定理 3 の
   M(n) ≤ n+1（奇数 n ≥ 133）は今後不要。
2. **s_n ≥ LB'(n) の exact レジームが全 n ≥ 17 に拡張**（旧レジームは奇数
   137..663 が safe LB''(M ≤ n+1)）。up-set 閾値表（k → min n ≥ 17）:
   7→17・8→32・9→53・10→82・11→118・**12→163**・13→218・14→284・15→362・
   **16→453**・17→558・18→678・19→814・20→967・21→1138・22→1328・23→1538・
   24→1769・25→2022・26→2298・27→2598・28→2923・29→3274・30→3652・31→4058・
   32→4493。K2532 表からの改善は **N_12: 182 → 163** のみ（他行は一致）。
   奇数 163..181 の 10 個は s_n ≥ 12 が exact に（旧 safe では 11）。
3. **K2532 の第三者再現**: S・b·(n−1) で閾値 182・S_lo(182) =
   930.5090602332745（公刊 ≈ 930.50906023319 と 1.4×10⁻¹⁰ 一致）・
   b·181 = 928.5807730839873（桁まで一致）・最小性 S_up(181) ≤ b·180。
   b·n 規約では 184 = K2532 の n₁。
4. **K2529 の第三者再現**: min F_664 = 7159223977561343/10783042523136
   （D* = 507/64）が完全一致・n = 600..663 の正直性も再現。

## 位置づけ・限界

- 定理・系は**全称命題**。新規性は計数側（補題P）のみ: K2532 は補題V の弱い
  側（ベクトル相異性 → S）を使い、本項は本体（有向方向の相異性 → 原始分解 →
  P）を使った。閾値は 664（K2529）→ 182（K2532）→ **116**（本項）。
  解析的入力は π ≤ 355/113・√2 ≤ 577/408・√3 ≥ 265/153 の 3 定数。
- n₀ = 116 は手法の閾値。115 では P_up(115) ≤ b·114 で証明不能
  （最小性は機械検証）。M(n)=n の全称確定に閾値 136 未満は十分であり、
  116 と 118 の差は主張に影響しない（b·n 版のみでも [17,∞) は成立）。
- 小盤全列挙 n=3..12・633,708 円（K2529 公刊数と完全一致）で弦ベクトル
  相異・有向方向相異・予算 Σ|v| ≤ b·n・P(m) ≤ Σ・S(m) ≤ Σ の侵犯が 0
  （P 境界は平方根和の代数厳密比較・真の等号 790 例を tightEq として記録）。
- maxCircle(n) の明示上界は O(n^{2/3})（K2486/K2529 と同じ漸近）。
  真の漸近は n^{o(1)} 程度と予想される（不変）。
- s_n の上界には一切触れない。11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。

## 検証キット

research/experiments/circle-primitive-direction-cap-1615z-20261216/
（scripts 1 点・output 1 点・README・MANIFEST-sha256・計 4 ファイル）。
実行 `node scripts/circle_primitive_direction_cap.js`（依存なし・決定論的・
約 30 秒）。41 チェック allPass・3 回 byte-identical・変異 6 点 kill。
