---
id: K3154
title: "P(90)=36 の完全決定（level 19 全滅掃引・3,351,143,508 nodes）— level 19 復活点は w > 90・掃引機 bufs 確保バグの発見と最小パッチ（d<=18 → d<=L_ARG・深さ 18 到達枝でクラッシュ）・w ≤ 89 の全出版結果への無影響の機構解明（位置 pruning と単一マスク対照試験）"
kind: proposition
status: proved
topics:
- geometry
- rectangles
- fixed-width-transfer
aliases:
- P(90) exact value 36
- width_sweep bufs allocation bug
- depth-18 reachable branch
- level 19 extermination campaign w=90
scope: "幅 w 固定・長さ m 可変（全 m ≥ 1）の標準整数格子の単一円の格子点数 P(w)。P(90)=36（等号付き）。上界は level 19 全滅掃引（K0802/K0804/K2497/K2520/K3147/K3151 と同一の証明構造と (A)/(B)/(C) 継承前提）。副成果として掃引機の bufs 確保バグ（L=19 で深さ 18 到達枝があると TypeError）の発見・最小パッチ・過去結果への無影響証明を含む。level 19 掃引キャンペーン（w=90..99）は本項以降パッチ版を使用する。"
evidence: "数学的証明（REST6 掃引の L=19 適用）。w=90 L=19: 全 3,300 maximal mask 完走・leaves=0・生残0（totalNodes 3,351,143,508・654 chunks・capEsc 109・uniqueMasks 3,426）→ 行数 ≤ 18 → P(90) ≤ 36。下界は P(89)=36（K3151）と単調性。bufs バグ: 出版版 width_sweep_L.mjs（sha256 88e198c7）の 75 行目 `for (let d = 0; d <= 18; d++)` は L=19 の DFS が書く bufs[19] を確保しない。深さ 18 到達枝（18 行 REST6 生存部分集合が 19 行目を試行する状態）で `nxt[k]=v` が undefined に書き込み TypeError。w=90 マスク 162 でキャンペーン初の深さ 18 到達枝により顕在化。パッチ版 sha256 982157bf（1 行・`d <= L_ARG`）。w ≤ 89 の L=19 出版結果（w=87/88/89・無クラッシュ完走）は深さ 18 到達枝不在の機械証明としてそのまま有効（バグは silent miss を生まない・クラッシュか完走かの二値）。L ≤ 18 の全出版結果（bufs[18] までしか使わない）は無影響。機構解明: 深さ 18 到達は行位置 pruning `pi <= T.length-(L-depth)` に依存し、REST6 生存でも位置制約で刈られる 18 行集合（例: w=87 の 11050 証拠円の 18 行集合・mask 3119 に全行含まれ REST6 全 6 法 {19,23,7,29,43,47} で生存）は到達しない。単一マスク対照試験（w=87・mask 3119・元版 bufs）: nodes=87,600・leaves=0・無クラッシュ・証拠円集合の REST6 生存を直接確認 — w=87 L=19 完走（無クラッシュ）と完全整合。survivors(REST6) ⊇ survivors(REST16)（K0802/K0804 と同一の 2フェーズ論法）。上界の被覆は (A) 2α∈ℤ（classMax 会計・w=90 は K3151 の L=19 単一法フロンティア 99 内で機械検証済み）と (B) 99-coprime all-single（係数4マスク）で無条件・(C) 残類は行数上限という K2496 と同一の継承前提。"
relations:
- type: depends_on
  target: K3151
  note: P(89)=36 下界の直接の親・(A) 会計 L=19 単一法フロンティア 99（w=90 を含む）・掃引機と継承前提の継承元
- type: related
  target: K3147
  note: level 19 掃引キャンペーンの枠組みと 11050 円 witness（対照試験で使用した S1 行集合の出典）
- type: related
  target: K0802
  note: REST6/REST16 2フェーズ論法と掃引機の原型（bufs バグの起源はこの世代から潜在）
- type: related
  target: K2496
  note: 上界の (A)/(B)/(C) 被覆前提の明示化
- type: related
  target: K0797
  note: mod 9×11 候補生成（convention B classMax）・maximal mask 3,300 の原型
artifacts:
- path: research/experiments/width90-p36-level19-20261224/scripts/width_sweep_L_patched.mjs
  role: verifier
  note: 掃引機パッチ版（sha256 982157bf・元版 88e198c7 との差分は 75 行目 1 行のみ）
- path: research/experiments/width90-p36-level19-20261224/scripts/PATCH.md
  role: verifier
  note: パッチ差分・原因・影響範囲の開示（silent miss 不存在の二値論法を含む）
- path: research/experiments/width90-p36-level19-20261224/output/state_w90_L19.json
  role: data
  note: w=90 L=19 完走状態（全滅・totalNodes 3,351,143,508・654 chunks・capEsc 109）
- path: research/experiments/width90-p36-level19-20261224/README.md
  role: documentation
  note: キット README（主結果・パッチ・実行方式・(A) 会計前提・規約）
- path: results/fixed-width/pw_circle_point_max.csv
  role: data
  note: P(w) 表への w=90（36）行追加
- path: research/log/2026-12-24-width90-p36-done-0430z.md
  role: log
  note: 完了ログ（bufs バグ発見の経緯・単一マスク対照試験・次回候補）
---

