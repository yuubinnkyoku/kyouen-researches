---
id: K3156
title: "P(91)=36 の完全決定（level 19 全滅掃引・3,968,441,466 nodes・732 chunks）— level 19 復活点は w > 91・level 19 掃引キャンペーン w=87..91 全滅・パッチ版掃引機の本格運用 1 例目"
kind: proposition
status: proved
topics:
- geometry
- rectangles
- fixed-width-transfer
aliases:
- P(91) exact value 36
- level 19 extermination campaign w=91
scope: "幅 w 固定・長さ m 可変（全 m ≥ 1）の標準整数格子の単一円の格子点数 P(w)。P(91)=36（等号付き）。上界は level 19 全滅掃引（K0802/K0804/K2497/K2520/K3147/K3151/K3154 と同一の証明構造と (A)/(B)/(C) 継承前提・掃引機は K3154 パッチ版）。"
evidence: "数学的証明（REST6 掃引の L=19 適用・パッチ版 width_sweep_L_patched.mjs sha256 982157bf）。w=91 L=19: 全 3,300 maximal mask 完走・leaves=0・生残0（totalNodes 3,968,441,466・732 chunks・capEsc 103・uniqueMasks 3,439）→ 行数 ≤ 18 → P(91) ≤ 36。下界は P(90)=36（K3154）と単調性 P(91) ≥ P(90)。survivors(REST6) ⊇ survivors(REST16)（K0802/K0804 と同一の 2フェーズ論法）。上界の被覆は (A) 2α∈ℤ（classMax 会計・w=91 は K3151 の L=19 単一法フロンティア 99 内で機械検証済み）と (B) 99-coprime all-single（係数4マスク）で無条件・(C) 残類は行数上限という K2496 と同一の継承前提。"
relations:
- type: depends_on
  target: K3154
  note: P(90)=36 下界の直接の親・パッチ版掃引機（bufs 確保修正）と継承前提の継承元
- type: depends_on
  target: K3151
  note: (A) 会計 L=19 単一法フロンティア 99（w=91 を含む・acct_L19_w88_114.json）
- type: related
  target: K3147
  note: level 19 掃引キャンペーンの枠組みと 11050 円 witness
- type: related
  target: K2496
  note: 上界の (A)/(B)/(C) 被覆前提の明示化
artifacts:
- path: research/experiments/width91-p36-level19-20261224/scripts/width_sweep_L_patched.mjs
  role: verifier
  note: 掃引機パッチ版（sha256 982157bf・width90 キットと同一・差分開示は width90 キット scripts/PATCH.md）
- path: research/experiments/width91-p36-level19-20261224/output/state_w91_L19.json
  role: data
  note: w=91 L=19 完走状態（全滅・totalNodes 3,968,441,466・732 chunks・capEsc 103）
- path: research/experiments/width91-p36-level19-20261224/README.md
  role: documentation
  note: キット README（主結果・実行方式・(A) 会計前提・規約）
- path: results/fixed-width/pw_circle_point_max.csv
  role: data
  note: P(w) 表への w=91（36）行追加
---

## 命題（証明済み・等号付き）

1. **P(91) = 36**（幅 91・連続整数行・全 m ≥ 1・標準整数格子・単一円の格子点数の最大）。
   - 下界: P(90)=36（K3154）と単調性。
   - 上界: w=91 の全 3,300 maximal mask について level 19 bitset DFS が leaves=0・生残 0
     （totalNodes 3,968,441,466・732 chunks・capEsc 103・uniqueMasks 3,439）。
     行数 ≥ 19 の候補行集合なし ⟹ 行数 ≤ 18 ⟹ 各行 ≤ 2 点より P(91) ≤ 36。
2. **level 19 の復活点は w > 91**（w=87/88/89/90/91 は level 19 全滅・
   11050 円の 18 二重行は 87 行窓が最小）。

## 上界の証明構造と継承前提

- 掃引は K3154 と同一の枠組み（パッチ版掃引機・mod 9×11 候補生成〔K0797
  convention B〕→ maximal mask 3,300 → REST6 bitset DFS → level 19 全滅）。
- (A) 会計: w=91 は K3151 の L=19 単一法フロンティア 99 内。
- **被覆の前提（K2496）**: (A) 2α ∈ ℤ 円（classMax 会計）と (B) 99-coprime all-single 円
  （係数4マスク）で無条件。(C) 残る未被覆類は P = 行数。既存の全固定幅値が共有する
  継承前提で本項は新しい前提を導入しない。

## 検証

- w=91: パッチ版 6 呼び出しで完走・全滅・クラッシュなし（深さ 18 到達枝が
  存在してもパッチ版は正常に探索する）。call 1 は環境切断で from=28 停止後、
  冪等再開（state は chunk 境界保存・決定的掃引）。
- blob SHA 検証: state_w91_L19.json（143,065 bytes）は push 応答の git blob SHA
  64afe539… とローカル計算値が一致（byte-exact）。
- run2（全再実行）は未実施（単一実行・次回候補）。

## 限界

- 標準整数格子限定。任意間隔平行行には主張しない。
- w=92..99 の掃引は未実施（level 19 掃引キャンペーンの継続課題）。
- (C) 類の行数上限は継承前提（証明なし・K2496 参照）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
