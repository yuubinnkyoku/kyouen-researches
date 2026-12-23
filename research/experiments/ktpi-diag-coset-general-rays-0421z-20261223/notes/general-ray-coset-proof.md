# 対角coset法則の一般レイ拡張: 証明と理論ノート (0421z)

対象: ktpi true-center sweep (diag_sweep_dual.py mode "true") の (k,t) = (22j, 7j) を
任意の偶数 k レイへ拡張したもの (ray_sweep_gen.py、公刊6レコードとbyte互換、
REGRESSION PASS)。本ノートの証明は初等三角・合同式のみで、計算に依存しない。
数値検証は outputs/gen-law-verification.txt (A–E + 奇数k制御 + 回帰 + 決定性)。

記法: レイ (k,t)、φ = atan(1/t)、kφ = π + 2sφ、s = (kφ−π)/(2φ) = k/2 − ρ、
ρ = π/(2φ)。n = ⌊s⌋、s* = s − n ∈ (0,1)。rung r の点 x_r = −N^k sin(2rφ)、
H_r = N^k cos(2rφ)、N = t²+1。対角4ファミリーの中心 c_m = (2m+1)ρ/4
(m = 0..3)、σ_m = (+1,−1,+1,−1)。ファミリーmのrung r のcoset位置
q = σ_m(r − c_m)。minTT = 2 × (収集rungの2番小さい|x|)。
verdict: NOFAIL ⟺ (Wshadow < minTT または Wdiag < minTT)。

## §1 偶数k coset base 法則 [PROVED]

ファミリーmの基底 offset (mod 1):

  base_m = −σ_m c_m = −σ_m(2m+1)ρ/4 = −σ_m(2m+1)(k/2 − n − s*)/4
         = −σ_m(2m+1)k/8 + σ_m(2m+1)n/4 + σ_m(2m+1)s*/4.

(a) n項: σ_m(2m+1) ∈ {1,−3,5,−7} はすべて ≡ 1 (mod 4) なので
    σ_m(2m+1)n/4 = n/4 + ((σ_m(2m+1)−1)/4)n、第2項は整数。
    よって n/4 は4ファミリー共通 (任意整数 n)。
(b) k項: k = 8q + r とおくと −σ_m(2m+1)k/8 ≡ −σ_m(2m+1)r/8 (mod 1)。
    −σ_m(2m+1) − 3 ∈ {−4, 0, −8, 4} なので
    (−σ_m(2m+1)−3)r/8 = (4の倍数)·r/8 = (r/2)·(整数)。
    **r 偶 (k 偶) のときこれは整数** → −σ_m(2m+1)k/8 ≡ 3r/8 (mod 1) が全 m で成立。

したがって k 偶のとき、共通基底

  κ = 3(k mod 8)/8 (mod 1),   base_m ≡ κ + n/4 + σ_m(2m+1)u,  u = s*/4.

κ は k mod 8 のみに依存 (k = 22j の ktpi では r = 6·j mod 8 → K2857 の値と整合)。
検証: 174 t-scan レイ + 52 family レイ、k mod 8 = {0,2,4,6} 全ケース、
max dev 2.2e-13 (float丸め)。

## §2 gap 構造と span-1 [PROVED; 自明性の注意]

u < 1/12 (s* < 1/3) のとき位置 {u, 5u, 1−7u, 1−3u} + κ + n/4 の巡回 gap は

  (s*, 1−3s*, s*, s*)

である (4u, 1−12u, 4u, 4u)。**任意の4-coset和集合で「5連続点のspan = 1」は
自明に成立する** (gap列が周期4で、連続4 gapの和 = 全gap和 = 1)。
したがって span-1 は偶数kでも奇数kでも壊れない。偶数k固有の非自明な内容は
gap の「値」(s*, 1−3s*, s*, s*) であり、これは窓の内部構造 (D値・ᾱ) を決める。
検証: 174+52+122+61 レイすべてで |span−1| ≤ 1.1e-16。

## §3 W 公式 [K2857 D3 と同一、一般レイで再検証]

span をもつ対角5点窓: W = 2N^k sin(π/4 + |ᾱ|) sin(span·φ)、ᾱ = 2φ·(窓中心)。
検証: 226 窓すべて relW ≤ 1.4e-15 (C check)。

## §4 minTT 構造 [PROVED、一階]

零位相は 2rφ ≡ 0 (mod π)。rung k: 2kφ = 2π + 4sφ → |x_k| = N^k sin(4s*φ)。
- 偶数k: rung k/2 の位相は π + 2sφ → |x_{k/2}| = N^k sin(2s*φ)。s* < 1/3 で
  2番小さい|x|は rung k → **minTT = 2N^k sin(4s*φ) ≈ 8s*φN^k**。
- 奇数k: k/2 が半整数。⌊k/2⌋, ⌈k/2⌉ の位相は π + (2s*∓1)φ →
  |x| ≈ (1∓2s*)φN^k。**minTT = 2N^k sin(2·max(4s*, 1−2s*)φ)**
  (s* < 1/6 では 2(1−2s*)φN^k、s* > 1/6 では 8s*φN^k)。交点 s* = 1/6。

## §5 奇数kの基底分裂 [PROVED]

