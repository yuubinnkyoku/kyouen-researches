---
id: K1798
title: 平面 K_2D(7,10) ≥ 16（a=7 列 m=10 の最初の確定下界・k=16 = 3a−5 型）。k=16 SA witness は 4 seed すべてが発見（best_score 0・最速 12.7s）。代表 witness の catalog-free Fraction 検査 C(16,4)=1820 組 0違反。上界は K1758 予算定理 min(21, 21)=21 で値域 [16,21]。埋め込み可能な全出版 witness 基底（(6,7) k13・(6,8) k13・(6,9) k14・(6,10) k15）からの構成的延長は all/new 両モードで完全陰性
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, sa-heuristic, lower-bound]
aliases: [k2d 7x10 lower bound 16, k2d 7x10 witness, a7 column m10, k2d 3a-5 type, sa all-seeds-found first case, k2d 10x7 transpose, k2d 8x10 embedding]
relations:
- type: extends
  target: K1791
  note: 旧下界は (6,10)=15（K1791）の 7×10 埋め込みによる 15。本 witness は +1 の更新
- type: depends_on
  target: K1758
  note: 上界 K_2D(7,10) ≤ min(3a, m+2a−3) = min(21, 21) = 21（予算定理）
- type: related
  target: K1796
  note: a=7 列 m=11..16 完結（17,18,19,20,20,21）の小 m 側隣接セル。k=17 (=3a−4) 完全列挙（t710・pack_enum6）で =16 か ≥17 かが決定する
- type: related
  target: K1797
  note: 同日出版の (8,9) ≥ 17 と対称的な小 m 側下界項目。(8,9) は seed 1/3 停滞中に seed 2 が発見したのに対し、本項は全 seed が発見（初事例）
- type: related
  target: K1803
  note: k=17 (=3a−4) 完全列挙 116ラン（4P 20 + 2P1S 60 + S2 12 + PE 24・全 found:false・合計 14,102,243,640 nodes・pack_enum6）により上界 ≤16 が確定し、本項目の下界 16 と合わせて K_2D(7,10)=16 が確定（K1803・値域 [16,21] は閉じた）。本項目の witness はタイトだった
artifacts:
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_7x10_k16_s1.json
  role: data
  note: (7,10) k=16 SA seed 1 found:true（33.4s・891,027 moves・best_score 0）。witness [2,5,6,12,14,16,21,27,31,39,50,56,57,60,67,69]
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_7x10_k16_s2.json
  role: data
  note: seed 2 found:true（12.7s・396,301 moves）。witness [1,2,9,18,27,28,30,32,40,46,48,49,59,61,66,69]
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_7x10_k16_s3.json
  role: data
  note: seed 3 found:true（14.5s・349,996 moves）。witness [0,1,8,11,20,21,24,28,34,38,47,54,58,61,62,65]
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_7x10_k16_s4.json
  role: data
  note: seed 4 found:true（107.4s・1,363,329 moves）。witness [4,6,7,10,11,18,29,37,48,54,59,61,62,63,64,68]
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_7x10_k16_s1.json
  role: data
  note: 代表 witness [2,5,6,12,14,16,21,27,31,39,50,56,57,60,67,69]（box [7,10,1]・id=x+7y）。列点数は x0,x4,x6 が3点・x1,x2,x5 が2点・x3 が1点（不足和 5 = 3a−k・分割 {1,1,1,2}）。行点数は y0,y8 が3点・y6 が空（行帽 ≤3）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_7x10_k16_s1.json
  role: data
  note: 代表 witness の catalog-free Fraction 検査（verify_witness.py・外心明示・列挙器とコード非共有）。C(16,4)=1820 組・0違反・safe:true。s2/s3/s4 も同一検査で全て safe（verify_7x10_k16_s2/s3/s4.json 同梱）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_7x10_k16_s2.json
  role: data
  note: seed 2 witness の Fraction 検査 1820 組 0違反 safe:true
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_7x10_k16_s3.json
  role: data
  note: seed 3 witness の Fraction 検査 1820 組 0違反 safe:true
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_7x10_k16_s4.json
  role: data
  note: seed 4 witness の Fraction 検査 1820 組 0違反 safe:true
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_7x10_k16_all.json
  role: data
  note: 構成的延長探索（all モード・追加点は盤面全体の空セル）: 7×10 に埋め込み可能な全出版 witness 基底 (6,7) k13（need 3・59 nodes）・(6,8) k13（need 3・56 nodes・K1786 witness）・(6,9) k14（need 2・55 nodes）・(6,10) k15（need 1・55 nodes・K1791 witness）のいずれも found:false・budget 中断なし
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_7x10_k16_new.json
  role: data
  note: 同・new モード（追加点は基底箱外セルのみ）も全基底 found:false・budget 中断なし。基底追加は extend_k23.js の BASES に3行追加した検証用コピーで実行（検索コア不改変）
