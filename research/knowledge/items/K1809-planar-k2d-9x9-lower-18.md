---
id: K1809
title: 平面 K_2D(9,9) ≥ 18（奇数正方格で成長則 m+a−1 の予測 17 を反証・(7,7)=14・(7,9)=16 に続き3例目の奇数 a 例外）。k=18 SA witness 2本（seed 3・442.4s・seed 4・580.6s・相異なる集合）とも catalog-free Fraction 検査 C(18,4)=3060 組 0違反・第二ホスト独立実装でも 0違反。行・列プロファイルは K1808 予想の等号形 2t+u=a+R0=9 を両方向で飽和
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, odd-square, growth-rule-exception, sa-heuristic, lower-bound]
aliases: [k2d 9x9 lower bound 18, k2d 9x9 witness, odd square growth rule exception, k2d 9x9 equality cell witness]
relations:
- type: related
  target: K1808
  note: (9,9) は予想の帰結セル（k=18 witness が見つかれば予想の下で (9,9)=18 が確定）。witness は行プロファイル (t,u,v,R0)=(2,5,2,0)・列プロファイル (3,3,3,0) で 2t+u=9=a+R0・2t'+u'=9=m+R0' を両方向で飽和（等号セルの例証・C2 witness 集合の拡張）
- type: related
  target: K1805
  note: 奇数 a 例外の系譜: (7,7)≥14=2a（K1807 で =14 確定）に続き (9,9)≥18=2a
- type: related
  target: K1806
  note: 3例目の奇数 a 成長則反証（(7,7)=14・(7,9)=16・(9,9)≥18）。奇数正方格では (3,3)=5・(5,5)=9 は予測と一致し a≥7 で連続して破れる
- type: depends_on
  target: K1758
  note: 上界は予算定理で 21（行対和予算 3t+u ≤ 2a−3=15 の下で k を最大にするプロファイル (t,u,v,R0)=(3,6,0,0) が k=21）。値域 [18,21]
artifacts:
- path: research/experiments/planar-k2d-a9-column-20261207/output/wit_9x9_k18_s3.json
  role: data
  note: k=18 witness [4,8,9,10,12,24,26,30,35,41,45,57,61,63,65,74,78,79]（box [9,9,1]・id=x+9y）
- path: research/experiments/planar-k2d-a9-column-20261207/output/verify_9x9_k18_s3.json
  role: verifier
  note: catalog-free Fraction 検査（verify_witness.py・外心明示・JS 実装とコード非共有）。C(18,4)=3060 組・0違反・safe
- path: research/experiments/planar-k2d-a9-column-20261207/output/indep_verify_9x9_k18_s3.json
  role: verifier
  note: 第二ホスト独立検証器（indep_verify_witness.py・main 出版版を byte-exact 取得して実行）でも 3060 組 0違反。タンパーコントロール（witness 1点改変→9違反検出）正しく発火
- path: research/experiments/planar-k2d-a9-column-20261207/output/sa_9x9_k18_s3.json
  role: data
  note: SA 発見記録 witness A（hunt20_sa.js seed 3・442.4s・7,050,525 moves・best_score 0）
- path: research/experiments/planar-k2d-a9-column-20261207/output/wit_9x9_k18_s4.json
  role: data
  note: witness B [1,3,7,16,18,19,29,32,34,44,49,54,60,63,65,77,78,80]（SA seed 4・580.6s・9,415,439 moves・A と相異なる）
- path: research/experiments/planar-k2d-a9-column-20261207/output/verify_9x9_k18_s4.json
  role: verifier
  note: witness B の Fraction 検査（3060 組 0違反・safe）
- path: research/experiments/planar-k2d-a9-column-20261207/output/indep_verify_9x9_k18_s4.json
  role: verifier
  note: witness B の第二ホスト独立検査（0違反）
- path: research/experiments/planar-k2d-a9-column-20261207/output/sa_9x9_k18_s4.json
  role: data
  note: SA 発見記録 witness B（seed 4・580.6s・9,415,439 moves・best_score 0）
scope: >-
  平面格子 {0..8}×{0..8}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの下界 K_2D(9,9) ≥ 18 の確定。上界は K1758 予算定理により
  21。値域 [18,21]。K1808 予想の下で =18。
---