k 奇では §1(b) の整数性が壊れ (r/2 が半整数)、κ は分裂する。正確には:

  base_3 − base_0 = k − 2s ≡ −2s* (mod 1),
  base_2 − base_1 = −k + 2s ≡ 2s* (mod 1),
  base_1 − base_0 = k/2 − s = ρ ≡ frac(ρ) (mod 1).

すなわち4基底は「ぴったり 2s* 離れた2対」。走査範囲 (frac(ρ) = 1/2 − s*) では
gap列は (2s*, 1/2−3s*, 2s*, 1/2−s*)。検証: split03 = 2s* が 122/122 レイで
max dev 2.4e-13。

## §6 winner map と b_n [COMPUTED + 一階理論 PROVED]

偶数k (t ≥ 400、174 レイ、k mod 8 全ケース):
- n = 0: s* < b_0 で FAIL-cand (cluster ratio > 1)、s* > b_0 で span-1 対角窓が
  勝つ (ratio = √2/(8s*)、両側で桁一致)。
- n ≥ 1: s* < b_n で D_n プラトー (shadow ratio = cos(4nφ)、**厳密に0偏差**)、
  s* > b_n で span-1 対角窓。
- t-grid での bracket: **n = 0, 1, 2 すべてで同一の (0.176373, 0.180464]**、
  √2/8 = 0.1767767 を含む。family (16,5), (38,12) の粗いbracketも全て包含。
  → b_n = √2/8 (全 n 共通) が bracket 分解能内で確定。
- 一階機構: 対角 span-1 窓 ratio √2/(8s*) が 1 を切る点が √2/8。偶数kの
  dip窓 {1, k/2−1, k/2, k−1, k} は |x_{k/2}| ≈ 2s*φN^k の小ささのため
  xspan = (2−2s*)φN^k → ratio (2−2s*)/(8s*) > 1 となり保護しない。

奇数k n=0 (k = 2⌊ρ⌋+1、61 レイ): **全範囲 NOFAIL、FAIL-cand 0件**
(同一 s* 範囲の偶数k n=0 は30件 FAIL-cand)。4レジーム (一階理論、境界は
(2−√2)/4 ≈ 0.146449、1/6、(√2−1)/2 ≈ 0.207107):
1. s* < (2−√2)/4: span-1 対角窓、ratio √2/(2(1−2s*))。
2. (2−√2)/4 < s* < 1/6: dip窓 {1, ⌊k/2⌋, ⌈k/2⌉, k−1, k}、ratio = 1 − O(φ²)
   (一階でちょうど1、sin丸めで僅かに下回り保護)。
3. 1/6 < s* < (√2−1)/2: 同dip窓、ratio (1+2s*)/(8s*)。
4. s* > (√2−1)/2: span-1 対角窓、ratio √2/(8s*)。
検証: 61/61、winner 分類 (34 dip / 27 span-1) は理論のレジーム境界と完全一致、
一階理論との max rel dev 4.9e-4 (O(φ) 補正)。

奇数k n≥1 analogue (122 レイ): 全 NOFAIL。

**パリティ二分法 [COMPUTED、一階は PROVED]**: s* < √2/8 の FAIL 領域は
偶数k固有の現象である。奇数kでは k/2 ゼロ接近点にrungが存在しないため
dip窓が機能し、偶数kの FAIL ギャップを閉じる。当初予測「奇数kは
(√2/8, 1/5) で FAIL-cand」は**反例により棄却** (負制御の成果)。

## §7 副次観察

- family (710,226) j = 1..12: slope ≈ 3.0e-5 のため break 帯は j ≈ 5900 以降。
  代わりに負 s 側 (s ∈ (−0.0023, +0.0002)) で全 FAIL-cand を確認
  (s = 0 対称性、バンド1の負側縁)。
- family (16,5) j = 3, n = 2, s* = 0.3297: winner は dip窓 (粗い φ = 0.0666 で
  一階理論の適用範囲外、span-1 法則の適用範囲 s* < 1/3 の縁)。小t family は
  coarse-φ であることに注意。
- (16,5) n=2 bracket (0.0368, 0.1833]、(38,12) n=1 bracket (0.0469, 0.1981]
  は 1/5 = 0.2 を排除 (K2856 打ち切り族の値)。

## §8 エピステミック状態

- [PROVED] §1, §2, §4, §5 (初等合同式・三角、計算非依存)、§6 の一階
  ratio式・レジーム境界。
- [COMPUTED] 409 レイの厳密整数sweep (174 even t-scan + 61 odd n=0 +
  122 odd n≥1 + 52 family)、bracket、winner分類、決定性 (3レイ再実行で
  非時間フィールド byte 一致)、公刊6レコード回帰 (0 mismatch)。
- [CONJECTURE] 「全 even-k レイで b_n = √2/8・no-resumption」の全称
  (ktpi と同格の有限根拠 + 構造証明)。11×11 空盤 UNKNOWN 不変、
  verdicts は一切消費しない。
- 11×11 長期レーンへの接続: §1–§4 は任意 even-k レイの対角窓幾何を与える
  ので、対角窓の列挙を coset 計算に帰着できる枝刈りに使える可能性
  (記録のみ、本レーンでは追求しない)。
