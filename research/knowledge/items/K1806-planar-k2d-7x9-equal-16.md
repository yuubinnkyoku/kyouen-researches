---
id: K1806
title: 平面 K_2D(7,9) = 16（確定値）。下界は k=16 SA witness（Fraction 検査 C(16,4)=1820 組 0違反）、上界は単調性 K_2D(7,9) ≤ K_2D(7,10) = 16（K1803）。成長則 K_2D(a,m)=m+a−1 の2例目の奇数 a 例外（予測15に対し 16）。a=7 列の未確定は (7,7)・(7,8) のみになる
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, exact-value, column-gap, growth-rule-exception]
aliases: [k2d 7x9 equal 16, k2d a7 gap m9, k2d 7x9 exact, growth rule exception odd a second]
relations:
- type: extends
  target: K1805
  note: K1805 が特定した a=7 列の残るギャップ m=7,8,9 のうち m=9 を確定値 16 で閉じ、(7,8) の上界を単調性で 16 に更新。a=7 列の未確定は (7,7)・(7,8)（ともに [14,16]）のみ
- type: depends_on
  target: K1803
  note: 上界の源泉 K_2D(7,10) = 16（k=17 = 3a−4 完全列挙・全116構成陰性）と単調性（埋め込み補題: a×m の安全集合はそのまま a×(m+1) の安全集合でもある）
- type: related
  target: K1804
  note: a=7 列の確定値は m=1..6 が転置で 3,6,9,10,11,13、m=9 が本項目の 16、m=10..16 が 16,17,18,19,20,20,21、m≥16 が tail 21。未確定は m=7,8 のみ
- type: related
  target: K1798
  note: (7,10) k=16 witness（全4 seed 発見）と本項目の (7,9) k=16 witness で 16 の plateau が m=9,10 に連続
artifacts:
- path: research/experiments/planar-k2d-a7-gap-20261207/README.md
  role: proof
  note: 主張3件（(7,9)=16 確定・(7,7)/(7,8) 下界14）・witness 4本・交叉検証8箱・再現コマンド・範囲と限界
- path: research/experiments/planar-k2d-a7-gap-20261207/output/wit_7x9_k16_s1.json
  role: data
  note: (7,9) k=16 witness [1,3,6,11,13,14,15,22,40,47,48,49,51,56,59,61]（SA seed 1・521,081 moves・179.9s・best_score 0）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/verify_7x9_k16_s1.json
  role: verifier
  note: witness の Fraction 検査（catalog-free・1820 組・violations 0・safe true）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/a7gap_sa_7x9_k16_s1.json
  role: data
  note: SA 生ログ seed 1（found true・best_score 0・witness 同上）
- path: research/experiments/planar-k2d-a7-gap-20261207/output/a7gap_sa_7x9_k16_s2.json
  role: data
  note: SA 生ログ seed 2（found false・best_score 1・非証明の陰性記録）
scope: >-
  平面格子 {0..6}×{0..8}（禁止=4相異点が同一円周上 or
  同一直線上）の最大安全集合サイズの確定値。
---

## 主張

1. **K_2D(7,9) = 16**。
   - 下界: k=16 witness `[1,3,6,11,13,14,15,22,40,47,48,49,51,56,59,61]`
     （id = x + 7y）。catalog-free Fraction 検査で C(16,4)=1820 組すべて
     非共円・非共線・violations 0。
   - 上界: 単調性（埋め込み補題）より K_2D(7,9) ≤ K_2D(7,10) = 16（K1803）。
2. 帰結として**成長則 K_2D(a,m)=m+a−1 は (7,9) でも反証**される
   （予測 15 < 実際 16）。K1805 の (7,7)（予測 13 に対し ≥14）に続き
   2例目の奇数 a 例外で、a=7 では m=7,9 の両方で予測を上回る。
3. a=7 列の未確定セルは (7,7)・(7,8) のみ（ともに [14,16]・完全 B&B 実行中）。
   (7,8) の上界は本項目から K_2D(7,8) ≤ K_2D(7,9) = 16 と書き直される。

## 証明

下界: witness の安全性は verify_witness.py（Fraction 有理数演算・外心明示・
カタログ不使用・JS 実装とコード非共有）が全 4点組 1820 個を検査して
violations 0・safe true を返すことで確定する。各組について共線でないことは
cross 積、共円でないことは一意な外心の等距離性の Fraction 検査で厳密に
確認される。∎（有限完全列挙による機械検証）

上界: 埋め込み補題（a×m の k 点安全集合は座標を変えずに a×(m+1) 格子の
部分集合であり、禁止4点組の幾何は不変。よって K_2D(a,m) ≤ K_2D(a,m+1)）と
K_2D(7,10) = 16（K1803・k=17 = 3a−4 完全列挙 116構成全陰性・
14,102,243,640 nodes）より K_2D(7,9) ≤ 16。∎

両者の一致により K_2D(7,9) = 16。∎

witness の発見は SA（hunt20_sa.js・出版済み pin 7452dfa3…）による
（seed 1・521,081 moves・179.9s）。seed 2 は best_score 1 で陰性だったが、
陽性 witness の安全性は Fraction 検査で独立に確定するため
SA の陰性・ヒューリスティック性は主張に影響しない。

## 範囲と限界

- 主張は (7,9) の確定値のみ。(7,7)・(7,8) は引き続き下界 14 のみ
  （K1805・確定値は完全 B&B の完了待ち）。
- SA の陰性結果（seed 2 など）は証明にならない（ヒューリスティック）。
- 成長則 m+a−1 の例外の一般則（「a 奇数かつ m ≥ a では +1」など）は
  本項目では主張しない。(7,5)=11・(7,3)=9 は予測と一致する観測のみ。
- 標準 11×11 空盤の勝敗・closure class はすべて UNKNOWN のまま。
- check.py/build.py は本 sandbox で実行していない（repo 全体を取得していない・慣例開示）。
