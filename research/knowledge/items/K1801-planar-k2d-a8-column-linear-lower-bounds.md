---
id: K1801
title: 平面 K_2D(8,12) ≥ 19・K_2D(8,13) ≥ 20（a=8 列線形域 K=m+7 の m=12・13 到達）。(8,12) は k=19 SA witness（seed 2・C(19,4)=3876 組 0違反）・(8,13) は出版 witness (7,13) k19（K1792）+1点の構成的延長（C(20,4)=4845 組 0違反・7 nodes 完全）。旧下界は各行埋め込みによる 18・19。上界は K1758 予算定理でともに 24。これにより a=8 列の線形域 K=m+7 は m=10..14 の5連続で witness が揃う。陰性データ（非証明）: (8,15) k=22・(8,16) k=23 は SA・構成的延長とも全陰性、(8,10) k=18・(8,13) k=20 は SA 陰性
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, sa-heuristic, lower-bound, constructive-extension]
aliases: [k2d 8x12 lower bound 19, k2d 8x13 lower bound 20, a8 column linear regime m+7, k2d a8 five consecutive linear witnesses, k2d 8x13 extension witness, k2d sa negative witness exists precedent]
relations:
- type: extends
  target: K1796
  note: 旧下界 (8,12) ≥ 18 は (7,12)=18（K1796）の 8×12 行埋め込みによる 18。本項目は +1 の更新で線形予測 K=m+7=19 に到達
- type: extends
  target: K1792
  note: 旧下界 (8,13) ≥ 19 は (7,13)=19（K1792）の 8×13 行埋め込みによる 19。本項目は +1 の更新で線形予測 K=m+7=20 に到達。構成的延長の基底 (7,13) k19 witness も K1792 出版
- type: depends_on
  target: K1758
  note: 上界は予算定理 min(3a, m+2a−3)。(8,12) ≤ min(24, 25) = 24・(8,13) ≤ min(24, 26) = 24
- type: related
  target: K1794
  note: (8,14) ≥ 21（線形域 m=14 側・k=21 = 3a−3 型）。本項目との間で a=8 列 m=10..14 の線形値 m+7 が5連続で witness 済み
- type: related
  target: K1799
  note: (8,11) ≥ 18（線形域 m=11・並走セッション出版）。本セッションは第三独立 witness（SA seed 1・3060 組 0違反）を cross-check として同梱（sa_8x11_k18_s1_cross.json）
- type: related
  target: K1797
  note: (8,9) ≥ 17（m=9 は m+7=16 を超過）と (8,10) ≥ 17（列単調性・4 SA witness）。m=10 が線形域の下端 witness
- type: related
  target: K1800
  note: 並走セッション同日出版の a=9 列 m=13 開拓（K_2D(9,13) ≥ 21・線形予測 K=m+a−1）。彼らの第二ホスト独立検証（別実装 indep_verify_witness.py）が本項目の (8,12) witness wit_8x12_k19_s2 も safe と再確認（shv_indep/wit_8x12_k19_s2.indep.json）
