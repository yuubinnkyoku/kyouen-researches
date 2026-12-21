---
id: K2764
title: "命題 四次交差定数 e4 の閉形式 [PROVED級導出・60桁]: x*(j) = α*j+c₀−γ/j+d₂/j²+d₃/j³+O(j⁻⁴) の四次補正定数が **e4 = (−H′(c₀)δ + H″(c₀)γ²/2 − K′(c₀)γ + L(c₀))/G′(c₀) = +1.93575851883326132875862449792428372748912616553936551…** に確定（K2762 次課題1を解決・K2762 の 6 点観測 +1.9358 の確定値）。導出: T_lo(j, αj+c) = F+G(c)/j+H(c)/j²+K(c)/j³+L(c)/j⁴+O(j⁻⁵) の四次展開（L(c) = (√2/2)(r₄−r₁r₃−r₂²/2−r₁²r₂/2+r₁⁴/24)+2(sA·b₄+a₁b₃+a₂b₂+a₃b₁+a₄sB)・r₄ = 2τb³・p₄ = τ(b⁴+2b³)・q₄ = τ(b⁴+b³/2)・a₄/b₄ は四次 Taylor）と交点方程式の j⁻⁴ 係数比較（G′d₃+H′d₂+H″d₁²/2+K′d₁+L₀ = 0・H″(c₀) = H_bb(b₀)/α²・K′(c₀) = −K_b(b₀)/α は b 多項式の係数微分で正確）。γ_j = γ+δ/j+e4/j²+O(j⁻³)。交叉検証 5 件 ALL PASS: (1) L の poly/閉形式 2 経路一致（≤1.5e-61・初版の cos4 r₁⁵/24 誤記を即発覚）(2) 四次残差 R5·j⁵ が 6 点で O(1) 安定 (3) Newton 交点 6 点で e4_j が閉形式に 1/j 収束 (4) 10⁸ スキャンで新発見の 4 候補（Newton set と disjoint）で γ_j と 4 次予測の差が |e5|/j³ と整合（2.4e-22〜1.5e-23）(5) 決定性 2 回 byte 一致。副産物: **五次定数 e5 ≈ −3.1301** [COMPUTED・6 点安定+4 点残差サイズ整合]。"
kind: proposition
status: computed
aliases:
- e4fourth-closed
- fourth-order-constant
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2762
  note: 次課題1（e4 ≈ +1.9358 の閉形式化・四次展開 L(c)）を解決。γ_j = γ+δ/j+e4/j² まで確定し、五次定数 e5 ≈ −3.1301 を新たに COMPUTED 觀測
- type: extends
  target: K2761
  note: 二次展開 H(c) に H″(c₀) = H_bb(b₀)/α² が加わり、交点の漸近級数が四次まで閉形式で揃った
- type: related
  target: K2759
  note: 発火バンド端点 edge_hi = γ−d₂/j の次の補正項が e4/j²（−d₃/j³）と確定し、剛性不等式の明示定数化（K2763 次課題1）に必要な定数が揃った
- type: related
  target: K2763
  note: band 定量恒等式の edge 精密化（edge_lo = γ−ρ−d₂/j+d₃/j²+…）と対数則有限 j 積分予測の精密化に直結
artifacts:
- path: research/experiments/e4fourth-0715z-20261221/README.md
  role: writeup
  note: 主結果4件・技術lesson（DD 定数分割の repr bug）・ファイル一覧・再現手順・エピステミック表
- path: research/experiments/e4fourth-0715z-20261221/PROOF.md
  role: proof
  note: §0設定・§1四次展開 L(c)・§2 j⁻⁴ 係数比較→e4・§3検証5件・§4 10⁸候補スキャン・§5 DD bug lesson・§6エピステミック状態・§7次課題
- path: research/experiments/e4fourth-0715z-20261221/e4fourth.py
  role: verification-script
  note: e4 導出・検証（60 桁 Decimal・poly 係数演算・2 経路・残差・Newton・決定的）
- path: research/experiments/e4fourth-0715z-20261221/gen-consts.py
  role: verification-script
  note: α*, c₀ の 60 桁 + DD 分割（Decimal(hi) 正確変換・修正版）
- path: research/experiments/e4fourth-0715z-20261221/scan-cand.js
  role: verification-script
  note: DD 漸化式候補スキャン（εj < 3.0・j ≤ 10⁸・2.6 秒・回帰 42/42）
- path: research/experiments/e4fourth-0715z-20261221/verify1e8.py
  role: verification-script
  note: 新ドメイン候補の 60 桁検証（Newton 交点・margin・発火分類・e4 4 点交差検証）
- path: research/experiments/e4fourth-0715z-20261221/outputs/e4fourth-run1.txt
  role: verification-output
  note: e4 全出力 run1（md5 11db248fcca66e7868e795922185b82c）
- path: research/experiments/e4fourth-0715z-20261221/outputs/e4fourth-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
- path: research/experiments/e4fourth-0715z-20261221/outputs/scan-cand-1e8.txt
  role: verification-output
  note: 10⁸ 候補スキャン run1（56 候補・新ドメイン 4 件・md5 4f468230d13c4f949c7996ba723b18b6）
- path: research/experiments/e4fourth-0715z-20261221/outputs/verify1e8-run1.txt
  role: verification-output
  note: 60 桁検証 run1（回帰 PASS・4 候補非発火・e4 4 点一致・md5 a16706e78adad8b3d6a2d23dfe1a713f）
---

## 概要

