---
id: K1797
title: 平面 K_2D(8,9) ≥ 17（a=8 列小 m 側最初の確定下界・転置で K_2D(9,8) ≥ 17）。k=17 SA witness（seed 2・183.2s・3,070,162 moves）の catalog-free Fraction 検査 C(17,4)=2380 組 0違反。上界は K1758 予算定理 min(24, 22)=22 で値域 [17,22]。埋め込み可能な全出版 witness 基底からの構成的延長は陰性
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, sa-heuristic, lower-bound]
aliases: [k2d 8x9 lower bound 17, k2d 8x9 witness, k2d 9x8 lower bound transpose, a8 column small m, sa plateau 4th case]
relations:
- type: extends
  target: K1794
  note: a=8 列の値域調査を小 m 側（m=9）に拡張。K1794 は m=14 側の最初の確定値（≥21）。転置対称により a=9 列 m=8 の最初の値でもある
- type: depends_on
  target: K1758
  note: 上界 K_2D(8,9) ≤ min(3a, m+2a−3) = min(24, 22) = 22（予算定理）
- type: related
  target: K1791
  note: SA 停滞の非情報性の 4 事例目。(8,9) k=17 は seed 1/3 が best_score 1 で停滞する間に seed 2 が witness を発見
- type: related
  target: K1793
  note: 旧下界は (6,9)=14（K1793）の 8×9 埋め込みによる 14。本 witness は +3 の更新
artifacts:
- type: related
  target: K1811
  note: K1811 が k=18=3a−6 完全列挙（pack_enum8・758 設定すべて陰性）で上界 17 を確立。本項目の下界 17 と一致し K_2D(8,9)=17 が確定値に閉じた
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x9_k17_s2.json
  role: data
  note: (8,9) k=17 SA seed 2 found:true・witness 発見（183.2s・3,070,162 moves・best_score 0）→ K_2D(8,9) ≥ 17
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x9_k17_s1.json
  role: data
  note: (8,9) k=17 SA seed 1 found:false・best_score 1（240s・4,242,943 moves）。seed 3（best 1・3,955,392 moves）も同梱
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_8x9_k17_s2.json
  role: data
  note: k=17 witness [1,2,6,12,14,17,19,31,38,40,48,50,60,61,63,64,69]（box [8,9,1]・id=x+8y）。列点数は x0,x6 が3点・x1,x2,x4,x5,x7 が2点・x3 が1点（不足和 7 = 3a−k・分割 {1,1,1,1,1,2}）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_8x9_k17_s2.json
  role: data
  note: witness の catalog-free Fraction 検査（verify_witness.py・外心明示・列挙器とコード非共有）。C(17,4)=2380 組・0違反・safe:true
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_8x9_k17_6x7base_all.json
  role: data
  note: 構成的延長探索: 8×9 に埋め込み可能な全出版 witness 基底（(6,7) k13・need 4 と (6,9) k14・need 3）を all・new 両モードで完全排除（budget 中断なし）。6x7 基底は BASES を1行追加した検証用コピーで実行（検索コア不改変・ext_8x9_k17_6x7base.json が new モード・ext_8x9_k17_all.json が原本スクリプトの all モード）
scope: >-
  平面格子 {0..7}×{0..8}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの下界 K_2D(8,9) ≥ 17 の確定。上界は K1758 予算定理により
  22。値域 [17,22]。転置対称性（禁止条件は (x,y)→(y,x) で不変）により
  K_2D(9,8) ≥ 17 も従う。
---

## 主張

1. **K_2D(8,9) ≥ 17**（a=8 列小 m 側最初の確定下界）。witness
   `[1,2,6,12,14,17,19,31,38,40,48,50,60,61,63,64,69]`
   （box [8,9,1]・id=x+8y・SA seed 2・183.2s・3,070,162 moves）。
   catalog-free Fraction 検査 C(17,4)=2380 組 0違反。
   旧下界は (6,9)=14（K1793）の 8×9 への埋め込みによる 14。
2. **上界 22 は K1758 予算定理**: min(3a, m+2a−3) = min(24, 22) = 22。
   値域 [17,22]。
3. **witness 構造**: 列点数は x0,x6 が 3点、x1,x2,x4,x5,x7 が 2点、
   x3 が 1点（列不足和 7 = 3a−k・k=3a−7 型・分割 {1,1,1,1,1,2}）。
   行点数は y0,y7 が 3点、y1,y2,y6,y8 が 2点、y3,y4,y5 が 1点
   （行帽 ≤3・空行なし）。
4. **構成的延長は陰性**: 8×9 に埋め込み可能な出版 witness 基底は
   (6,7) k13（need 4）と (6,9) k14（need 3）のみで、all・new 両モード
   （追加点は盤面全体の空セル / 基底箱外セル）のいずれでも
   17 点安全集合は構成できない（budget 中断なし・完全）。
   他の全出版 witness（幅 >8 または高さ >9）は 8×9 に埋め込み不能。
   witness は既知構造の延長でない新構造。
5. **SA 停滞の非情報性・4事例目**: seed 1（240s・4,242,943 moves）と
   seed 3（240s・3,955,392 moves）は best_score 1 で停滞し、その間に
   seed 2 が 183.2s で witness を発見。(7,13)（K1792）・(8,14)（K1794）と
   同じ「停滞の並走中に発見」パターン。
6. **k=18 の SA は3 seed すべて陰性**（各240s・best_score 3/3/3）:
   K_2D(8,9) ≥ 18 かどうかは SA では決着せず、k=18 (=3a−6) の
   完全列挙（不足和 6・列挙器未構築）が今後の課題。
   SA の陰性は非存在の証拠にならない（主張1の下界に影響しない）。

## 方式

- 下界 witness は hunt20_sa.js（K1790 出版コード・xorshift seed 指定）で
  発見し、verify_witness.py（Python/Fraction・外心明示・列挙器とコード非共有）
  で検査。catalog は 8×9（sha256 pin da18397e…・20,512 quads・
  gen_catalog --verify PASS・DET=0 健全性+完全性双方向）。
- 構成的延長探索は extend_k23.js（catalog-free 直接 det 検査・
  K1794 addendum と同一コード・検証 5 ゲート PASS 済み）。
- 転置対称性: 禁止条件（共円 or 共線）は座標転置で不変なので
  K_2D(a,m) = K_2D(m,a)。よって K_2D(9,8) ≥ 17。

## エピステミック状態

K_2D(8,9) ≥ 17 は Fraction 検査 witness による厳密下界。上界 22 は
K1758 出版予算定理。SA はヒューリスティック（失敗は何も証明しない・
成功 witness は Fraction 検査で昇格後にのみ採用）。k=18 (=3a−6) の
完全列挙は不足和 6 で未構築（本項目の主張には未使用）。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費。check.py/build.py
未実行（sandbox に repo 全体なし・慣例開示）。