artifacts:
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_8x12_k19_s2.json
  role: data
  note: (8,12) k=19 witness [1,9,11,15,22,23,24,33,36,45,53,55,66,72,74,82,85,88,94]（box [8,12,1]・id=x+8y・SA seed 2・205.5s・2,068,660 moves・best_score 0）。列点数は x0,x1,x2,x5,x7 が3点・x6 が2点・x3,x4 が1点（不足和 5 = 3a−k・k=19 = 3a−5 型・分割 {1,1,1,2}）。行点数は y1 が3点・y7 が空行（行帽 ≤3）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_8x12_k19_s2.json
  role: data
  note: (8,12) witness の catalog-free Fraction 検査（verify_witness.py・外心明示・列挙器とコード非共有）。C(19,4)=3876 組・0違反・safe:true
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x12_k19_s1.json
  role: data
  note: seed 1 found:false・best_score 1（240s・2,616,998 moves）。seed 2 が停滞中に発見（停滞の非情報性・6事例目の同型）
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x12_k19_s2.json
  role: data
  note: seed 2 found:true（205.5s・2,068,660 moves・best_score 0・witness 採用）
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_8x13_k20_ext.json
  role: data
  note: (8,13) k=20 witness [0,2,6,13,14,17,18,26,33,53,55,61,67,80,84,91,92,94,97,100]（(7,13) k19 出版 witness wit_7x13_k19_s4（K1792）の原点角落とし埋め込み +1点・new モード・7 nodes 完全）。列点数は x1,x2,x4,x5,x6 が3点・x0,x3 が2点・x7 が1点（不足和 4 = 3a−k・k=20 = 3a−4 型・分割 {1,1,2,2}）。行点数は y0,y11 が3点・y5,y9 が空行 2つ（行帽 ≤3）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_8x13_k20_ext.json
  role: data
  note: (8,13) witness の Fraction 検査 C(20,4)=4845 組・0違反・safe:true
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_8x13_k20_new.json
  role: data
  note: 構成的延長探索（new モード）: 8×13 に埋め込み可能な全出版 witness 基底 16 種のうち (7,13) k19（need 1・7 nodes）のみが found。(8,12) k19（need 1・8 nodes）・(8,11) k18（need 2・15 nodes）・(8,9)/(8,10) k17（need 3）・(6,13) k18（need 2）・(6,9) k14（need 6）ほかすべて陰性・budget 中断なし
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x13_k20_s1.json
  role: data
  note: (8,13) k=20 SA seed 1 found:false・best_score 1（240s・2,032,696 moves）。seed 2 も陰性。witness は構成的延長で発見（SA 陰性+witness 存在の前例 (7,14) k=20 と同型・SA の陰性は何も証明しない）
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x13_k20_s2.json
  role: data
  note: seed 2 found:false・best_score 1（240s・2,075,238 moves）
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x15_k22_s1.json
  role: data
  note: (8,15) k=22 陰性データ（非証明）。seed 1 found:false・best_score 2。s2 best 1・s3 best 3 も陰性（sa_8x15_k22_s2/s3.json）
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x15_k22_s2.json
  role: data
  note: (8,15) k=22 seed 2 found:false・best_score 1
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x15_k22_s3.json
  role: data
  note: (8,15) k=22 seed 3 found:false・best_score 3
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_8x15_k22_new2.json
  role: data
  note: (8,15) k=22 構成的延長（new モード・更新基底 24 種）全陰性・budget 中断なし。all モード（ext_8x15_k22_all2.json・24 種）も全陰性
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_8x15_k22_all2.json
  role: data
  note: (8,15) k=22 構成的延長 all モード・全 24 基底 found:false・budget 中断なし
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x16_k23_s1.json
  role: data
  note: (8,16) k=23 陰性データ（非証明）。seed 1 found:false・best_score 2。s2 も best 2 で陰性（sa_8x16_k23_s2.json）
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x16_k23_s2.json
  role: data
  note: (8,16) k=23 seed 2 found:false・best_score 2
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_8x16_k23_new2.json
  role: data
  note: (8,16) k=23 構成的延長（new モード・更新基底 25 種）全陰性・budget 中断なし。all モード（ext_8x16_k23_all2.json・25 種）も全陰性
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_8x16_k23_all2.json
  role: data
  note: (8,16) k=23 構成的延長 all モード・全 25 基底 found:false・budget 中断なし
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x10_k18_s1.json
  role: data
  note: (8,10) k=18 陰性データ（非証明）。seed 1 found:false・best_score 1（240s）。s2 も best 1 で陰性（sa_8x10_k18_s2.json）。K_2D(8,10) = 17 か ≥ 18 かは k=18 (=3a−6) 完全列挙（不足和 6・列挙器未構築）待ち
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x10_k18_s2.json
  role: data
  note: (8,10) k=18 seed 2 found:false・best_score 1
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_8x11_k18_s1_cross.json
  role: data
  note: (8,11) k=18 第三独立 witness [0,2,5,10,22,26,28,38,39,41,49,59,69,70,72,75,83,87]（本セッション SA seed 1・K1799 並走セッションの二重構成とは独立）。K1799 への cross-check データ（主張は K1799 側に帰属）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_8x11_k18_s1_cross.json
  role: data
  note: 第三 witness の Fraction 検査 3060 組 0違反 safe:true
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x11_k18_s1_cross.json
  role: data
  note: 本セッションの (8,11) k=18 SA seed 1 実行記録（found:true・best_score 0）。並走セッションの陰性 sa_8x11_k18_s1.json との衝突を避けるため _cross 接尾辞で同梱
- path: research/experiments/planar-k2d-column-exact-20261207/scripts/extend_k23_a8small.js
  role: code
  note: extend_k23.js の BASES に本日の 8 witness（(8,10) k17 ×4・(8,9) k17・(8,11) k18・(8,12) k19・(8,13) k20 ext）を追加した検証用コピー（検索コア不改変）
scope: >-
  平面格子 {0..7}×{0..11} と {0..7}×{0..12}（禁止=4相異点が同一円周上 or
  同一直線上）の最大安全集合サイズの下界 K_2D(8,12) ≥ 19 と K_2D(8,13) ≥ 20 の
  確定。上界は K1758 予算定理によりともに 24。値域 [19,24] と [20,24]。
  線形予測 K=m+7 にそれぞれ一致。
---

## 主張

1. **K_2D(8,12) ≥ 19**（a=8 列 m=12・線形予測 K=m+7=19 達成）。
   witness `[1,9,11,15,22,23,24,33,36,45,53,55,66,72,74,82,85,88,94]`
   （box [8,12,1]・id=x+8y・SA seed 2・205.5s・2,068,660 moves）。
   catalog-free Fraction 検査 C(19,4)=3876 組 0違反。
   旧下界は (7,12)=18（K1796）の行埋め込みによる 18。
2. **K_2D(8,13) ≥ 20**（a=8 列 m=13・線形予測 K=m+7=20 達成）。
   witness `[0,2,6,13,14,17,18,26,33,53,55,61,67,80,84,91,92,94,97,100]`
   （出版 witness (7,13) k19（wit_7x13_k19_s4・K1792）の原点角落とし埋め込み
   +1点・new モード・7 nodes 完全探索で発見）。
   Fraction 検査 C(20,4)=4845 組 0違反。
   旧下界は (7,13)=19（K1792）の行埋め込みによる 19。
