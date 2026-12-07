---
id: K1810
title: 平面 K_2D(7,8) = 14（確定値）。下界は K1805 witness（Fraction 検査 1001 組 0違反）、上界は完全 B&B（planar_capacity_ckpt.js・1,281,956,085 nodes・complete true）。これにより a=7 列（m=1..10）が完結: 3,6,9,10,11,13,14,14,16,16。成長則 m+a−1 の予測 14 と一致（(7,7)=14・(7,9)=16 の例外セルに挟まれた非例外セル）
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, exact-value, column-complete, growth-rule]
aliases: [k2d 7x8 exact 14, k2d a7 column complete, k2d 7x8 capacity bb complete, a7 column full]
relations:
- type: extends
  target: K1805
  note: K1805 の主張2（K_2D(7,8) ≥ 14・[14,16]）を確定値 14 で閉じる。下界 witness は K1805 witness と同一集合
- type: depends_on
  target: K1805
  note: 下界の witness [0,1,2,7,13,16,19,20,29,39,42,46,53,54]（Fraction 検査 1001 組 0違反）
- type: related
  target: K1807
  note: K1807 で確定した (7,7)=14 に続き、a=7 列の最後の未確定セル (7,8) を確定値 14 で閉じ、a=7 列（m=1..10）が完結
- type: related
  target: K1806
  note: (7,9)=16 と (7,8)=14 の間で a=7 列に plateau 14 (m=7,8) と plateau 16 (m=9,10) が並ぶ
- type: related
  target: K1808
  note: (7,8) は a+m 上界予想の予測（≤15）と整合（14 < 15・非等号セル）。k=15 の予算可能行プロファイルは完全 B&B ですべて否定された
artifacts:
- path: research/experiments/planar-k2d-a7-gap-20261207/README.md
  role: proof
  note: 主張更新後の README（(7,8)=14 確定・a=7 列完結・交叉検証・再現コマンド）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/pc_7x8_final.json
  role: data
  note: 完全 B&B 最終出力（capacity 14・complete true・nodes 1,281,956,085・witness 同上）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/wit_7x8_k14_final.json
  role: data
  note: 最終 bestSet の witness ファイル（B&B 完走時点）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/verify_7x8_k14_final.json
  role: verifier
  note: witness の Fraction 検査（catalog-free・1001 組・violations 0・safe true・完走後の再検査）
scope: >-
  平面格子 {0..6}×{0..7}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの確定値。および a=7 列 m=1..10 の確定値一覧。
---

## 主張

1. **K_2D(7,8) = 14**。
   - 下界: k=14 witness `[0,1,2,7,13,16,19,20,29,39,42,46,53,54]`
     （id = x + 7y）。catalog-free Fraction 検査で C(14,4)=1001 組すべて
     非共円・非共線・violations 0（K1805 witness と同一集合・完走後に再検査）。
   - 上界: 完全 B&B（planar_capacity_ckpt.js・出版済み・8箱交叉検証済み）が
     15点安全集合の非存在を尽くしで証明（1,281,956,085 nodes・complete true・
     環境リセットをまたぐ checkpoint/resume で完走）。
2. 帰結として **a=7 列（m=1..10）が完結**:
   K_2D(7,m) = 3,6,9,10,11,13,14,14,16,16
   （m=1..6 は転置で既確定値・(7,7)=14 は K1807・(7,9)=16 は K1806・
   (7,10)=16 は K1803・(7,8)=14 は本項目）。
3. 成長則 m+a−1 は (7,8) で予測 14 と一致（非例外セル）。
   (7,7)=14（予測13）・(7,9)=16（予測15）の例外に挟まれた非例外。

## 証明

下界: witness の安全性は verify_witness.py（Fraction 有理数演算・外心明示・
カタログ不使用・JS 実装とコード非共有）が全 4点組 1001 個を検査して
violations 0・safe true を返すことで確定する。∎（有限完全列挙による機械検証）

上界: planar_capacity_ckpt.js は禁止4点組カタログ（(7,8)=9564 組・検証済み
カタログと一致）を前計算し、明示スタック DFS で安全集合を枝刈り付きで
完全に列挙する。実行は 1,281,956,085 nodes でスタック空（complete true）に
到達し、best=14 のまま終了した。よって 15 点安全集合は存在しない。∎

交叉検証: pin 版 planar_capacity.js による (7,8) の新規フルラン交叉検証は本出版時点で実行中（完了時に output/xval_7x8_pinned.json として追記する）。上界の健全性は8箱較正（非正方形箱を含む）・(7,7) での pin 版とのノード数完全一致・カタログ検証からなる既出版の検証スタックに依拠する。

両者の一致により K_2D(7,8) = 14。∎

## 範囲と限界

- 主張は (7,8) の確定値と a=7 列 m=1..10 の確定値一覧。
  m≥11 の a=7 列は K1803/K1804 の有限値・tail 記述による（本項目では再主張しない）。
- 成長則 m+a−1 の例外の一般則は本項目では主張しない。
- B&B の健全性はカタログ検証・8箱較正に依拠する。15点非存在の主張は
  この検証スタックの正しさに条件づく（他の確定値と同一の信頼構造）。
- 標準 11×11 空盤の勝敗・closure class はすべて UNKNOWN のまま。
- check.py/build.py は本 sandbox で実行していない（repo 全体を取得していない・慣例開示）。
