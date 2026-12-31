---
id: K8277
title: "3xM q=4 comp2: Pell 家族 16 メンバーの構造検証確定（mult=40/121/364/1093/9841/22、selfConj=1 全 PASS）と初出上界 121≤1.31e23, 364≤5.13e24, 1093≤2.68e26, 9841≤3.09e35, 40≤1.46e12"
kind: verification
status: verified
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, mult-distribution, pell-equation, quadratic-field-zsqrt2, constructive-verification]
aliases: [pell family span verification, pell mult upper bounds]
relations:
  - {type: extends, target: K8274, note: "全偶数パターン Pell 帰結の実現例 16 メンバーを構造検証で確定（K8273 kit では候補値扱い）"}
  - {type: depends_on, target: K8270, note: "mult=40 候補 s=1464545488713 は search6 の出力"}
  - {type: related, target: K8276, note: "Pell k=34 の mult=22 (s=1.51e26) は K8276 の s* とは別 span"}
artifacts:
  - {path: research/experiments/three-row-q4-mult22-pell-20261231/README.md, role: kit-readme-results}
  - {path: research/experiments/three-row-q4-mult22-pell-20261231/scripts/pell_span_verify.js, role: pell-member-verifier}
  - {path: research/experiments/three-row-q4-mult22-pell-20261231/scripts/pell46.js, role: pell-consequence-implementation}
  - {path: research/experiments/three-row-q4-mult22-pell-20261231/output/pell_span_verify.txt, role: 16-member-verification-log}
  - {path: research/experiments/three-row-q4-mult22-pell-20261231/output/mult40_candidate.txt, role: mult40-candidate-verification}
---

# K8277: Pell 家族 16 メンバー構造検証と mult 初出上界（0330z fast lane 継続）

## 主張

**(1) Pell 家族のうち W_k の split 部分が非自明な 16 メンバー**
（k ∈ {18,30,34,36,42,45,46,48,50,51,54,55,56,57,58,60}）は
すべて span であり、構造検証（combos=D、hits=mult、selfConj=1=S、
正準方程式 BigInt 全解検証）PASS。mult 値の内訳:
- mult=40: k=18 (s=85200014758320 ≈ 8.5e13)、k=51 (1.56e39)、
  k=56 (1.05e40)、k=57 (6.12e40)
- mult=121: k=30 (1.31e23)、k=42 (2.01e32)、k=45 (3.98e34)、
  k=46 (2.32e35)、k=48 (7.89e36)、k=55 (1.80e39)
- mult=22: k=34 (1.51e26) — K8276 の s\* とは別 span（D=45/S=1 側）
- mult=364: k=36 (5.13e24)、k=58 (3.57e26)
- mult=1093: k=50 (2.68e26)、k=60 (1.21e46)
- mult=9841: k=54 (3.09e35)
W_k の完全因数分解（trial+rho+MR 12 底、積検証・残留類検証付き）も
pell46.js から独立に再現し一致。

**(2) 初出上界（いずれも exact な初出確定ではない）**:
mult=121 ≤ 1.31e23、mult=364 ≤ 5.13e24、mult=1093 ≤ 2.68e26、
mult=9841 ≤ 3.09e35、mult=40 ≤ 1.46e12。
mult=40 の 1.46e12 は K8270 search6 候補 s = 1464545488713 =
17⁹·73·3769·65737993（D=80、S=0）の構造検証 PASS による
（Pell k=18 の 8.5e13 とは別 span）。

**(3) mult 値の構造**: Pell メンバーが k ≤ 60 で実現する mult は
(3^j−1)/2 型（j=0..9: 1, 4, 13, 40, 121, 364, 1093, 3280, 9841）と
22（k=34 のみ、W_k = 17²·25841·7153349567063158273 で s²+8 側の指数は
{4,2,2}、D = 5·3·3 = 45、K8276 の 8 パターンのひとつを実現）。
K8273 kit で候補値として記録していた 22/40/121/364/1093/9841 を
検証確定に昇格。

## 限界・開示

- 初出上界の下側の不在（exact 初出確定）は未証明:
  mult=40 は {4,1,1,1,1}（D=80）の網羅がブロック（~6.2e7 walk steps、
  cofactor 平方テスト不可で全段階 rho）、mult=121/364/1093/9841 は
  {2×j} 系パターンの根 check に 4/5-tuple 列挙（~4e10）が必要。
- 16 メンバーの cofactor 素数判定は MR 12 底（決定的範囲 < 3.317e24 内、
  最大 cofactor ~1e18 台）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