## 主張

1. **K_2D(9,9) ≥ 18**。witness A
   `[4,8,9,10,12,24,26,30,35,41,45,57,61,63,65,74,78,79]`
   （box [9,9,1]・id=x+9y・SA seed 3・442.4s・7,050,525 moves）・
   witness B `[1,3,7,16,18,19,29,32,34,44,49,54,60,63,65,77,78,80]`
   （SA seed 4・580.6s・9,415,439 moves・A と相異なる第二 witness）。
   両 witness とも catalog-free Fraction 検査 C(18,4)=3060 組 0違反・
   第二ホスト独立実装（main 出版 indep_verify_witness.py を byte-exact 取得）
   でも 0違反。タンパーコントロール（witness の1点を同サイズの別点に
   置換→9違反）は正しく発火し、検証器の偽陰性を排除。
2. **成長則 K_2D(a,m)=m+a−1 の予測 17 を反証**（実際 ≥18）。
   奇数 a 例外は (7,7)=14（K1805/K1807）・(7,9)=16（K1806）に続き3例目。
   奇数正方格では (3,3)=5・(5,5)=9 は予測と一致し、a=7,9 で連続して
   予測を超える（観測・一般則は主張しない）。
3. **上界 21 は K1758 予算定理**（行対和予算 3t+u ≤ 2a−3=15 の下で
   k=3t+2u+v を最大にするプロファイルは (t,u,v,R0)=(3,6,0,0)・k=21）。
   値域 **[18,21]**。**K1808 予想が真なら (9,9)=18 が確定**。
4. **witness プロファイル（K1808 等号形を両方向で飽和）**:
   行 (t,u,v,R0)=(2,5,2,0)（y1,y8 が3点・y0,y2,y3,y6,y7 が2点・
   y4,y5 が1点・空行なし）で 2t+u=9=a+R0。
   列 (t',u',v',R0')=(3,3,3,0)（x0,x3,x8 が3点・x2,x6,x7 が2点・
   x1,x4,x5 が1点）で 2t'+u'=9=m+R0'。
   witness B はこの転置型: 行 (3,3,3,0)・列 (2,5,2,0) で同じく両方向飽和。
   行対和予算は A で 3t+u=11 ≤ 15（非飽和）・列対和予算は 12 ≤ 15
   （非飽和）。予算を飽和せずに K1808 等号形だけを飽和する構造は
   (7,9) k16 witness（3t+u=10 < 11）と同型。
5. **k=19 の SA は2 seed とも陰性**（各600s・best_score 3）。
   k=18 は seed 1/2 が best_score 1 で停滞した後、seed 3・4 が連続で
   witness を発見（停滞の並走中に発見するパターンは (7,13)（K1792）・
   (8,9)（K1797）と同じ）。
   k=19 witness は K1808 を反証する（2t+u−R0=10 > a=9 を要求）。
   陰性は非存在の証明にならない（K1808 支持の弱い証拠にとどまる）。

## 方式

- SA（hunt20_sa.js・出版 pin）で探索。k=18 は seed 1（600s・best 1）・
  seed 2（600s・best 1・並走セッションとの決定的同一 seed 再実行）が
  停滞した後、seed 3（442.4s）と seed 4（580.6s）が連続で best_score 0
  に到達（相異なる2 witness）。
- 検証は verify_witness.py（Python/Fraction・外心明示・列挙器とコード非共有）
  と indep_verify_witness.py（第二ホスト・main 出版版を byte-exact 取得）
  の2実装で実施。タンパーコントロール: witness の1点置換で 9違反検出
  （rc=1）・3×3 正方形4点（共円）で 1違反検出（rc=1・既出版 control と同一）。
- 上界は K1758 出版予算定理。プロファイル表は全 (t,u,v,R0) の
  機械検査で導出（予算可能プロファイルの k 最大値 21）。

## エピステミック状態

K_2D(9,9) ≥ 18 は2実装 Fraction 検査 witness による厳密下界。
上界 21 は K1758 出版予算定理。SA はヒューリスティック（陰性は何も
証明しない・成功 witness は検査後にのみ採用）。(9,9)=18 は K1808 予想の
下での条件付き確定であり、無条件の確定値ではない。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行
（sandbox に repo 全体なし・慣例開示）。
