---
id: K2534
title: "Barbier/Cauchy 周長・直径予算による Jarník 円上界の改良: maxCircle(n) < n（n ≥ 89）・閾値 116 → 89（予算側のみの改良）・K2533/K2532 キットの第三者再現（census 633,708 円・tightEq 790 完全一致）"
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
- Barbier Cauchy perimeter diameter budget pi sqrt2
- Cauchy projection formula perimeter equals integral of width
- maxCircle(n) < n universal n >= 89
- chord polygon convex perimeter at most pi times diameter
- budget constant B = 204835/46104
- K2533 threshold 116 third-party reproduction census 633708 tightEq 790
relations:
- type: extends
  target: K2533
  note: 計数側（原始方向接頭和 P(m)・補題P）を不変で使用し、予算側のみを改良（b = 2π√(2/3) → B = π√2・定数は √3/2 倍）。閾値 116 → 89。K2533 キットの第三者再現（閾値 116・n₁=118・マージン 2.075404443/0.604564717・census 633,708 円・tightEq 790・侵犯 0）
- type: extends
  target: K2532
  note: S(m) 機構の第三者再現を維持（閾値 182・S_lo(182) 桁一致・K(664)=433・K(4913)=1648・N_k 28 値・殻 2820/299）。S × Barbier の閾値は 135（P × Barbier の 89 に支配される副次列）
- type: extends
  target: K2529
  note: 万有弦予算（補題B）の定数を改良: Σ|v_i| ≤ π√2(n−1) ≤ B(n−1)。円周 2πR 経由の場合分け・三分法・arcsin 凸性・√3 がすべて不要になる
- type: extends
  target: K2486
  note: 補題 1（弦の方向区別）× K2533 補題P を新予算と組み合わせる。閾値の歩み: 4913 → 664（K2529）→ 182（K2532）→ 116（K2533）→ 89（本項）
- type: extends
  target: K2482
  note: M(n) = n（全 n ≥ 17）は K2533 で確定済み（本項は不変）。本項で円側が [89,∞) を直接覆い、行転送の必要域は [17,115]（99 個）から [17,88]（72 個）に縮小
artifacts:
- path: research/experiments/circle-barbier-pcap-1625z-20261216/scripts/circle_barbier_cap.js
  role: verifier
  note: 29 チェック（π≤355/113 Machin 型証明書・√2 境界・殻/原始ベクトル列挙と Möbius 交叉・P≥S 優越・平均単調・K2532/K2533 交叉・S×Barbier 閾値 135・P×Barbier 閾値 89 と最小性・[89,2000] 全数・尾部・K_P 表・小盤全列挙 n=3..12 633,708 円で方向相異・予算侵犯 0・tightEq 790・Barbier 補題の三角形全数 6768 + witness 円 5 例の数値補強・変異 7 点 kill）。BigInt 有理数・決定論的・約 80 秒
- path: research/experiments/circle-barbier-pcap-1625z-20261216/output/log.json
  role: data
  note: 全検査結果（allPass=true・29 checks・3 回実行で内容一致・差分は generated タイムスタンプと ms 計測値のみ）
- path: research/experiments/circle-barbier-pcap-1625z-20261216/README.md
  role: documentation
  note: 証明全文（補題V・P・BARBIER・A・Cauchy 射影公式の 2 単調チェーン証明・閾値決定・遷移帯表 85..93 と 130..140）と導出値一覧
scope: 標準 n×n 整数格子盤（任意 n ≥ 3）。定理は初等幾何のみの全称命題で、有限実験・センサスに依存しない。解析的入力は π ≤ 355/113（Machin 型機械証明）・√2 ≤ 577/408 のみ（√3 が不要になる）
evidence: universal_elementary_proof_with_exact_rational_machine_verification_of_the_barbier_budget_primitive_prefix_sum_threshold_89
---

# Barbier/Cauchy 周長・直径予算による Jarník 円上界の改良

## 定義

K2478/K2482/K2486/K2529/K2532/K2533 と同一: **M(n)** := n×n 標準整数格子盤内の
単一の直線または円が載せる格子点数の最大値、maxCircle(n) := 円の側の最大、
M(n) = max(n, maxCircle(n))。**P(k)** := K2533 の原始方向接頭和（互いに異なる
有向方向の原始格子ベクトル長の昇順接頭和）、**S(k)** := K2532 の短ベクトル和
（比較対照）。**B** := π√2 の有理上界 (355/113)(577/408) = 204835/46104 ≈
4.4429066（旧予算 b = 2π√(2/3) = 122901/23956 ≈ 5.1303219 の √3/2 ≈ 0.866025 倍）。

## 主定理（全称・証明つき）

**maxCircle(n) < n（全 n ≥ 89）。** したがって M(n) = n（全 n ≥ 89・奇数も含む）。
M(n) = n（全 n ≥ 17）は K2533 が確定済みで、本項はこの全称結論を変更しない
（円側の直接被覆域が [116,∞) から [89,∞) に拡大し、K2482 の行転送の必要域が
[17,115] から [17,88] に縮小する）。

### 証明

**補題V（K2486 補題 1）**: 円周順の弦ベクトル v_i の有向方向は互いに相異なる。