K2762（delta3 0630z）で COMPUTED 6 点だった四次交差定数 e4 ≈ +1.9358 の
閉形式を導出した。T_lo の四次漸近展開 L(c) を多項式係数演算で厳密構築し、
交点方程式の j⁻⁴ 係数比較で e4 = (−H′(c₀)δ+H″(c₀)γ²/2−K′(c₀)γ+L(c₀))/G′(c₀)
を得る。j⁻⁴ では二次展開にはなかった H″d₁²/2・K′d₁ の非線形項が現れる点が
三次（K2762）との構造的違い。60 桁 Newton 交点が 6 点で 1/j² 収束し、
10⁸ スキャンで新たに見つかった 4 候補でも 4 次予測との差が |e5|/j³ と整合、
K2762 の観測値 +1.9358 が確定値 +1.935758518833… だったことがわかる。

## 主結果

    e4 = (−H′(c₀)δ + H″(c₀)γ²/2 − K′(c₀)γ + L(c₀))/G′(c₀)
       = +1.93575851883326132875862449792428372748912616553936551…
    x*(j) = α*j + c₀ − γ/j + d₂/j² + d₃/j³ + O(j⁻⁴),  d₂ = −δ, d₃ = −e4
    γ_j = γ + δ/j + e4/j² + O(j⁻³),   e5 ≈ −3.1301 [COMPUTED]

- L(c₀) = −0.4235435496789339291618521625100767324675939881088608
- H″(c₀) = H_bb(b₀)/α² = 0.03670870846319728620480172281827977038260562250653183
- K′(c₀) = −0.1298971062027692684952237046969015218599991338847331
- H′(c₀) = 0.10980022525777598164920614144038803442453603376909453（K2762）

## 発火候補 10⁸ 延長（K2759 次課題3・候補ルート）

同一セッションで DD 漸化式候補スキャン（εj < 3.0・2.6 秒）により発火
センサスを (2×10⁷, 10⁸] に延長した。新ドメイン候補 4 件
（j = 23588138・31585695・39583252・58764405）はすべて 60 桁検証で非発火
（margin 符号確定）→ **発火 0 件**・センサス {375, 5013, 52404, 2781506}
不変。対数則予測 0.6295 件 vs 観測 0（Poisson P(0) = 0.533・整合）。
新 grazer 記録: j = 39583252 の |m_lo| = 1.32e-17 が非発火最小 |m_lo| を
更新（従来 j = 12404542 の −2.55e-16）。定量恒等式に乗る深部近傍枝
grazer・frac(α*·j+c₀) = 1.17e-11 の near-integer hit。
完全性のエピステミック区分: 「εj < 3.0 の候補全件非発火」は無条件
（60 桁）、「全発火は εj < 3.0」は band 理論依存（PROVED級導出・3.2 倍
slack・j ≤ 2×10⁷ は DD 全域スキャンで無条件検証済み）。
window-cover/birth-cover/gap/η/s₁ モニタは 2×10⁷ のまま（未延長）。

## 技術lesson

`Decimal(repr(hi))` は double の 2 進正確値でなく 17 桁 10 進丸め。
DD 定数分割で remainder を `x − D(repr(hi))` で計算すると ~1e-16 が
lo に混入し、DD 漸化式で 9.6e-17/step のドリフトとなる（j = 1.2e7 で
εj が 1.5e-2 ズレ・bandwin 記録値との照合で発覚）。
**修正: `x − Decimal(hi)`（float→Decimal 変換は 2 進正確）**。
修正後に DD 漸化式の εj が 60 桁直接計算と 17 桁一致。

## エピステミック状態

- 四次展開・e4 閉形式: PROVED級導出（明示的剰余付き Taylor・手証明可能・
  c コンパクト・j ≥ j₀ に全称）+ 60 桁 COMPUTED 検証（2 経路・残差・
  Newton 6 点・独立 4 点・決定性 byte 一致）。
- e5 ≈ −3.1301: COMPUTED（6 点安定 + 4 点残差サイズ整合・閉形式は次課題）。
- 発火センサス 10⁸ 延長: COMPUTED（無条件部分と band 理論依存部分を明示区分）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. 五次定数 e5 の閉形式（五次展開 M(c)・本キット機構の直接延長）。
   → **K2765 でクローズ**（e6 閉形式も同時確定）。
2. h_hi 側 O(1/j) 補定数の閉形式化（−1.754/−1.381 は frac→1 極限・
   frac 依存あり: frac = 0.697 で −1.461・frac→0 で −1.641。T_hi の二次
   展開 H_hi(c) と交点定数 γ_hi が必要）。
3. Λ の 2 次残差 +3.10/j² の閉形式（K2763 次課題2）。
4. 剛性不等式の明示定数化（γ・δ・e4・e5 まで揃い band 端点の明示誤差評価が
   可能に・K2763 次課題1）。
5. 発火 j の three-gap / inhomogeneous 近似構造（j = 39583252 の
   near-integer hit 1.17e-11 は α* の CF 構造と接続・K2759 次課題5 と共有）。


## 追補 (2026-12-21 0815z fast lane・K2765)

次課題1（五次定数 e5 の閉形式）を K2765 がクローズした:
e5 = −3.1300811251019384960442384532284390890981282987576949…
（本項の COMPUTED 値 −3.1301 と一致）。同一セッションで六次定数 e6 の
閉形式 +5.33786813822061014871079799263873245415174504251404361… も
確定し、七次定数 e7 ≈ −9.4721 [COMPUTED・10点安定] が新たに観測された。
γ_j = γ + δ/j + e4/j² + e5/j³ + e6/j⁴ + O(j⁻⁵)。
詳細は K2765・research/experiments/e5e6closed-0815z-20261221/。
