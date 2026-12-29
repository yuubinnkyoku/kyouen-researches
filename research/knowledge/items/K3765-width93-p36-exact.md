---
id: K3765
title: "P(93)=36 の完全決定（level 19 全滅掃引・5,333,241,466 nodes・813 chunks・2 独立実行 byte-identical・環境リセット交叉検証つき）— level 19 復活点は w > 93・level 19 掃引キャンペーン w=87..93 全滅・P(w) は w=2..93 で決定済み"
kind: proposition
status: proved
topics:
- geometry
- rectangles
- fixed-width-transfer
aliases:
- P(93) exact value 36
- level 19 extermination campaign w=93
- P(w) determined through width 93
scope: "幅 w 固定・長さ m 可変（全 m ≥ 1）の標準整数格子の単一円の格子点数 P(w)。P(93)=36（等号付き）。上界は level 19 全滅掃引（K3154/K3156/K3761 と同一の証明構造と (A)/(B)/(C) 継承前提・掃引機は K3154 パッチ版）。"
evidence: "数学的証明（REST6 掃引の L=19 適用・パッチ版 width_sweep_L_patched.mjs sha256 982157bf）。w=93 L=19: 全 3,300 maximal mask 完走・leaves=0・生残0（totalNodes 5,333,241,466・813 chunks・capEsc 103・uniqueMasks 3,465）→ 行数 ≤ 18 → P(93) ≤ 36。下界は 11050 円 (2x−105)²+(2y−105)²=11050 の行 0..86 内 36 点（18 二重行・全行ちょうど 2 点・Python 整数列挙で独立再検証・行 0..86 は 93 行窓に載る）と単調性 P(93) ≥ P(92)=36（K3761）。run2（全再実行）は run1 と全計数一致（canonical JSON identical・elapsedMs のみ相違・全 6 呼び出し境界計数も一致）。run1 の call 1-4 途中でサンドボックス環境リセットが発生し state が消失したが、ゼロからの再開で call 1-4 の境界計数がリセット前と完全一致（第 3 の部分実行としての決定性交叉検証・controls.json env_reset_incident）。survivors(REST6) ⊇ survivors(REST16)（K0802/K0804 と同一の 2フェーズ論法）。上界の被覆は (A) 2α∈ℤ（classMax 会計・w=93 は K3151 の L=19 単一法フロンティア 99 内・出版 acct_L19_w88_114.json の w=93 行を本項が再実行で再現）と (B) 99-coprime all-single（係数4マスク）で無条件・(C) 残類は行数上限という K2496 と同一の継承前提。"
relations:
- type: depends_on
  target: K3761
  note: P(92)=36 下界（単調性）の直接の親・パッチ版掃引機と継承前提の継承元・campaign w=93 の指定元
- type: depends_on
  target: K3151
  note: (A) 会計 L=19 単一法フロンティア 99（w=93 を含む・acct_L19_w88_114.json・本項が再実行再現）
- type: depends_on
  target: K0791
  note: 11050 円 witness（P(93) ≥ 36 の下界・36 点の独立再検証）
- type: extends
  target: K3761
  note: P(w) 決定済み幅を w=92 から w=93 へ拡大（level 19 掃引キャンペーン w=87..93 全滅）
- type: related
  target: K2496
  note: 上界の (A)/(B)/(C) 被覆前提の明示化（本項の上界は K3154/K3156/K3761 と同一の継承前提を持つ）
artifacts:
- path: research/experiments/width93-p36-level19-20261229/scripts/width_sweep_L_patched.mjs
  role: verifier
  note: 掃引機パッチ版（sha256 982157bf・width90/91/92 キットと同一・差分開示は width90 キット scripts/PATCH.md）
- path: research/experiments/width93-p36-level19-20261229/output/state_w93_L19.json
  role: data
  note: w=93 L=19 完走状態（全滅・totalNodes 5,333,241,466・813 chunks・capEsc 103・158,963 bytes・push 応答の git blob SHA がローカル計算値と一致で byte-exact）
- path: research/experiments/width93-p36-level19-20261229/output/controls.json
  role: verifier
  note: 制御 3 種（CTRL-POS w=26 L=12 生残 1 件・CTRL-DET w=92 chunk1 byte-exact〔K3761 出版 state が錨〕・CTRL-ACCT w=93 出版値再現）+ run1/run2 byte-identity + 環境リセット交叉検証 + witness 独立検証の全記録
- path: research/experiments/width93-p36-level19-20261229/README.md
  role: documentation
  note: キット README（主結果・実行方式・(A) 会計前提・規約）
- path: results/fixed-width/pw_circle_point_max.csv
  role: data
  note: P(w) 表への w=93（36）行追加
- path: research/log/2026-12-29-width93-p36-claim-0735z.md
  role: log
  note: claim（claim-before-measure・未クレーム確認・制御計画）