3. **上界はともに 24（K1758 予算定理）**: (8,12) ≤ min(24, 25) = 24・
   (8,13) ≤ min(24, 26) = 24。値域 [19,24]・[20,24]。
4. **witness 構造**: (8,12) は列不足和 5 = 3a−k（k=19 = 3a−5 型・
   分割 {1,1,1,2}・1点列 2本・2点列 1本・3点列 5本）で (7,10) k16 と
   同型。行帽 ≤3・y7 が空行。(8,13) は列不足和 4 = 3a−k
   （k=20 = 3a−4 型・分割 {1,1,2,2}）で (8,11) k18 と同型。
   行帽 ≤3・y5・y9 に空行 2つ（空行 2つを含む witness の最初の事例）。
5. **a=8 列の線形域 K=m+7 は m=10..14 の5連続で witness が揃う**:
   m=10: 17（K1797 列単調性 + 4 SA witness・K1798 addendum 更新）、
   m=11: 18（K1799・二重独立構成）、m=12: 19（本項目）、
   m=13: 20（本項目）、m=14: 21（K1794）。
   m=9 は 17 > m+7=16 の超過（K1797）。観測であり定理ではない
   （各値は上界付きの値域で、線形域の延伸は m=15,16 では未達:
   陰性データのみ）。
6. **(8,13) k=20 構成的延長の完全な地図**: 埋め込み可能な全出版基底
   16 種のうち 20 点に到達するのは (7,13) k19（need 1・7 nodes）のみ。
   need 1 の (8,12) k19 は 8 nodes で陰性、(8,11) k18（need 2）・
   (8,9)/(8,10) k17（need 3）・(6,13) k18（need 2）・(6,9) k14
   （need 6）ほかすべて陰性（budget 中断なし）。
7. **陰性データ（非証明・記録のみ）**: (8,15) k=22 は SA 3 seed
   （best 2/1/3）と更新基底 24 種 × all/new 両モードの構成的延長が
   すべて陰性。(8,16) k=23 は SA 2 seed（best 2/2）と 25 種 × 両モードが
   すべて陰性。(8,10) k=18 は SA 2 seed（best 1/1）陰性。
   (8,13) k=20 は SA 2 seed が陰性だったが構成的延長が witness を発見
   （(7,14) k=20 と同型の「SA 陰性 + witness 存在」前例・SA の陰性は
   何も証明しないことの実例）。
8. **(8,11) k=18 第三独立 witness（cross-check・主張は K1799 側）**:
   本セッションの SA seed 1 が witness
   `[0,2,5,10,22,26,28,38,39,41,49,59,69,70,72,75,83,87]`
   を発見（3060 組 0違反）。K1799 の二重構成（SA seed 2・(6,11)+2点）と
   独立の第三の構成で、K1799 の確かさの追加傍証。並走セッションの
   出版済み陰性ファイル sa_8x11_k18_s1.json との衝突を避けるため
   _cross 接尾辞で同梱。

## 方式

- 下界 witness は hunt20_sa.js（K1790 出版コード・xorshift seed 指定）で
  発見し、verify_witness.py（Python/Fraction・外心明示・列挙器とコード非共有）
  で検査。catalog は 8×12（sha256 pin 03b0f870…・46,110 quads）と
  8×13（sha256 pin ac3dd480…・57,506 quads・gen_catalog --verify PASS・
  DET=0 健全性+完全性双方向）。陰性データ用に 8×15
  （7b0e275b…・85,204 quads）・8×16（59c7bd8c…・101,800 quads）も
  生成・--verify PASS。8×11 は 62c18a02…・36,240 quads
  （K1799 errata 修正後の正 pin・本セッションの再生成で一致確認）。
- 構成的延長探索は extend_k23_a8small.js: extend_k23.js
  （catalog-free 直接 det 検査・K1794 addendum と同一コード・検証 5 ゲート
  PASS 済み）の BASES に本日の 8 witness を追加した検証用コピー
  （検索コア不改変）。全 witness は抽出後に verify_witness.py 再検査済み。

## エピステミック状態

K_2D(8,12) ≥ 19 と K_2D(8,13) ≥ 20 は Fraction 検査 witness による厳密下界。
上界 24 は K1758 出版予算定理。(8,12) witness は並走セッションの第二ホスト
独立検証（別実装・K1800 の shv_indep 一式）でも safe を確認済み。SA はヒューリスティック（失敗は何も証明
しない・成功 witness は Fraction 検査で昇格後にのみ採用）。構成的延長の
陰性は「出版 witness を部分集合として含む k 点安全集合は存在しない」
という構成族の完全排除であり、一般の非存在証明ではない。
(8,12) k=20・(8,13) k=21 の完全列挙は未実施（本項目の主張には未使用）。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費。check.py/build.py
未実行（sandbox に repo 全体なし・慣例開示）。
