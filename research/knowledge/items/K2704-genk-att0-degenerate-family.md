---
id: K2704
title: "定理 GEN-K-ATT0 (全偶数 s ≥ 6 の at-t0 縮退族の閉形式) [PROVED]: 偶数 s ≥ 6 (k = (s+2)/2 ≥ 4)、原子 f_{2r} = N^{k−r}(Im−Re)(z^{2r})、g_{2r} = N^{k−r}(Im+Re)(z^{2r}) (K2701)、φ = π/(2s) (= π/(4k−4))、t0 = cot φ (ep− 窓 (cot(π/(2s)), cot(π/(2s+1))) の左端 = ep+ 窓 (cot(π/(2s−1)), cot(π/(2s))) の右端) とおくと、(i) **原子値の対縮退**: f_{s+2}(t0) = g_{s−2}(t0) かつ g_{s+2}(t0) = f_{s−2}(t0) (t0 における実数値として厳密に等しい)、(ii) **9 形式縮退集合**: 2 原子形式 {−f2+g2, −f2+g_{s−2}, −f2+f_{s+2}, +g2+f_{s−2}, +g2+g_{s+2} (ep− の box_q0), +f_{s−2}+g_{s−2}, +f_{s−2}+f_{s+2}, +g_{s−2}+g_{s+2}, +f_{s+2}+g_{s+2} (ep+ の box_q0)} はすべて t0 で同じ値 (スケール共通因子 1/sin^{2k}φ を除き 2cos(π/s)) をとり、したがって各窓の box_q0 との差 h = form − box_q0 は t0 でちょうど 0。**帰結**: ep− formscan の m4/m24 整除形式 8 本 (box 自身を除いた 9 集合) は s=10 では {−f2+g2, −f2+g8, −f2+f12, +g2+f8, +f8+g8, +f8+f12, +g8+g12, +f12+g12}、s=12 では {−f2+g2, −f2+g10, −f2+f14, +g2+f10, +f10+g10, +f10+f14, +g10+g14, +f14+g14} と一般式 {−f2+g2, −f2+g_{2k−4}, −f2+f_{2k}, +g2+f_{2k−4}, +f_{2k−4}+g_{2k−4}, +f_{2k−4}+f_{2k}, +g_{2k−4}+g_{2k}, +f_{2k}+g_{2k}} で予言され、観測 (K2697 ep+ 8 本中 +g2+g12 の差し替えを含む 7 共通・K2698 8 本・K2703 8 本) と完全一致。s=14 (k=8) では m28div 8 形式 = {−f2+g2, −f2+g12, −f2+f16, +g2+f12, +f12+g12, +f12+f16, +g12+g16, +f16+g16} (ep−) / box +f16+g16 を除く 8 本 (ep+) と予言 (反証可能な予測)。証明: φ = π/(4k−4) で 2(k−1)φ = π/2 より 2(k−2)φ = π/2 − 2φ (sin(2(k−2)φ) = cos2φ, cos(2(k−2)φ) = sin2φ)、2kφ + 2(k−2)φ = π より sin(2kφ) = sin(2(k−2)φ), cos(2kφ) = −cos(2(k−2)φ)。S = sin2φ, C = cos2φ とおくと各原子の t0 値 (共通スケール 1/sin^{2k}φ) は f2 ↦ S−C, g2 ↦ S+C, f_{s−2} = f_{2k−4} ↦ C−S, g_{s−2} ↦ C+S, f_{s+2} = f_{2k} ↦ C+S, g_{s+2} ↦ C−S となり (i) は直ちに従い、9 形式はすべて (S+C)+(C−S) = 2C に崩れる。機械検証: k=4..12 で 8 形式の h(t0) を 80 桁固定小数点 (π は Machin 公式で計算) で評価し相対誤差 ≤ 4e-79 (精度床)、k=6 (s=10) と k=7 (s=12) では minpoly (m4, m24) 整除として厳密に既に確認済み (K2698/K2703)。注意: 9 形式集合の**網羅性** (他の support≤2 形式が t0 で box 値をとらないこと) は s=10・s=12 で formscan により有限確定済みだが、一般 s では主張しない (中間原子との偶発一致の可能性を排除していない)"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- window-degenerate-endpoint
- even-s-generalization
- trigonometric-identity
- closed-form
relations:
- type: depends_on
  target: K2701
  note: 原子の定義とスケール (f_{2r} = N^{k−r}(Im−Re)(z^{2r})、t = cot φ で f_{2r}(t)·sin^{2k}φ = sin(2rφ)−cos(2rφ)) は一般 k 座標-原子同一性の枠組みを使用
