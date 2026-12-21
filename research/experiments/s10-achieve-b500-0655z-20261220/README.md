# s=10 achieved below-form set invariance scan, B<=500 (fast lane s11, 0655z, 2026-12-20)

s=10 両窓 (ep−: (cot(π/20), cot(π/21))、box_q0 = +g2+g12 / ep+:
(cot(π/19), cot(π/20))、box_q0 = +f12+g12) の **全 in-window spot
(B ≤ 500、ep− 24,426 + ep+ 24,417 = 48,843 個)** で、各 spot の
model_points(6,A,B) 26 点の **全 C(26,5) = 65,780 個の 5 点部分集合** を
列挙し、box5 値 (exact BigInt) を計算、**box_q0 未満の達成値
(below 値) の distinct 集合** を取って 364 原子線形候補形式と照合する。
B ≤ 40 の出版 prescan 2 本 (311 spot) から B を 12.5 倍、spot 数を
157 倍に拡張した certify レーン向け有限計算。

## 手法

- achieve10.js: 増分 min/max 列挙 (prefix 統計の O(1) 拡張) で
  65,780 部分集合 × 48,843 spot = 約 32 億 box5 評価を exact に実行
  (総実行 ~4.5 分)。below 値は sorted array で重複排除。
- below 値を 364 形式の値 (atomsInt) と照合し、
  (1) 未同定値 (unidentified)、(2) 既知達成集合外の新形式、
  (3) formscan 新規条件付き (+2f10, +21, +f10+g10, +2g10) の出現、
  (4) rank 予測 (base + #{条件付き達成形式で t > 交差} + 1) からの
 乖離、(5) q0count = 0、(6) t が 1e-15 bracket 内に入る場合
  (bracketHit)、を異常として検出・記録。
- 交差判定は floor(t×10^15) と 1e-15 bracket の比較
  (bracketHit = 0 なので B ≤ 500 では判定は厳密)。
- checkpoint 方式 (JSONL 1 spot 1 行、再開は完了 spot skip)。

## 主な結果 (全 48,843 spot、異常 0)

1. **達成 below-form 集合は既知のものだけ**: ep− は 4 通り
   (always 26 / +f10+1 追加 / +g4+f8 追加 / 全 3 条件付き追加 =
   26/27/28/29 形式、13121/4730/1764/4811 spot)、ep+ は 2 通り
   (22/23 形式、16681/7736 spot)。**新形式 0・未同定 0**。
   集合の構成は「t がどの交差を超えているか」で完全に決まる。
2. **rank 予測が全 spot で成立**: ep− rank ∈ {27,28,29,30}
   (13121/4730/1764/4811)、ep+ rank ∈ {23,24} (16681/7736)。
   rank = base + #{条件付き達成形式で below} + 1。
3. **formscan 新規条件付きは一度も達成されない**:
   - ep+ +2g10: below となる spot 763 個 (t < 6.00361…) で達成 0。
   - ep− +2f10: below となる spot 15,295 個 (t > 6.43365…) で達成 0。
   - ep− +f10+g10: 1,963 個で達成 0。ep− +21: 730 個で達成 0。
4. **box_q0 は全 spot で達成**: q0count は ep− 全 spot で 42、
   ep+ 全 spot で 2 (定数・もう一つの不変量)。
5. **B ≤ 40 は出版 prescan と完全一致** (311/311 spot、rank・
   belowForms 集合とも)。独立 spot 計数 (Python exact
   Re((A+Bi)^10)) も 24,426/24,417 で一致。決定性: B ≤ 40 の
   再実行が B ≤ 500 スキャンの B ≤ 40 部分と全フィールド一致。

## 解釈 (限界を明確に)

- これは **有限計算 [COMPUTED]** であり、全称定理ではない。
  「達成 below-form 集合の不変性」と「rank 公式」は B ≤ 500 で
  48,843/48,843 成立という強い有限証拠を得たが、全称化 (certify)
  には達成可能性の構造論 (model 点座標の順序不変性 → box5 の
  選択不変性 → 形式不変性) が必要。
- 次の段階の観察: 達成 below 集合が spot によらず「交差位置で
  切る always+conditional の部分集合」であることは、K2697/K2698 の
  形式レベル全称結果と組み合わせると、certify の残りは
  (a) 達成値が常にこの 29/23 形式集合に含まれること、
  (b) box_q0 が常に達成されること、の 2 点に帰着する。
  本計算はその両方を B ≤ 500 で検証した。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 出力

- `outputs/achieve-b500-summary.json`: 集約結果 (窓別 rank 分布・
  達成集合 4+2 通りの全リスト・ forbidden 検査・交叉検査)。
- per-spot 全記録 (JSONL 21.8MB) はサイズのため repo に収録しない。
  achieve10.js を実行すると決定的に再現される
  (`node achieve10.js 500 out.jsonl`、~4.5 分)。
- `achieve10.js` / `model.js`: 検証スクリプト (BigInt exact)。
