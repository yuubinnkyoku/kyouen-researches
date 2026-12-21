---
id: K1670
title: "q=2w 境界センサスの全 w ≥ 5 拡張（prefix帰納）: 全 w ≥ 5・m ≤ 10⁸+1 で 2w点円不在（w=8..11 は B=10⁵ from-scratch census でも 0 タイプ・3順序一致）。よって 11×11 盤に 22 点円は存在せず、K1666 境界極大理論が全 w ≥ 5 で条件付き確定: 11×11・q=22 は唯一極大=満盤・μ=121、11×m は 22 ≤ m ≤ 10⁸+1 で μ=231・#極大=C(m,21)^11"
kind: proposition
date: 2026-12-04
experiment: research/experiments/q2w-census-w8-w11-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [q2w all-w census, prefix帰納, 22点円不在, 11x11 22点円, mu(11,11) q22]
relations:
- type: extends
  target: K1665
  note: "K1665 の「w=5,6,7 は C ≤ 10⁸ で空」を全 w ≥ 5 に拡大。論法: w ≥ 6 のタイプは長さ5 prefix が max ≤ C の w=5 タイプ。w=8..11 は K1665 と同じ基準の B=10⁵ from-scratch census（3順序一致・0タイプ）でも裏付け"
- type: depends_on
  target: K1665
  note: "w=5 が C ≤ 10⁸ で空という前提は K0446 の w=4 完全分類（15タイプ・C ≤ 10⁸）と c_4² = 2c_3²−c_2²−8 の強制延長検査（prefix_route_w5.json・本実験で15/15再検証）による"
- type: depends_on
  target: K1664
  note: "2w点円 ⟺ コードタプル（C=max c_y ≤ m−1）の同値（証明済み）が 22点円不在の 11×11 への適用に必要"
- type: extends
  target: K1666
  note: "境界極大理論（補題は全 w・全 m で証明済み）の条件「2w点円なし」が全 w ≥ 5・m ≤ 10⁸+1 で成立。A_{w,2w}=M_{w,2w}=2w−1（欠陥極大なし）が w ≥ 5 全般に確定し、欠陥極大は w ≤ 4（(4,8)・(3,6)）限定と明示的に閉じた"
artifacts:
- path: research/experiments/q2w-census-w8-w11-20261204/README.md
  role: proof
  note: "prefix帰納の主張・census 結果・11×11 適用・範囲と限界"
- path: research/experiments/q2w-census-w8-w11-20261204/scripts/census.js
  role: verifier
  note: "published census とバイト同一（6509 bytes）。w=3 B=250 で既刊 118 タイプを再現"
- path: research/experiments/q2w-census-w8-w11-20261204/scripts/prefix_induction.js
  role: verifier
  note: "K0446 の15 w=4 タイプの条件再検証と c_4 延長不可の BigInt 再検証（15/15・w5_extensions=0）"
- path: research/experiments/q2w-census-w8-w11-20261204/output/census_w8_B100000.json
  role: data
  note: "w=8 B=10⁵: 3順序 0/0/0・agree true"
- path: research/experiments/q2w-census-w8-w11-20261204/output/census_w9_B100000.json
  role: data
  note: "w=9 B=10⁵: 3順序 0/0/0・agree true"
- path: research/experiments/q2w-census-w8-w11-20261204/output/census_w10_B100000.json
  role: data
  note: "w=10 B=10⁵: 3順序 0/0/0・agree true"
- path: research/experiments/q2w-census-w8-w11-20261204/output/census_w11_B100000.json
  role: data
  note: "w=11 B=10⁵: 3順序 0/0/0・agree true"
- path: research/experiments/q2w-census-w8-w11-20261204/output/prefix_induction_allw.json
  role: verifier
  note: "15 w=4 タイプ全てが w4 条件を満たし全て c_4 非延長・w5_empty_to_1e8=true"
status: proved
---

# q=2w 境界センサスの全 w ≥ 5 拡張と 11×11 の 22 点円不在

## 主張

1. **全 w ≥ 5・m ≤ 10⁸+1 で 2w 点円は存在しない**。
   - 帰納: w ≥ 6 のコードタプル (c_0..c_{w−1})（K1664 の同値分類・全 c_y ≥ 1
     同一パリティ・c_y²−2c_{y+1}²+c_{y+2}²=−8・C=max ≤ m−1）の長さ5 prefix
     (c_0..c_4) は同じ条件系を満たす w=5 タイプで max ≤ C ≤ 10⁸。
   - w=5 は C ≤ 10⁸ で空: prefix (c_0..c_3) は K0446 の w=4 完全分類（15タイプ）
     に入り、c_4² = 2c_3²−c_2²−8 が強制されるが、15タイプ全てで負または非平方
     （既刊 prefix_route + 本実験の BigInt 再検証 15/15）。
   - from-scratch 裏付け: w=8,9,10,11 の B=10⁵ census（3順序 A/B/C 完全一致）
     で全て 0 タイプ。w=3 B=250 は既刊 118 タイプを再現（census.js は
     published 版とバイト同一）。
2. **11×11 盤に 22 点円は存在しない**（w=11, m=11 ⟹ C ≤ 10 ≤ 10⁸）。
   11×11 の格子点で同一円周上の点数は ≤ 21。11×11 レーンへの構造接続として
   盤面の円構造の上端データを確定。
3. **K1666 の境界極大理論が全 w ≥ 5・m ≤ 10⁸+1 で適用確定**（補題自体は全 w
   で証明済み・条件が拡大）:
   - 11×11・q=22: m=11 ≤ 2w−1=21 ⟹ 全配置安全・唯一の極大=満盤・**μ(11,11)=121**。
   - 11×m・q=22・22 ≤ m ≤ 10⁸+1: 安全 ⟺ 各行 ≤ 21 石・極大 ⟺ 行フル・
     #極大 = C(m,21)^11・μ = 231。
   - 一般 w ≥ 5: A_{w,2w} = M_{w,2w} = 2w−1（容量閾値=安定化閾値・欠陥極大なし）。
     欠陥極大が存在する境界ケースは w ≤ 4（(4,8): A=8<M=11、(3,6): A=6<M=9）に
     限定されることが確定。

## 範囲と限界

- 量化範囲は m ≤ 10⁸+1（K0446 の w=4 分類の有限性に依存）。全 m への昇格には
  5平方問題（w=5 タイプの全称的不可能性、K1665 で未解決）が必要。
- 22点円の不在は 20点円・18点円等の存在には言及しない（2w 点円の枠組み外）。
- 11×11 レーンの探索そのもの（19 roots・closure class）には直接効かない。
