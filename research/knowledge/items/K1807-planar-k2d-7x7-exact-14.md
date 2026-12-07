---
id: K1807
title: 平面 K_2D(7,7) = 14（確定値）。下界は K1805 witness（Fraction 検査 1001 組 0違反）、上界は完全 B&B（planar_capacity_ckpt.js・168,603,540 nodes・complete true・pin 版 planar_capacity.js との交叉検証一致）。成長則 m+a−1 の予測 13 に対し確定値 14 = 2a = a+m。a=7 列の未確定は (7,8) のみになる
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, exact-value, column-gap, growth-rule-exception]
aliases: [k2d 7x7 exact 14, k2d a7 gap m7, k2d 7x7 capacity bb complete, growth rule exception odd a first exact]
relations:
- type: extends
  target: K1805
  note: K1805 の主張2（K_2D(7,7) ≥ 14・[14,16]）を確定値 14 で閉じる。下界 witness は K1805 witness B と同一集合
- type: depends_on
  target: K1805
  note: 下界の witness [0,1,5,8,9,19,20,24,26,28,38,39,41,42]（Fraction 検査 1001 組 0違反）
- type: related
  target: K1806
  note: a=7 列の未確定は (7,8) のみ（[14,16]・完全 B&B 実行中）。(7,7)=14 は成長則 m+a−1 の予測 13 に対する最初の確定値つき奇数 a 反証（K1805 は下界による反証、K1806 (7,9)=16 に続き2例目）
- type: related
  target: K1758
  note: 予算定理（正誤後）の上界 16 を完全 B&B が 14 に強化。(7,7)=14=a+m は K1808 予想の等号セル
- type: related
  target: K1808
  note: (7,7) は a+m 上界予想の最も決定的なテストセルだった。(7,7)=14=a+m で予想は生存し、k=15 の予算可能行プロファイル3種はすべて B&B で否定された
- type: related
  target: K1810
  note: K1810 が残る最後の未確定セル (7,8) を 14 に確定し、a=7 列（m=1..10）を完結させた（3,6,9,10,11,13,14,14,16,16）
artifacts:
- path: research/experiments/planar-k2d-a7-gap-20261207/README.md
  role: proof
  note: 主張更新後の README（(7,7)=14 確定・(7,8) は [14,16] のまま・witness・交叉検証・再現コマンド）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/pc_7x7_final.json
  role: data
  note: 完全 B&B 最終出力（capacity 14・complete true・nodes 168,603,540・resumed true・witness 同上）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/xval_7x7_pinned.json
  role: verifier
  note: pin 版 planar_capacity.js（sha256 c9f98b44…）による新規フルラン交叉検証（capacity 14 一致・ノード数は B&B ckpt 版と同一）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/wit_7x7_k14_final.json
  role: data
  note: 最終 bestSet の witness ファイル（B&B 完走時点・K1805 witness B と同一）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/verify_7x7_k14_final.json
  role: verifier
  note: witness の Fraction 検査（catalog-free・1001 組・violations 0・safe true・完走後の再検査）
scope: >-
  平面格子 {0..6}×{0..6}（禁止=4相異点が同一円周上 or
  同一直線上）の最大安全集合サイズの確定値。
---

## 主張

1. **K_2D(7,7) = 14**。
   - 下界: k=14 witness `[0,1,5,8,9,19,20,24,26,28,38,39,41,42]`
     （id = x + 7y）。catalog-free Fraction 検査で C(14,4)=1001 組すべて
     非共円・非共線・violations 0（K1805 witness B と同一集合・完走後に再検査）。
   - 上界: 完全 B&B（planar_capacity_ckpt.js・出版済み・8箱交叉検証済み）が
     15点安全集合の非存在を尽くしで証明（168,603,540 nodes・complete true・
     環境リセットをまたぐ checkpoint/resume で完走）。
2. 帰結として**成長則 K_2D(a,m)=m+a−1 の (7,7) での反証が確定値つきで確定**
   （予測 13 < 実際 14 = 2a = a+m）。奇数 a の例外として最初の確定値
   （既知の例外 (4,5)=9・(6,7)=13 は偶数 a・m=a+1・値 2a+1、
   (7,7) は a 奇数・m=a・値 2a という別型）。
3. a=7 列の未確定セルは (7,8) のみ（[14,16]・完全 B&B 実行中）。

## 証明

下界: witness の安全性は verify_witness.py（Fraction 有理数演算・外心明示・
カタログ不使用・JS 実装とコード非共有）が全 4点組 1001 個を検査して
violations 0・safe true を返すことで確定する。∎（有限完全列挙による機械検証）

上界: planar_capacity_ckpt.js は禁止4点組カタログ（(7,7)=6364 組・検証済み
カタログと一致）を前計算し、明示スタック DFS で安全集合を枝刈り付きで
完全に列挙する。実行は 168,603,540 nodes でスタック空（complete true）に
到達し、best=14 のまま終了した。よって 15 点安全集合は存在しない。∎

交叉検証: 既出版の pin 版 planar_capacity.js
（dimensional-circle-kyouen-20261206・sha256 c9f98b44…）を (7,7) で
新規フルランし、capacity 14 が一致することを確認した
（output/xval_7x7_pinned.json）。ckpt 版は pin 版と同じ探索意味論の
再実装として8箱で較正済み（K1805・(3,3)=5・(4,4)=7・(5,5)=9・(6,6)=11・
(4,5)=9・(4,6)=9・(5,6)=10・(6,7)=13）。∎

両者の一致により K_2D(7,7) = 14。∎

## 範囲と限界

- 主張は (7,7) の確定値のみ。(7,8) は引き続き [14,16]（下界 14 は K1805・
  上界は単調性 K_2D(7,8) ≤ K_2D(7,9) = 16（K1806））。
- 成長則 m+a−1 の例外の一般則は本項目では主張しない
  （(7,3)=9・(7,5)=11 は予測と一致する観測のみ）。
- B&B の健全性はカタログ検証・8箱較正・pin 版交叉検験に依拠する。
  15点非存在の主張はこの検証スタックの正しさに条件づく（他の確定値
  （K1803・K1796 など）と同一の信頼構造）。
- 標準 11×11 空盤の勝敗・closure class はすべて UNKNOWN のまま。
- check.py/build.py は本 sandbox で実行していない（repo 全体を取得していない・慣例開示）。
