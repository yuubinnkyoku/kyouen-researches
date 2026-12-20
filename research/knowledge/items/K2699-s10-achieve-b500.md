---
id: K2699
title: "有限計算 S10-ACHIEVE-B500 (s=10 両窓の達成 below-form 集合の不変性、B≤500 全 48,843 spot) [COMPUTED]: s=10 ep− (窓 (cot(π/20), cot(π/21)), box_q0 = +g2+g12) 24,426 spot と ep+ (窓 (cot(π/19), cot(π/20)), box_q0 = +f12+g12) 24,417 spot の全て (B ≤ 500) で C(26,5) = 65,780 個の 5 点部分集合を exact 列挙し、達成 below 値 (box_q0 未満の box5 値) の distinct 集合を 364 原子線形候補形式と照合した結果: (1) 達成 below-form 集合は ep− で 4 通り (always 26 形式 + 条件付き {+f10+1, +g4+f8, +g6+f8} の t 依存の部分集合、26/27/28/29 形式 = 13121/4730/1764/4811 spot)、ep+ で 2 通り (always 22 + 条件付き {-f2+g8}、22/23 形式 = 16681/7736 spot) のみで、新形式の出現も未同定値も 0。(2) rank = base + #{条件付き達成形式で t > 交差} + 1 が 48,843/48,843 spot で成立 (ep− rank ∈ {27,28,29,30}、ep+ rank ∈ {23,24})。(3) formscan 新規条件付き (+2f10: below 15,295 spot、+f10+g10: 1,963、+21: 730、+2g10: 763) は一度も達成されない。(4) box_q0 は全 spot で達成され、q0count は ep− 全 spot 42、ep+ 全 spot 2 (定数)。(5) B ≤ 40 の 311 spot は出版 prescan 2 本と rank・belowForms 完全一致、独立 spot 計数一致、決定性確認。帰結: certify (rank 公式の全称化) は (a) 達成 below 値が常に既知 29/23 形式集合に含まれること、(b) box_q0 常時達成、の 2 点に帰着し、両方が B ≤ 500 で 48,843/48,843 検証された (全称ではない)"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s10-special
- rational-spot
- certify-lane
- universal-scan
relations:
- type: supports
  target: K2697
  note: ep+ 側: K2697 の条件付き全称 (below-値が support≤2 形式なら below-set は {always 315} ∪ {+2g10, -f2+g8} の部分集合) の達成側を B≤500 で検証。達成 below 集合は常に always 22 + {-f2+g8 (t > 6.21214)}、+2g10 は below 763 spot で一度も達成されない
- type: supports
  target: K2698
  note: ep− 側: K2698 の条件付き全称の達成側を B≤500 で検証。達成 below 集合は常に always 26 + 条件付き 3 本の t 依存部分集合、新規 3 本 (+2f10/+21/+f10+g10) は below 合計 17,988 spot で一度も達成されない
- type: extends
  target: K2695
  note: ep− prescan b40 (156 spot) と ep+ prescan b40 (155 spot) を B≤500 (48,843 spot) へ拡張。B≤40 は 311/311 完全一致
artifacts:
- path: research/experiments/s10-achieve-b500-0655z-20261220/achieve10.js
  role: verification-script
  note: 増分 min/max 列挙による 65,780×48,843 box5 exact 評価・below 集合の 364 形式照合・rank 予測検査・q0count・bracketHit 検出 (checkpoint 方式)
- path: research/experiments/s10-achieve-b500-0655z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow (既存 kit と verbatim)
- path: research/experiments/s10-achieve-b500-0655z-20261220/outputs/achieve-b500-summary.json
  role: verification-output
  note: 集約結果 (窓別 rank 分布・達成集合リスト・forbidden 検査・交叉検査)。per-spot JSONL (21.8MB) はサイズのため未収録、スクリプトで決定的に再現可能
- path: research/experiments/s10-achieve-b500-0655z-20261220/README.md
  role: experiment-readme
- path: research/experiments/s10-achieve-b500-0655z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s10-achieve-b500-0655z.md
  role: session-log
---