scope: >-
  平面格子 {0..6}×{0..9}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの下界 K_2D(7,10) ≥ 16 の確定。上界は K1758 予算定理により
  21。値域 [16,21]。
---

## 主張

1. **K_2D(7,10) ≥ 16**（a=7 列 m=10 の最初の確定下界）。代表 witness
   `[2,5,6,12,14,16,21,27,31,39,50,56,57,60,67,69]`
   （box [7,10,1]・id=x+7y・SA seed 1・33.4s・891,027 moves）。
   catalog-free Fraction 検査 C(16,4)=1820 組 0違反。
   旧下界は (6,10)=15（K1791）の 7×10 埋め込みによる 15。
2. **4 seed すべてが witness を発見**（seed 1: 33.4s・seed 2: 12.7s・
   seed 3: 14.5s・seed 4: 107.4s・全 best_score 0）。SA 停滞事例
   （(7,13)・(8,14)・(8,9)・(7,14) k=20）とは逆の、
   **全 seed が発見した最初の事例**。各 witness は独立に Fraction 検査で
   safe を確認（verify_7x10_k16_s1..s4.json）。witness の多さは
   線形域予測 K=m+6=16 との整合（=16 の傍証）だが、証拠としては扱わない。
3. **上界 21 は K1758 予算定理**: min(3a, m+2a−3) = min(21, 21) = 21。
   値域 [16,21]。
4. **witness 構造**: 列点数は seed 1 で x0,x4,x6 が 3点、x1,x2,x5 が 2点、
   x3 が 1点（列不足和 5 = 3a−k・k=16 = 3a−5 型・分割 {1,1,1,2}）。
   4 witness すべてが分割 {1,1,1,2}（1点列 1本・2点列 3本・3点列 3本）。
   行点数は行帽 ≤3・seed 1 と seed 4 は空行を 1 つ含む
   （空行を含む witness の存在は行構造強制の緩さを示す）。
5. **構成的延長は陰性**: 7×10 に埋め込み可能な出版 witness 基底は
   (6,7) k13（need 3）・(6,8) k13（need 3・K1786）・(6,9) k14（need 2・
   K1793）・(6,10) k15（need 1・K1791）の 4 つのみで、all・new 両モード
   のいずれでも 16 点安全集合は構成できない（budget 中断なし・完全）。
   他の全出版 witness（幅 >7 または高さ >10）は 7×10 に埋め込み不能。
   witness は既知構造の延長でない新構造。
6. **次の課題**: k=17 (=3a−4) の完全列挙（列不足和 4・pack_enum6・
   交叉検証済み）で K_2D(7,10) = 16 か ≥ 17 かが決定する。
   =16 なら a=7 の線形域 K=m+6 は m=10 まで延伸（m=10..14 の5連続）。
7. **転置・埋め込みの系（追記）**: 禁止条件は座標転置で不変なので
   **K_2D(10,7) ≥ 16**（a=10 列最初の確定値）も従う。また 7×10 は
   8×10 に埋め込み可能なので **K_2D(8,10) ≥ 16** も従う
   （旧下界は (6,10)=15 の埋め込みによる 15）。いずれも主張1の
   witness の自明な系であり、独立の計算は不要。

## 方式

- 下界 witness は hunt20_sa.js（K1790 出版コード・xorshift seed 指定）で
  発見し、verify_witness.py（Python/Fraction・外心明示・列挙器とコード非共有）
  で検査。catalog は 7×10（sha256 pin 41b8c8f0…・18,121 quads・
  gen_catalog --verify PASS・DET=0 健全性+完全性双方向）。
- 構成的延長探索は extend_k23.js（catalog-free 直接 det 検査・
  K1794 addendum と同一コード・検証 5 ゲート PASS 済み）。
  (6,8) k13 基底は K1786 出版 witness（k2d_6x8.json・162,832,604 nodes
  完全 B&B の witness）を wit_6x8_k13.json として抽出し、
  (6,10) k15 基底は K1791 出版 witness（sa_6x10_k15_s1.json）を
  wit_6x10_k15_s1.json として抽出。両者とも抽出後に
  verify_witness.py で再検査し 0違反を確認してから基底に使用。

## エピステミック状態

K_2D(7,10) ≥ 16 は Fraction 検査 witness による厳密下界。上界 21 は
K1758 出版予算定理。SA はヒューリスティック（失敗は何も証明しない・
成功 witness は Fraction 検査で昇格後にのみ採用）。k=17 (=3a−4) の
完全列挙は未実施（本項目の主張には未使用・t710 レーンとして次の課題）。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費。check.py/build.py
未実行（sandbox に repo 全体なし・慣例開示）。