**補題P（K2533）**: v_i = t_i·w_i（w_i は v_i 方向の原始格子ベクトル・t_i ≥ 1
整数）と分解すると Σ|v_i| ≥ Σ|w_i| ≥ P(m)（w_i は互いに異なる有向方向の原始
ベクトル・P は接頭和で単調）。

**補題BARBIER（本項・新規）**: 弦多角形 Π（円周順に結んだ凸多角形・頂点は盤内
格子点）に対し perim(Π) = Σ|v_i| ≤ π·D ≤ π√2·(n−1) ≤ B·(n−1)。
証明: Cauchy の射影公式 perim(Π) = ∫₀^π w(θ) dθ（w(θ) は u(θ) 方向の幅）。
凸性より頂点列は任意の方向に高々2つの単調チェーンに分割され、閉曲線の射影の
全変動は V(θ) = Σ_i |⟨e_i, u(θ)⟩| = 2w(θ)。θ ∈ [0, π) で積分すると
∫₀^π |⟨e_i, u(θ)⟩| dθ = 2|e_i| より 2·perim(Π) = 2∫₀^π w(θ) dθ。
w(θ) ≤ D（幅は直径を超えない）より perim(Π) ≤ πD。∎
（K2529/K2532/K2533 の「円周 2πR を経由して R を場合分け」する枠組みは、弦多角形の
周長 ≤ π×直径 という無条件上界を見逃していた。系として Barbier の定理の多角形版。）

**閾値（BigInt 有理数・sqrt 境界 scale 1e-12）**: P_lo(89) = 392.152126237 >
390.974318931 = B·88（マージン 1.177807306）・最小性 P_hi(88) = 385.081058425
< 386.531428943 = B·87（マージン 1.450370517）。b·n 規約では n₁ = 91。
n ∈ [89,2000] 全数 PASS・尾部 n > 2000 は補題A（P(k)/k 広義単調・ソート列の
接頭平均）で P(n)/n ≥ P_lo(2000)/2000 = 21.552 > B。m ≥ n ≥ 89 を仮定すると
B·(n−1) ≥ Σ|v_i| ≥ P(m) ≥ P(n) > B·(n−1) となり矛盾。∎

## 系

1. **明示キャップ**: maxCircle(n) ≤ K_P(n) = max{k : P_hi(k) ≤ B(n−1)}:
   K_P(90) = 89・K_P(100) = 95・K_P(116) = 105・K_P(136) = 116・K_P(181) = 141・
   K_P(664) = 335（旧予算×P で 369・旧予算×S で 433 から改善）。
2. **S × Barbier（副次列）**: S_lo(135) = 595.963152636 > 595.347258372 = B·134・
   最小性 S_hi(134) < B・133 で閾値 135（K2532 の 182 から 47 改善）。
   P ≥ S 優越（k ≤ 2000 で全数機械検証）により主定理の 89 に支配されるが、
   S 機構の独立検証列として保持。
3. **K2533 の第三者再現**: 閾値 116（b·(n−1) 規約）・n₁ = 118（b·n 規約）・
   P_lo(116) − b·115 = 2.075404443（公刊 2.07540…）・b·114 − P_hi(115) =
   0.604564717（公刊 −0.60456・符号規約の違いのみ）・小盤全列挙 n=3..12・
   **633,708 円（m ≥ 3）が公刊数と完全一致**（per-n 34/223/997/3402/9141/21665/
   46390/90874/167539/293443）・**P(m) = Σ|v| の真の等号 790 例が K2533 の tightEq
   記録と完全一致**・弦ベクトル相異・原始方向相異・予算侵犯 0（厳密有理数比較）。
4. **K2532 の第三者再現（維持）**: 閾値 182・184・S_lo(182) = 930.50906023319
   桁一致・K(664) = 433・K(4913) = 1648・N_k 表 k=13..40 の 28 値一致・
   殻 2820 vector / 299 shell 一致。

## 位置づけ・限界

- 定理・系は**全称命題**。新規性は予算側（補題BARBIER）のみ: 計数側は K2533 の
  P(m) を不変で使用。閾値は 664（K2529）→ 182（K2532）→ 116（K2533）→ **89**（本項）。
  解析的入力は π ≤ 355/113・√2 ≤ 577/408 の 2 定数（K2529/K2532/K2533 の √3 ≥ 265/153
  が不要になった）。
- n₀ = 89 は手法の閾値。88 では P_hi(88) ≤ B·87 で証明不能（最小性は機械検証）。
  予算側は perim ≤ πD で本質的に最優（定幅曲線で飽和）。閾値の更なる低下は
  計数側（弦の角度構造を使った Σ|v_i| の精密下界・同一無向方向高々 2 本の
  接頭和への反映等）に委ねられる。
- M(n) = n の全称結論は K2533 と同じ（本項の寄与は閾値と明示キャップの改善・
  行転送の必要域の縮小）。
- s_n の上界には一切触れない。11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。

## 検証キット

research/experiments/circle-barbier-pcap-1625z-20261216/
（scripts 1 点・output 1 点・README・MANIFEST-sha256・計 4 ファイル）。
実行 `node scripts/circle_barbier_cap.js`（依存なし・決定論的・約 80 秒）。
29 チェック allPass・3 回実行で内容一致（差分は meta.generated タイムスタンプと
各チェックの ms 計測値のみ）・変異 7 点 kill。