---
id: K2497
title: "P(84)=34 の完全決定（level 18 全滅掃引・3,300 maximal mask 完走・3独立実行）— P(w) は全幅 w=6..84 で決定済み・M(133)=133・M(n)=n 全称範囲 [17,134]・奇数 open [135,4911] に縮小・P(n) ≤ 2n−134 (n ≥ 84)"
kind: proposition
status: proved
topics:
- geometry
- rectangles
- fixed-width-transfer
- universal-theorem
aliases:
- P(84) exact value 34
- width 84 circle point maximum
- level 18 extermination width 84
- M(133) universal determination
scope: "幅 w 固定・長さ m 可変（全 m ≥ 1）の標準整数格子の単一円の格子点数 P(w)。P(84)=34（等号付き）。上界は点行証明書枠組み（mod 9×11 候補生成・REST6 bitset DFS・K0797 convention B classMax 会計）による level 18 全滅で、K0802/K0804 と同一の証明構造と (C) 類継承前提（K2496 で明示化）を持つ。下界は 11050 円 witness で無条件。帰結の行剥ぎ帰納・M(n) 転移は全称。"
evidence: "数学的証明（REST6 掃引の L=18 適用・出版 width_sweep.mjs の L パラメータ化版・sha256 88e198c7）。全 3,300 maximal mask（uniqueMasks 3,417・L=17 の 3,465 から |T|=17 の 48 集合が脱落・maximal 不変）を完走し leaves=0・生残0（totalNodes 1,730,853,361・358 chunks・capEsc 52・386s）。level 18 全滅⟹行数 ≤ 17⟹点数 ≤ 34（各行 ≤ 2 点）。survivors(REST6) ⊇ survivors(REST16)（K0802/K0804 と同一の 2フェーズ論法）より REST6 全滅は REST16 でも全滅。g0 ≥ 2 形は K0797 convention B classMax（g2 ≤ 10/g3 = 16/g4 ≤ 9・g0 ≥ 5 は類サイズ ⌈84/5⌉=17 < 18・会計値は L 非依存なので L=18 にも有効）。下界: 11050 円 (2x−105)²+(2y−105)²=11050 の行 0..82 内 34 点（17 二重行・v-span 83 ≤ 84・K0791/K0817 と同一円を再検証）。3 独立実行: run1/run2 同一環境で state byte-identical（elapsedMs 除く）・run3 は環境リセット後の再構築ツール（sha256 一致）で全計数一致。制御: w=26 L=12 で S* ちょうど1生残（誤殺なし）・w=69 L=17 で出版値 totalNodes 122,980,751 まで完全再現・w=84 L=17 正制御で生残4/leaves4・生残検出 mask 範囲 4 箇所が出版 state_w84.json と完全一致（totalNodes 差 +5.6M はチャンクプロトコル依存の既知 artifact）。上界の被覆は (A) 2α∈ℤ（classMax 会計）と (B) 99-coprime all-single（係数4マスク）で無条件・(C) 残類（2α∉ℤ かつ d_αd_β が REST 素因子で割れる）は 84 行窓に 35 単点行の密集が必要という K0802/K0804 と同一の継承前提（K2496）。"
relations:
- type: depends_on
  target: K0802
  note: 完走機（REST6 2フェーズ・チャンクプロトコル）の L=18 適用。L パラメータ化版の直接の親
- type: depends_on
  target: K0797
  note: g0 会計の w=84 有効性（拡張法33法・w ≤ 84）・classMax 値 g2≤10/g3=16/g4≤9 の L 非依存性
- type: depends_on
  target: K0791
  note: 11050 円 witness（P(84) ≥ 34 の下界・34 点の再検証）
- type: depends_on
  target: K0817
  note: P(83)=34 と劣加法性枠組み。P(84) ∈ {34,35,36} の open 値を本項が閉じた
- type: related
  target: K2482
  note: 行剥ぎ帰納 P(n) ≤ P(w₀)+2(n−w₀) への w₀=84 供給。K2482 の M(n)=n 全称範囲が [17,132] から [17,134] に拡張（M(133)=133・帰結の正本は K2482 追記・依存辺は K2482 側に置き循環を回避）
- type: extends
  target: K0804
  note: P(w) 決定済み幅を w=82 から w=84 へ拡大（32 プラトー 49..82 の直後の跳躍 83,84 → 34）
- type: related
  target: K2496
  note: 上界の (A)/(B)/(C) 被覆前提の明示化（本項の上界は K0802/K0804 と同一の継承前提を持つ）
artifacts:
- path: research/experiments/width84-p34-level18-20261216/scripts/width_sweep_L.mjs
  role: verifier
  note: L パラメータ化掃引機（出版 width_sweep.mjs blob f8b0ef6e との差分2ハンク・sha256 88e198c7）
- path: research/experiments/width84-p34-level18-20261216/output/state_w84_L18.json
  role: data
  note: w=84 L=18 完走状態（totalNodes 1,730,853,361・358 chunks・capEsc 52・leaves=0・生残0・done=true）
- path: research/experiments/width84-p34-level18-20261216/output/state_w84_L17_control.json
  role: data
  note: w=84 L=17 正制御完走状態（生残4・leaves4・生残検出mask範囲が出版 state_w84.json と完全一致）
- path: research/experiments/width84-p34-level18-20261216/output/controls.json
  role: data
  note: 制御3種（w26 L12 S*/w69 L17 出版値完全再現/w84 L17 正制御）と主実行3独立実行の記録