- type: depends_on
  target: K2685
  note: ep− の box_q0 = +g2+g_{s+2}・ep+ の box_q0 = +f_{s+2}+g_{s+2} = 2Im(z^{s+2}) は定理 QG (全偶数 s ≥ 6 で [PROVED]) から。9 形式のうち各窓の box 自身が含まれるのはこのため
- type: generalizes
  target: K2697
  note: s=10 ep+ の m4div 8 形式 (7 共通 + +g2+g12) は本定理の 9 集合から ep+ box (+f12+g12) を除いたものとして導出される
- type: generalizes
  target: K2698
  note: s=10 ep− の m4div 8 形式は 9 集合から ep− box (+g2+g12) を除いたものとして導出される
- type: generalizes
  target: K2703
  note: s=12 ep− の m24div 8 形式は 9 集合から ep− box (+g2+g14) を除いたものとして導出される (k=7 インスタンスの厳密確認済み)
artifacts:
- path: research/experiments/genk-att0-family-0730z-20261220/gencheck.js
  role: verification-script
  note: k=4..12 の 8 形式 h(t0) を 80 桁固定小数点で評価 (π は Machin、t0 = cot(π/(4k−4)) は Taylor sin/cos、相対誤差は項スケール比で判定)
- path: research/experiments/genk-att0-family-0730z-20261220/outputs/gencheck.log
  role: verification-output
  note: 全 k=4..12 で相対誤差 ≤ 4e-79 (80 桁精度床) で 0 と区別不能
- path: research/experiments/genk-att0-family-0730z-20261220/README.md
  role: experiment-readme
- path: research/log/2026-12-20-s12-epminus-formscan-0730z.md
  role: session-log
---

# 定理 GEN-K-ATT0 (全偶数 s ≥ 6 の at-t0 縮退族の閉形式) [PROVED]

## 主張

偶数 s ≥ 6、k = (s+2)/2 (≥ 4)。φ = π/(2s) = π/(4k−4)、
t0 = cot φ。K2701 の原子規約
(f_{2r}(t)·sin^{2k}φ = sin(2rφ) − cos(2rφ)、
g_{2r}(t)·sin^{2k}φ = sin(2rφ) + cos(2rφ)、z = B(t+i)、N = B²(1+t²))
のとき:

**(i) 対縮退**: f_{s+2}(t0) = g_{s−2}(t0) かつ
g_{s+2}(t0) = f_{s−2}(t0) (実数値として厳密)。

**(ii) 9 形式縮退集合**: 以下の 9 形式は t0 で全て同じ値をとる:

```
-f2+g2, -f2+g_{s-2}, -f2+f_{s+2}, +g2+f_{s-2}, +g2+g_{s+2},
+f_{s-2}+g_{s-2}, +f_{s-2}+f_{s+2}, +g_{s-2}+g_{s+2}, +f_{s+2}+g_{s+2}
```

(+g2+g_{s+2} は ep− の box_q0、+f_{s+2}+g_{s+2} は ep+ の box_q0
= 2Im(z^{s+2})、いずれも K2685 定理 QG)。共通値はスケール
1/sin^{2k}φ を除き 2cos(π/s)。

したがって各窓の formscan における差 h = form − box_q0 は
9 形式すべてで t0 を根にもつ (box 自身は h ≡ 0)。

## 証明 (三角恒等式・手証明)