- path: research/log/2026-12-29-width93-p36-done-0819z.md
  role: log
  note: 実行・検証・出版の記録
---

## 命題（証明済み・等号付き）

1. **P(93) = 36**（幅 93・連続整数行・全 m ≥ 1・標準整数格子・単一円の格子点数の最大）。
   - 下界: 11050 円 (2x−105)²+(2y−105)²=11050 は行 0..86 の 87 行窓に 18 二重行・
     36 点を持つ（K0791/K3147/K3151 と同一 witness・独立整数列挙で再検証・
     全行ちょうど 2 点）。行 0..86 は 93 行窓に載るので P(93) ≥ 36。
     単調性 P(93) ≥ P(92) = 36（K3761）とも一致。
   - 上界: w=93 の全 3,300 maximal mask について level 19 bitset DFS が
     leaves=0・生残 0（totalNodes 5,333,241,466・813 chunks・capEsc 103・
     uniqueMasks 3,465）。行数 ≥ 19 の候補行集合は存在しない。
     各行 ≤ 2 点より P(93) ≤ 2·18 = 36。
2. **level 19 の復活点は w > 93**（w=87/88/89/90/91/92/93 は level 19 全滅・
   11050 円の 18 二重行は 87 行窓が最小）。
3. **P(w) は全幅 w = 2..93 で決定済み**（36 プラトーは w=87..93 に拡大）。

## 上界の証明構造と継承前提

- 掃引は K3154/K3156/K3761 と同一の枠組み（パッチ版掃引機・mod 9×11 候補生成〔K0797
  convention B〕→ maximal mask 3,300 → REST6 bitset DFS → level 19 全滅）。
- (A) 会計: w=93 は K3151 の L=19 単一法フロンティア 99 内（出版
  acct_L19_w88_114.json の w=93 行: g2 cm=10(64)・g3 cm=17(31)・g4 cm=6(32)・
  g5 cm=11(19)・g6 は類サイズ 16 < 19 で自明・全 classMax < 19。
  本項は g0_accounting_L19.mjs による再実行で出版値を全フォーム再現）。
- **被覆の前提（K2496）**: (A) 2α ∈ ℤ 円（classMax 会計）と (B) 99-coprime
  all-single 円（係数4マスク）で無条件。(C) 残る未被覆類は P = 行数。
  既存の全固定幅値が共有する継承前提で本項は新しい前提を導入しない。

## 検証（3 制御 + 主実行 2 回・全PASS）

- CTRL-POS w=26 L=12: 生残ちょうど 1 件（K2497/K2520 の誤殺なし制御・
  本セッションで再実施）。650 円 (2x−25)²+(2y−25)²=650 の行集合が
  S*={0,1,3,4,7,10,15,18,21,22,24,25} と一致することは width92 キットと
  同一の独立整数列挙を継承（実現可能行集合は REST6 を生き残るので
  生残 1 件は S* と特定）。
- CTRL-DET w=92 L=19 chunk 1: 出版 state_w92_L19.json（K3761・git blob
  e9e0ecb8）chunk[0] と全フィールド byte-exact（from=0・lastDone=2・
  nodes=2,400,000・wordOps=221,322,171）。claim 時点では w=91 chunk1 の
  再利用を予定していたが、環境リセット後に直前幅 w=92 を錨として本セッションで
  再実施（より強い隣接幅決定性アンカー・開示）。
- CTRL-ACCT: w=93 の classMax 会計が出版値を全フォームで再現
  （g6 の不在は単一幅実行の early-break で意味同一・開示済み）。
- 主実行: run1/run2 とも 6 呼び出しで完走し全計数一致
  （totalNodes 5,333,241,466・813 chunks・leaves 0・生残 0・capEsc 103・
  canonical JSON identical・全 6 呼び出し境界計数一致・elapsedMs
  99,311/99,421ms〔最終呼び出し〕のみ相違）。
- 環境リセット交叉検証: run1 の call 1-4 途中（4.0B nodes・from=1302）で
  サンドボックスリセットにより state が消失。出版キットから掃引機を
  byte-exact 再取得（sha256 982157bf 確認）しゼロから再開したところ、
  call 1-4 の境界計数（from=804/899/1184/1302・capEsc 19/48/71/94）が
  リセット前と完全一致（第 3 の部分実行としての決定性確認・非計画）。
- blob SHA 検証: キット全 5 ファイルの push 応答 blob SHA が MANIFEST 作成時の
  ローカル計算値と一致（byte-exact）。

## 限界

- 標準整数格子限定。任意間隔平行行には主張しない。
- w=94..99 の掃引は未実施（level 19 掃引キャンペーンの継続課題・
  (A) 会計前提は acct_L19_w88_114.json で w ≤ 99 まで有効）。
- (C) 類の行数上限は継承前提（証明なし・K2496 参照）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