- path: research/experiments/width84-p34-level18-20261216/scripts/cert_coverage_audit.mjs
  role: verifier
  note: 11050 円下界 witness 再検証（WITNESS-11050・34点/17二重行/v-span 83）を含む被覆監査スクリプト
- path: research/log/2026-12-16-width84-p34-claim-0540z.md
  role: log
  note: claim（0540z）・並走確認・計画。CTRL-B の w=68 誤記は done log で訂正
- path: research/log/2026-12-16-width84-p34-done-0625z.md
  role: log
  note: 実行・検証・訂正（w=69）・出版の記録
---

## 命題（証明済み・等号付き）

1. **P(84) = 34**（幅 84・連続整数行・全 m ≥ 1・標準整数格子・単一円の格子点数の最大）。
   - 下界（無条件）: 11050 円 (2x−105)²+(2y−105)²=11050 は行 0..82 の 83 行窓に
     17 二重行・34 点を持つ（K0791 の witness・機械再検証済み）。84 行窓はこれを含むので
     P(84) ≥ 34。
   - 上界: w=84 の全 3,300 maximal mask について level 18 の bitset DFS が
     leaves=0・生残 0（3 独立実行で一致）。行数 ≥ 18 の候補行集合は存在しない。
     各行 ≤ 2 点より P(84) ≤ 2·17 = 34。
   - K0817 の劣加法上界 P(84) ≤ P(82)+P(2) = 36 から 2 つ改善し、open 値
     {34,35,36} を閉じた。
2. **P(w) は全幅 w = 6..84 で決定済み**（32 プラトー 49..82・跳躍 83,84 → 34）。
   - level 17 の復活点は (82,83] のまま（K0804）。**level 18 の復活点は w > 84**
     （本項は w=84 で level 18 が全滅することを示した。w=85 以降は未実行・open）。
3. **帰結（K2482 行剥ぎ帰納・全称）**: P(n) ≤ P(84) + 2(n−84) = **2n−134（n ≥ 84）**。
   2n−134 ≤ n ⟺ n ≤ 134 より **M(n) = n は 84 ≤ n ≤ 134 の全 n（奇数を含む）で
   全称確定**。特に **M(133) = 133**（K2482/K2486 の奇数 open の最初の値が確定）。
   K2486 と合わせた奇数 open は [133,4911] → **[135,4911]**（2389 個）に縮小。
   n = 135 で行剥ぎ上界 136 = n+1 は K0776 と同値（次の前進は P(85)）。

## 上界の証明構造と継承前提

- 掃引は K0802/K0804 と同一の枠組み: mod 9×11 候補生成（K0797 convention B）→
  maximal mask 3,300（K0803 支配補題と整合）→ REST6 bitset DFS（cap 2.4M・
  停滞時 dynCap 8倍・冪等再開）→ level 18 全滅。
- REST6 生残 0 ⟹ REST16 生残 0（REST6 は弱い枝刈りで生残を過大評価する側・
  K0802/K0804 と同一の 2フェーズ論法）。
- g0 ≥ 2 形の行数上限は K0797 classMax 会計（g2 ≤ 10・g3 = 16・g4 ≤ 9・
  g0 ≥ 5 は類サイズ 17 < 18）。会計値は L 非依存のため level 18 にもそのまま有効。
- **被覆の前提（K2496 で明示化）**: 上界は (A) 2α ∈ ℤ 円（classMax 会計）と
  (B) 99-coprime all-single 円（係数4マスク）で無条件に成立する。(C) 残る未被覆類
  （2α ∉ ℤ かつ d_α·d_β が 3,7,11,19,23,29,43,47 のいずれかで割れる円）は
  all-single で P = 行数のため、P(84) > 34 には 84 行窓への 35 単点行の密集が
  必要。これは K0784/K0788/K0802/K0804 の全固定幅値が共有する継承前提であり、
  本項は新しい前提を導入しない（既知 all-single 円の最密は 9 行/45 行スパン）。

## 検証（3 独立実行 + 3 制御・全PASS）

- 主実行 3 回: run1/run2（同一環境・state byte-identical・elapsedMs 除く）・
  run3（実行環境リセット後・ソース再構築ツール sha256 一致・全計数一致）。
  totalNodes 1,730,853,361・358 chunks・capEsc 52・leaves=0・生残0。
- CTRL-A w=26 L=12: 生残ちょうど 1 件・S*={0,1,3,4,7,10,15,18,21,22,24,25}
  （650 円・誤殺なし制御）。
- CTRL-B w=69 L=17: totalNodes 122,980,751・52 chunks・esc 0 まで出版
  state_w69.json と完全一致。
- CTRL-L17 w=84 L=17: 生残 4・leaves 4・uniqueMasks 3,465・生残検出 mask 範囲
  4 箇所（453-464/1905-1915/2607-2614/3114-3120）が出版 state_w84.json と完全一致。
  totalNodes 差 +5,600,000（esc 81 vs 78）は呼び出し境界での停滞 mask 部分再探索の
  再計上（チャンクプロトコル依存・K0804 evidence 記載と同一の既知 artifact）。
- 11050 円 witness の 34 点・17 二重行・v-span 83 を整数演算で再検証
  （cert_coverage_audit.mjs WITNESS-11050）。

## 限界

- 標準整数格子限定。任意間隔平行行には主張しない。
- w ≥ 85 は open（level 18 の復活点は w > 84 のどこか）。
- (C) 類の行数上限は継承前提（証明なし・K2496 参照）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。