φ = π/(4k−4) で 2(k−1)φ = π/2。ゆえに

- 2(k−2)φ = π/2 − 2φ ⟹ sin(2(k−2)φ) = cos2φ、
  cos(2(k−2)φ) = sin2φ
- 2kφ + 2(k−2)φ = (4k−4)φ = π ⟹ sin(2kφ) = sin(2(k−2)φ)、
  cos(2kφ) = −cos(2(k−2)φ)

S = sin2φ、C = cos2φ とおくと、t0 における各原子の値
(共通正因子 1/sin^{2k}φ を除く) は:

```
f2    ↦ S−C        g2    ↦ S+C
f_{s−2} = f_{2k−4} ↦ C−S        g_{s−2} ↦ C+S
f_{s+2} = f_{2k}   ↦ C+S        g_{s+2} ↦ C−S
```

(i) は f_{2k} ≡ g_{2k−4} (↦ C+S)、g_{2k} ≡ f_{2k−4} (↦ C−S)
として直ちに従う。(ii) の 9 形式の値は:

- −f2+g2 ↦ −(S−C)+(S+C) = 2C
- −f2+g_{s−2} ↦ −(S−C)+(C+S) = 2C
- −f2+f_{s+2} ↦ −(S−C)+(C+S) = 2C
- +g2+f_{s−2} ↦ (S+C)+(C−S) = 2C
- +g2+g_{s+2} ↦ (S+C)+(C−S) = 2C (ep− box)
- +f_{s−2}+g_{s−2} ↦ (C−S)+(C+S) = 2C
- +f_{s−2}+f_{s+2} ↦ (C−S)+(C+S) = 2C
- +g_{s−2}+g_{s+2} ↦ (C+S)+(C−S) = 2C
- +f_{s+2}+g_{s+2} ↦ (C+S)+(C−S) = 2C (ep+ box)

すべて 2C = 2cos(π/s)。∎ (使用した事実は標準的な加法定理のみ。)

## 機械検証

- k = 4..12: 8 形式 (box 以外) の h(t0) を 80 桁固定小数点で
  評価 (π は Machin 公式 16atan(1/5) − 4atan(1/239)、t0 は
  Taylor sin/cos)、相対誤差 (項スケール比) ≤ 4e-79 = 80 桁精度床
  (gencheck.js / outputs/gencheck.log)。
- k = 6 (s=10) と k = 7 (s=12): minpoly (m4 = t⁴−4t³−14t²−4t+1、
  m24 = t⁴−8t³+2t²+8t+1) 整除として厳密確認済み
  (K2698 / K2703 の m4div・m24div 8 形式、at-t0 根計数 8/8 一致)。

## 既知インスタンスとの一致 (すべて導出どおり)

| 窓 | 整除 8 形式 = 9 集合 − box | 観測 |
|---|---|---|
| s=10 ep+ | 9 集合 − (+f12+g12) | K2697: 7 共通 + +g2+g12 ✓ |
| s=10 ep− | 9 集合 − (+g2+g12) | K2698: 8 本 ✓ |
| s=12 ep− | 9 集合 − (+g2+g14) | K2703: 8 本 ✓ |

**予測 (反証可能)**: s=14 (k=8) ep− の m28div 8 形式は
{−f2+g2, −f2+g12, −f2+f16, +g2+f12, +f12+g12, +f12+f16,
+g12+g16, +f16+g16}。s=8 (k=5) では {−f2+g2, −f2+g6, −f2+f10,
+g2+f6, +f6+g6, +f6+f10, +g6+g10, +f10+g10}。

## 限界 (正確な記載)

- 9 形式集合の**網羅性は一般 s では主張しない** (中間原子
  f4..f_{s−4} との偶発一致の可能性)。s=10・s=12 では formscan
  (K2697/K2698/K2703) が全形式宇宙で 8/8 を厳密に確定済み。
- 単原子形式・±2 係数形式が t0 で box 値をとる可能性も一般 s では
  排除していない (s=10/12 では formscan が 0 を確認)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
