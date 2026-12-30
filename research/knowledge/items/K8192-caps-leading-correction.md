id: K8192
title: CAPS g_j(k) の漸近展開の全称閉形式 — 定理C4 (R'(k) の M-下降階乗基底で M^k・M^{k−1} 係数 0、M^{k−2} 係数 −κ/(k−2)!、よって w→∞ で g_j(k) = 11−3j − κ(k−1)/N + O(1/N²))・定理C5 (M^{k−3} 係数 Num₆/(6(k−3)!)、第二補正まで精確)・系C4a-d (j≥6 全列下から漸近・j=4 上から・j=5 は Num₆ 支配・K8186 N1 の c₁ の全 j 一般化)・Vandermonde 下降階乗恒等式による手証明 (全 k)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8186
  note: 定理N1 (j=4 の漸近第一補正 c₁=(k−1)(t−3)) を全 j に一般化: 第一補正係数は −κ(k−1)、κ=(j−5)(t−j+1) (j=4 で −κ=t−3)。N1 の「上から接近」が κ<0 の一般則の帰結であることを特定
- type: extends
  target: K8191
  note: 定理C2 (k=2 の厳密式 −κ/(N−3))・C3 (k=3 の厳式) は C4/C5 の k=2,3 特殊化 (残差≡0 で厳密)。O3 (k=3 符号の j 依存性) は有限 w 現象で、w→∞ では j≥6 全列が下から漸近すると判明 (C4a)。κ の役割の完成: k=1 値・k=2 補正・k=3 主項・一般 k 第一補正
- type: related
  target: K8189
  note: M5 (g₅(k)≥−4) と C4c 整合: j=5 は κ=0 で第二補正 Num₆(5,t)=24(t−4)>0 が k≥3 の「上から」を支配
- type: related
  target: K8190
  note: M4' (g₄(k)≥−1) と C4b 整合: j=4 は κ=3−t<0 で全列上から漸近
artifacts:
- path: research/experiments/caps-leading-correction-20261230/README.md
  role: proof
  note: 定理C4/C5 の完全手証明 (Vandermonde 下降階乗恒等式、6項の上位3係数計算、M^{k−1} の厳密相殺)、系C4a-d、κ の役割の総括
- path: research/experiments/caps-leading-correction-20261230/scripts/verify_leading_correction.py
  role: verifier
  note: H1/H2 fail-closed 検証 (k=2..12 の証明グレード多項式係数検査、自前 dict 整数/Fraction エンジン) + H3/H4/H5 回帰。798 チェック 0 失敗
- path: research/experiments/caps-leading-correction-20261230/output/output_leading_correction.json
  role: evidence
  note: 全ゲート報告
- path: research/experiments/caps-leading-correction-20261230/MANIFEST.sha256
  role: manifest
scope: 定理C4/C5・系C4a-d は全称 (手証明、j≥4, t≥j, 2≤k≤t、w→∞ 漸近)。手証明は Vandermonde 下降階乗恒等式により全 k をカバー。H1/H2 は k=2..12 の証明グレード機械検査 (一般 k の独立確認)。C4a-c の「十分大きな w」は漸近的存在主張で明示的 w₀ なし (H4 は有限グリッド回帰: t≥j+5, w≥13 で全列下回り、t=j では必要 w が j とともに増大)。H3/H5 は回帰。11×11 判定 (verdicts 不消費)・ゲーム勝敗・w=3 には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 機械検証 H1-H5 ALL PASS (標準ライブラリのみ、int/Fraction 厳密、798 チェック 0 失敗): H1 k=2..12 各 k で R'(k) == −κ/(k−2)!·M^{\underline{k−2}} + Num₆/(6(k−3)!)·M^{\underline{k−3}} + S_k (deg_N S_k ≤ k−4、k≤3 で S_k≡0) を (N,t,j) 多項式の係数完全比較で確認 (残差の N-次数条件を単項式全検査)、H2 単項式 N^{k−2} 係数 == −κ/(k−2)! を (t,j) 多項式として比較、H3 直接 g vs 2項近似を1,407点 (差は O(1/N³) スケール、max |g−approx2|·N³ = 6.54e5)、H4 j∈[6,17)×t∈{j+5,j+10}×w∈{13,20} で全列 g_j(k)<11−3j を770点、H5 5スポットで |g−approx2|·N³ が w 倍増 8→128 で有界。

# K8192: g_j(k) の漸近展開の全称閉形式 (第一・第二補正)

## 設定

K8185〜K8191 と同じ。N = t(w−1)、M := N−3、R'(k) := F⁽ʲ⁾(k) − (11−3j)C(N−3,k−1)、
κ := (j−5)(t−j+1)、Num₆ := 3t·j² − 15t·j + 24t − 2j³ + 9j² − 13j − 6。

## 定理C4 (全称・手証明)

R'(k) の M-下降階乗基底 M^{\underline r} における展開で M^{\underline k}・M^{\underline{k−1}} 係数は 0
(後者はターゲットと厳密相殺)、M^{\underline{k−2}} 係数は −κ/(k−2)!。
よって w→∞ で **g_j(k) = 11 − 3j − κ(k−1)/N + O(1/N²)**。

## 定理C5 (全称・k≥3・手証明)

M^{\underline{k−3}} 係数は Num₆/(6(k−3)!)。
よって **g_j(k) = 11 − 3j − κ(k−1)/(N−k−1) + (k−1)(k−2)Num₆/(6(N−k−1)(N−k)) + O(1/N³)**
(k≤3 では残差 ≡0 で厳密、K8191 C2/C3 と一致)。

## 証明

Vandermonde 下降階乗恒等式 (x+y)^{\underline n} = Σ_r binom(n,r)x^{\underline r}y^{\underline{n−r}} を
x = M、y ∈ {−(j−3), 2, 0} に適用し、F⁽ʲ⁾(k) の6項の上位3係数を計算:
M^{\underline{k−1}} 係数 = (11−3j)/(k−1)! (ターゲットと相殺)、
M^{\underline{k−2}} 係数 = [c_j(c_j+1) − (t−1)c_j + 2 + 2(t−j)]/(k−2)! = −κ/(k−2)!、
M^{\underline{k−3}} 係数 = [−c_j(c_j+1)(c_j+2)/3 + (t−1)c_j(c_j+1)/2 + (t−j)]/(k−3)! = Num₆/(6(k−3)!)。
M^{\underline r}/M^{\underline{k−1}} = 1/((N−k−1)⋯) を掛けて結論。∎
検証器 H1/H2 が k=2..12 で証明グレード確認 (手証明は全 k をカバー)。

## 系 (全称)

- **C4a (j≥6)**: すべての k で十分大きな w に対し g_j(k) < 11−3j = g_j(1) (全列下から漸近)。
  有限 w では一部列が上回ることがある (K8191 O3)。t ≥ j+5 では w ≥ 13 で全列下回り (H4 回帰)、
  t = j では必要 w が j とともに増大 (j=6: w=8, j=17: w=37, j≥18: w>39、回帰)。
- **C4b (j=4)**: 十分大きな w で g₄(k) > −1 (M4' と整合)。
- **C4c (j=5)**: κ=0、Num₆(5,t) = 24(t−4) > 0 ⟹ k≥3 で十分大きな w に対し g₅(k) > −4
  (M5 と整合)。k=2 は厳密に −4。
- **C4d**: 第一補正係数 −κ(k−1) は K8186 N1 の c₁ = (k−1)(t−3) (j=4) の全 j 一般化。
  j=5 で消え、j≥6 で負。

## 新規性

- 全 j・全 k の漸近第一補正を閉形式で確定し、K8186 N1・K8191 C2/C3 を統一。
- κ の役割の完成: k=1 で値そのもの、k=2 で補正そのもの、k=3 で主項係数、一般 k で第一補正係数。
- j≥6 の行の大域描像: 有限 w の単調性崩壊 (K8191 C2c) と w→∞ の全列下から漸近 (C4a) の両立。

## 残課題

1. 第三補正以下の一般項 (falling 基底の完全な係数公式、Num₆ の先の構造)。
2. C4a の明示的 w₀(j,k,t) の評価 (t=j で必要 w が j とともに増大する則の解明)。
3. τ_j(w) の一般項 (j≥6、K8187 残課題)。K8185 予想T4C-converse。

## 検証

検証器 scripts/verify_leading_correction.py (stdlibのみ、int/Fraction 厳密): 798 チェック 0 失敗。
H1/H2: k=2..12 の証明グレード係数検査。H3/H4/H5: 回帰。
