---
id: K1799
title: 平面 K_2D(8,11) ≥ 18（a=8 列 m=11・線形予測 K=m+7=18 達成）。二重独立構成: (1) k=18 SA witness（seed 2・3060 組 0違反）・(2) 出版 witness (6,11) k16（K1791）+2点の構成的延長（3060 組 0違反）。上界は K1758 予算定理 min(24, 24)=24 で値域 [18,24]。他の全埋め込み可能基底からの構成的延長は陰性
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, sa-heuristic, lower-bound, constructive-extension]
aliases: [k2d 8x11 lower bound 18, k2d 8x11 witness, a8 column m11, k2d linear regime m+7, dual construction sa and extension]
relations:
- type: extends
  target: K1797
  note: a=8 列小 m 側の値域調査を m=11 に拡張。旧下界は (8,9) ≥ 17（K1797）の 8×11 埋め込みによる 17。本項目は +1 の更新で線形予測 K=m+7=18 に到達
- type: related
  target: K1791
  note: 構成的延長の基底 (6,11) k16 witness（K1791 出版）が 2点追加で 18 点安全集合に成長（all/new 両モードで発見・二重構成の系統2）
- type: depends_on
  target: K1758
  note: 上界 K_2D(8,11) ≤ min(3a, m+2a−3) = min(24, 24) = 24（予算定理）
- type: related
  target: K1798
  note: 同日出版の a=7 列小 m 側項目と対。a=8 列は m=9 で 17 > m+7=16 の超過（K1797）、m=11 で 18 = m+7 が線形域（本項目）
artifacts:
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x11_k18_s2.json
  role: data
  note: (8,11) k=18 SA seed 2 found:true・witness 発見（best_score 0）。witness [6,7,10,14,16,18,38,40,49,57,59,68,69,71,72,73,77,87]（二重構成の系統1・新構造）
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_8x11_k18_s2.json
  role: data
  note: 系統1 witness（box [8,11,1]・id=x+8y）。列点数は x0,x1,x6,x7 が3点・x2,x5 が2点・x3,x4 が1点（不足和 6 = 3a−k・k=18 = 3a−6 型・分割 {1,1,2,2}）。行点数は y8,y9 が3点・y3 が空行
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_8x11_k18_s2.json
  role: data
  note: 系統1の catalog-free Fraction 検査（verify_witness.py・外心明示・列挙器とコード非共有）。C(18,4)=3060 組・0違反・safe:true
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_8x11_k18_ext.json
  role: data
  note: 系統2 witness [1,5,7,13,16,18,19,29,34,40,50,60,62,68,72,73,83,84]（(6,11) k16 出版 witness の原点角落とし埋め込み + 2点・new モードで発見）。列点数は x0,x2,x4,x5 が3点・x1,x3 が2点・x6,x7 が1点（分割 {1,1,2,2}）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_8x11_k18_ext.json
  role: data
  note: 系統2の Fraction 検査 3060 組 0違反 safe:true。系統1（SA）と系統2（構成的延長）は独立
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_8x11_k18_all.json
  role: data
  note: 構成的延長探索（all モード）: 8×11 に埋め込み可能な全出版 witness 基底のうち (6,11) k16（need 2・found）のみが 18 点に到達。他は (8,9) k17・(7,11) k17（need 1・71 nodes）・(7,10) k16（need 2）・(6,10) k15（need 3）・(6,9) k14（need 4）・(6,8) k13（need 5）・(6,7) k13 すべて陰性・budget 中断なし
- path: research/experiments/planar-k2d-column-exact-20261207/output/ext_8x11_k18_new.json
  role: data
  note: 同・new モード（追加点は基底箱外セルのみ）も (6,11) 基底のみ found。基底追加は extend_k23.js の BASES に4行追加した検証用コピーで実行（検索コア不改変）
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x11_k18_s1.json
  role: data
  note: seed 1 found:false・best_score 1（240s・1,707,664 moves）。seed 2 が停滞中に発見（停滞の非情報性 5事例目の同型）。s3/s4 も同梱
scope: >-
  平面格子 {0..7}×{0..10}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの下界 K_2D(8,11) ≥ 18 の確定。上界は K1758 予算定理により
  24。値域 [18,24]。線形予測 K=m+7=18 に一致。
---