# 有限計算 S10-ACHIEVE-B500 (s=10 両窓の達成 below-form 集合の不変性、B≤500) [COMPUTED]

## 内容

s=10 両窓の全 in-window spot (B ≤ 500):

- ep−: (cot(π/20), cot(π/21)) = (6.31375…, 6.63457…)、
  box_q0 = +g2+g12、**24,426 spot**
- ep+: (cot(π/19), cot(π/20)) = (5.99267…, 6.31375…)、
  box_q0 = +f12+g12、**24,417 spot**

各 spotで model_points(6,A,B) の 26 点から C(26,5) = 65,780 個の
5 点部分集合を全列挙し、box5 値 (exact BigInt) のうち box_q0 未満の
distinct 値 (達成 below 値) を 364 原子線形候補形式と照合した
(計 48,843 spot × 65,780 ≈ 32 億評価、総実行 ~4.5 分)。

## 結果 (異常 0、48,843/48,843)

1. **達成 below-form 集合は既知のものだけ**:
   - ep− は 4 通り: always 26 形式のみ (13121 spot) / +f10+1 追加
     (4730) / +f10+1+g4+f8 追加 (1764) / 全 3 条件付き追加 (4811)。
     どの条件付きが入るかは t がどの交差 (K2698 の 1e-15 bracket)
     を超えているかで完全に決まる。
   - ep+ は 2 通り: always 22 のみ (16681) / -f2+g8 追加 (7736)。
   - **新形式の出現 0・未同定値 0** (全 48,843 spot)。
2. **rank 公式が全 spot で成立**:
   rank = (always 個数) + #{条件付き達成形式で t > 交差} + 1。
   ep− rank ∈ {27,28,29,30}、ep+ rank ∈ {23,24}。予測からの
   乖離 0。t が 1e-15 bracket 内に入った spot も 0 (bracketHit 0)
   なので交差判定は厳密。
3. **formscan 新規条件付きは一度も達成されない**:
   - ep+ +2g10: box 未満となる spot 763 個 (t < 6.00361…) で達成 0。
   - ep− +2f10: 15,295 個 (t > 6.43365…) で達成 0。
   - ep− +f10+g10: 1,963 個で達成 0。ep− +21: 730 個で達成 0。
   「below だが未達成」の構造は B ≤ 500 でも頑健。
4. **box_q0 は全 spot で達成**。q0count は ep− 全 spot 42、
   ep+ 全 spot 2 (定数。もう一つの不変量観察)。
5. **交叉検査**: B ≤ 40 の 311 spot は出版 prescan 2 本
   (epminus-b40 156、s10epplus-b40 155) と rank・belowForms
   集合とも完全一致。独立 spot 計数 (Python exact
   Re((A+Bi)^10)) 24,426/24,417 一致。決定性: B ≤ 40 の再実行が
   B ≤ 500 スキャンの該当部分と全フィールド一致。

## 解釈と限界

- **[COMPUTED] (有限計算)**: B ≤ 500 の全 spot で成立するが
  全称ではない。rank 公式と達成集合不変性の全称化 (certify) は
  残課題。
- K2697/K2698 と組み合わせると、certify は
  (a) 達成 below 値が常に既知 29 (ep−) / 23 (ep+) 形式集合に
  含まれること、(b) box_q0 が常に達成されること、の 2 点に
  帰着する。本計算はその両方を B ≤ 500 で 48,843/48,843 検証。
  全称化の道筋: model 点の u/v 座標の順序の窓内不変性 → box5 の
  min/max 選択の不変性 → 達成値の形式不変性 (構造論、別課題)。
- per-spot 全記録 (JSONL 21.8MB) は repo 外。achieve10.js で
  決定的に再現可能。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。

## 根拠

- `research/experiments/s10-achieve-b500-0655z-20261220/`
  (achieve10.js + model.js + outputs/achieve-b500-summary.json +
  README + MANIFEST)。
- 照合元: epminus-b40 (K2695 系 prescan)、s10epplus-prescan-b40
  (K2696 系 prescan)、K2697/K2698 の 1e-15 交差 bracket。