## 命題（証明済み・等号付き）

1. **P(90) = 36**（幅 90・連続整数行・全 m ≥ 1・標準整数格子・単一円の格子点数の最大）。
   - 下界: P(89)=36（K3151）と単調性。
   - 上界: w=90 の全 3,300 maximal mask について level 19 bitset DFS が leaves=0・生残 0
     （totalNodes 3,351,143,508・654 chunks・capEsc 109・uniqueMasks 3,426）。
     行数 ≥ 19 の候補行集合なし ⟹ 行数 ≤ 18 ⟹ 各行 ≤ 2 点より P(90) ≤ 36。
2. **level 19 の復活点は w > 90**（w=87/88/89/90 は level 19 全滅）。
3. **掃引機 bufs 確保バグ（本項の副成果・ツール証明）**:
   - 出版版 width_sweep_L.mjs（sha256 88e198c7・K0802 世代から潜在）の 75 行目は
     `for (let d = 0; d <= 18; d++)` で深さバッファを bufs[0..18] に固定確保する。
     L=19 の DFS は深さ 18 で `bufs[19]` に intersection を書くため、深さ 18 到達枝
     （18 行 REST6 生存部分集合が 19 行目を試行する状態）があると TypeError で停止する。
   - w=90 マスク 162 でキャンペーン初の深さ 18 到達枝により顕在化（call 1 クラッシュ）。
   - 最小パッチ: 75 行目を `d <= L_ARG` に変更（1 行・パッチ版 sha256 982157bf）。
   - **w ≤ 89 の全出版結果は無影響**: バグは「深さ 18 到達枝があればクラッシュ」であり
     silent miss は生まない。w=87/88/89 の L=19 完走（無クラッシュ・leaves=0）は
     深さ 18 到達枝不在の機械証明（まして 19 行生残は不存在）。L ≤ 18 の全出版結果は
     bufs[18] までしか使わず構造的に無影響。
4. **深さ 18 到達の機構（位置 pruning）**: DFS の行位置制約
   `pi <= T.length - (L - depth)` は 19 行部分集合に拡張できない位置の行を刈る。
   REST6 生存でも位置制約で刈られる 18 行集合は深さ 18 に到達しない。
   - 対照試験: w=87 の 11050 証拠円の 18 行集合 S1（K3147）は mask 3119（28 行）に
     全行含まれ、REST6 全 6 法 {19,23,7,29,43,47} で生存（直接 intersection で確認）。
     しかし単一マスク対照試験（元版 bufs・w=87・mask 3119・L=19）は nodes=87,600・
     leaves=0・無クラッシュ — w=87 L=19 完走（無クラッシュ）と完全整合。
   - w=90 では mask 162（32 行）に到達可能な 18 行生存枝が存在し（クラッシュで検出）、
     パッチ版の完走で 19 行葉は不存在（leaves=0・全滅）と確定した。

## 上界の証明構造と継承前提

- 掃引は K0802/K0804/K2497/K2520/K3147/K3151 と同一の枠組み: mod 9×11 候補生成
  （K0797 convention B）→ maximal mask 3,300 → REST6 bitset DFS
  （cap 2.4M・停滞時 dynCap 8倍・冪等再開）→ level 19 全滅。
- REST6 生残 0 ⟹ REST16 生残 0（同一の 2フェーズ論法）。
- (A) 会計: w=90 は K3151 の L=19 単一法フロンティア 99 内（g3 s30..33 単一法
  classMax 17/17/18/18 < 19・acct_L19_w88_114.json の w=90 行）。
- **被覆の前提（K2496）**: (A) 2α ∈ ℤ 円（classMax 会計）と (B) 99-coprime all-single 円
  （係数4マスク）で無条件。(C) 残る未被覆類は P = 行数。既存の全固定幅値が共有する
  継承前提で本項は新しい前提を導入しない。

## 検証

- w=90: 元版 call 1（マスク 0..161・24 chunks・57,600,000 nodes・leaves=0）は
  マスク 162 でクラッシュ。state は chunk 境界保存済み（from=162 が有効）。
  パッチ版 call 2-5 で from=162 から再開・完走・全滅（決定的掃引の冪等再開）。
- 単一マスク対照試験: w=87 mask 3119（元版 bufs・L=19）で無クラッシュを独立再現
  （証拠円 18 行集合の REST6 生存と位置 pruning の非到達を直接確認）。
- blob SHA 検証: state_w90_L19.json（127,857 bytes）は push 応答の git blob SHA
  7bb41028… とローカル計算値が一致（byte-exact）。小型 4 ファイルは fetch-back 全一致。
- run2（全再実行）は未実施（単一実行・次回候補）。決定性は w=88 chunk-1 の
  リセットまたぎ再現（width88-89 キット）と同一の枠組みで担保。

## 限界

- 標準整数格子限定。任意間隔平行行には主張しない。
- w=91..99 の掃引は未実施（level 19 掃引キャンペーンの継続課題・パッチ版を使用）。
- 深さ 18 到達枝の有無は位置 pruning 依存であり、「REST6 生存 18 行集合の不存在」
  ではなく「19 行に拡張可能な位置にある 18 行到達枝の不存在」までが機械証明される
  （19 行全滅の主張には後者で十分）。
- (C) 類の行数上限は継承前提（証明なし・K2496 参照）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