## 主張

1. **K_2D(8,11) ≥ 18**（a=8 列 m=11・線形予測 K=m+7=18 達成）。
   **二重独立構成**:
   - 系統1（SA・新構造）: witness
     `[6,7,10,14,16,18,38,40,49,57,59,68,69,71,72,73,77,87]`
     （box [8,11,1]・id=x+8y・SA seed 2）。Fraction 検査 3060 組 0違反。
   - 系統2（構成的延長）: 出版 witness (6,11) k16（K1791）を原点角落としに
     埋め込み + 2点追加の witness
     `[1,5,7,13,16,18,19,29,34,40,50,60,62,68,72,73,83,84]`。
     new モード（追加2点は基底箱外）で発見。Fraction 検査 3060 組 0違反。
   旧下界は (8,9) ≥ 17（K1797）の 8×11 埋め込みによる 17。
2. **上界 24 は K1758 予算定理**: min(3a, m+2a−3) = min(24, 24) = 24。
   値域 [18,24]。
3. **witness 構造**: 両 witness の列不足和は 6 = 3a−k（k=18 = 3a−6 型）。
   分割はいずれも {1,1,2,2}（1点列 2本・2点列 2本・3点列 4本）。
   行点数は行帽 ≤3・系統1は y3 が空行。
4. **構成的延長の完全な地図**: 8×11 に埋め込み可能な全出版 witness 基底の
   うち、18 点に到達するのは (6,11) k16（need 2）のみ。
   (8,9) k17 と (7,11) k17（need 1）は追加1点で到達できず（71 nodes 完全）、
   (7,10) k16・(6,10) k15・(6,9) k14・(6,8) k13・(6,7) k13 もすべて陰性
   （budget 中断なし）。系統1の SA witness は (6,11) 基底を含まない
   新構造（両構成の独立性）。
5. **a=8 列の線形域の下端に関する観測（予想であり定理ではない）**:
   (8,9) ≥ 17 > m+7=16（K1797・超過）、(8,11) ≥ 18 = m+7（本項目・線形）。
   a=6 列の (6,7)=13 > m+5=12（超過）→ (6,8)=13 = m+5（線形）と同じ
   「m=a+1 で超過、m=a+2 から線形」パターンとの整合。k=17 の 4 seed
   すべてが witness を発見した (8,10)（埋め込みで既知の ≥17 = m+7）も
   線形値と整合するが、(8,10)=17 の確定には k=18 (=3a−6) 完全列挙
   （不足和 6・列挙器未構築）が必要。
6. **SA 停滞の非情報性・5事例目の同型**: seed 1（240s・1,707,664 moves）は
   best_score 1 で停滞し、その間に seed 2 が発見。

## 方式

- 下界 witness は hunt20_sa.js（K1790 出版コード・xorshift seed 指定）で
  発見し、verify_witness.py（Python/Fraction・外心明示・列挙器とコード非共有）
  で検査。catalog は 8×11（sha256 pin 62c18a02…・36,240 quads（2026-12-07 errata 修正: 初出では 8×10 の pin 9d876bc1… を誤記。quads 数 36,240 は初出から正しく、計算・検証には影響なし）・
  gen_catalog --verify PASS・DET=0 健全性+完全性双方向）。
- 構成的延長探索は extend_k23.js（catalog-free 直接 det 検査・
  K1794 addendum と同一コード・検証 5 ゲート PASS 済み）。
  (8,9) k17・(7,10) k16・(6,10) k15・(6,8) k13 基底は BASES に4行追加した
  検証用コピーで実行（検索コア不改変）。全基底とも抽出後に
  verify_witness.py 再検査済み（0違反）。

## エピステミック状態

K_2D(8,11) ≥ 18 は Fraction 検査 witness による厳密下界（二重独立構成）。
上界 24 は K1758 出版予算定理。SA はヒューリスティック（失敗は何も証明
しない・成功 witness は Fraction 検査で昇格後にのみ採用）。k=19 (=3a−7)
の完全列挙は未実施（本項目の主張には未使用）。標準 11×11 空盤・19 roots・
二石 root {60,27}・第三手 {100,108}・全 closure class は全時点 UNKNOWN・
verdict 不消費。check.py/build.py 未実行（sandbox に repo 全体なし・慣例開示）。
