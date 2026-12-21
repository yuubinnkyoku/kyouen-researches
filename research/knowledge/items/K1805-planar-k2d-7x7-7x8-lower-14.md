---
id: K1805
title: 平面 K_2D(7,7) ≥ 14・K_2D(7,8) ≥ 14（a=7 列ギャップ m=7,8 の下界）。成長則 K_2D(a,m)=m+a−1 は (7,7) で反証（予測13・最初の奇数a例外。既知の例外 (4,5)=9・(6,7)=13 は a 偶数・m=a+1・値 2a+1 に対し (7,7) は a 奇数・m=a・値 ≥2a）。(7,7) は SA と完全 B&B の2独立経路で相異なる witness、(7,8) は B&B witness。いずれも Fraction 検査 C(14,4)=1001 組 0違反
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, lower-bound, column-gap, growth-rule-exception]
aliases: [k2d 7x7 lower 14, k2d 7x8 lower 14, k2d a7 gap m7 m8, growth rule refuted odd a, k2d 77 square 14]
relations:
- type: extends
  target: K1804
  note: K1804 が完結させた a=7 列（m=1..6 転置・m=10..16 有限値・m≥16 tail）の残るギャップ m=7,8,9 のうち m=7,8 の下界を確定。a=7 列の未確定は m=9 のみになる
- type: depends_on
  target: K1758
  note: 予算定理（正誤後）による上界 K_2D(7,7) ≤ 16、および成長則 m+a−1 とその既知の例外 (4,5)=9・(6,7)=13 の記録
- type: related
  target: K1803
  note: 単調性による上界 K_2D(7,8) ≤ K_2D(7,9) ≤ K_2D(7,10)=16
- type: related
  target: K1791
  note: 埋め込みによる従来の下界 (7,7) ≥ 13・(7,8) ≥ 13（(6,7)=13・(6,8)=13）を 14 に更新
- type: related
  target: K1806
  note: K1806 が残るギャップ m=9 を K_2D(7,9)=16 に確定し、(7,8) の上界を単調性で 16 に更新。a=7 列の未確定は (7,7)・(7,8) のみになる
- type: related
  target: K1807
  note: K1807 が (7,7) を完全 B&B（168,603,540 nodes 完走・pin 版 planar_capacity.js 交叉検証と node 数完全一致）で 14 に確定。bestSet は本項目の witness B と同一。a=7 列の未確定は (7,8) のみになる
- type: related
  target: K1810
  note: K1810 が (7,8) を完全 B&B（1,281,956,085 nodes 完走）で 14 に確定し、主張2の下界を閉じた。bestSet は本項目の (7,8) witness と同一。これにより a=7 列（m=1..10）が完結
artifacts:
- path: research/experiments/planar-k2d-a7-gap-20261207/README.md
  role: proof
  note: 主張・witness 3本・交叉検証8箱・再現コマンド・範囲と限界
- path: research/experiments/planar-k2d-a7-gap-20261207/output/wit_7x7_k14_sa_s1.json
  role: data
  note: (7,7) witness A [0,1,6,11,12,15,17,21,23,34,37,38,44,48]（SA seed 1・69,064 moves・k=16/15 陰性の後 k=14 で best_score 0）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/wit_7x7_k14_bb_inflight.json
  role: data
  note: (7,7) witness B [0,1,5,8,9,19,20,24,26,28,38,39,41,42]（完全 B&B in-flight bestSet・6.7M nodes 時点・A と相異なる）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/wit_7x8_k14_inflight.json
  role: data
  note: (7,8) witness [0,1,2,7,13,16,19,20,29,39,42,46,53,54]（完全 B&B in-flight bestSet・8.0M nodes 時点）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/verify_7x7_k14_sa_s1.json
  role: verifier
  note: witness A の Fraction 検査（catalog-free・1001 組・violations 0・safe true）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/verify_7x7_k14_bb_inflight.json
  role: verifier
  note: witness B の Fraction 検査（同上）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/verify_7x8_k14_inflight.json
  role: verifier
  note: (7,8) witness の Fraction 検査（同上）
- path: research/experiments/planar-k2d-a7-gap-20261207/scripts/planar_capacity_ckpt.js
  role: code
  note: checkpoint 付き完全 B&B（既出版 planar_capacity.js pin c9f98b44 と同意味論の再実装・交叉検証8箱すべて既出版値と一致・カタログ構築は検証済み 6364/9564/13410 組と一致・kill+resume 再現試験済み）
scope: >-
  平面格子 {0..6}×{0..6} および {0..6}×{0..7}（禁止=4相異点が同一円周上 or
  同一直線上）の最大安全集合サイズの下界。上界・確定値は含まない。
---

## 主張

1. **K_2D(7,7) ≥ 14**。2つの相異なる witness（後述）があり、いずれも
   catalog-free Fraction 検査で C(14,4)=1001 組すべて非共円・非共線。
2. **K_2D(7,8) ≥ 14**。witness 1本、同検査で 1001 組 0違反。
3. 帰結として**成長則 K_2D(a,m)=m+a−1 は (7,7) で反証**される
   （予測 13 < 実下界 14）。同則の既知の例外は (4,5)=9・(6,7)=13 のみで
   いずれも a 偶数・m=a+1・値 2a+1。(7,7) は a 奇数・m=a・値 ≥2a であり、
   例外の新しい型となる（(3,3)=5・(5,5)=9 は奇数 a の正方形盤で線上だった）。
4. 上界: K_2D(7,7) ≤ 16（K1758 予算定理・正誤後の形）。
   K_2D(7,8) ≤ 16（単調性と K_2D(7,10)=16・K1803）。
   よって K_2D(7,7), K_2D(7,8) ∈ [14,16]。確定値は完全 B&B の完了待ち。

## 証明（下界）

各 witness の安全性は verify_witness.py（Fraction 有理数演算・外心明示・
カタログ不使用・JS 実装とコード非共有）が全 4点組を検査して
violations 0・safe true を返すことで確定する。1001 組すべてについて
共線でないことは cross 積、共円でないことは一意な外心の等距離性の
Fraction 検査で厳密に確認される。∎（有限完全列挙による機械検証）

witness の発見経路は2独立: (7,7) witness A は SA（hunt20_sa.js・出版済み）、
witness B は完全 B&B（planar_capacity_ckpt.js・本実験の新規コード・
既出版 planar_capacity.js と同じ探索意味論を交叉検証8箱で照合）。
B&B witness の安全性は発見時点（in-flight bestSet）で確定し、
探索の残り部分に依存しない。

## 範囲と限界

- 本項目は下界のみを主張。上界 16 は予算定理・単調性による既存の弱い上界。
- (7,7)・(7,8) の確定値は planar_capacity_ckpt.js の完了（全15点安全集合の
  不在証明）で決まる（実行中・checkpoint 付き・次セッション以降に継続）。
- (7,9) の下界は従来どおり 14（埋め込み (6,9)=13 と単調性、正確には
  (7,9) ≥ (7,8) ≥ 14 が本項目から従う）。a=7 列の未確定セルは m=9 のみ。
- SA の陰性結果（(7,7) k=16/15 など）は証明にならない（ヒューリスティック）。
- 標準 11×11 空盤の勝敗・closure class はすべて UNKNOWN のまま。
- check.py/build.py は本 sandbox で実行していない（repo 全体を取得していない・慣例開示）。
