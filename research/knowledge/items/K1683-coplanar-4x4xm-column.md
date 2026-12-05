---
id: K1683
title: 4×4×m 列の共面4点容量（m≥6 で 12=3·min、m=5 は 10 か 11）
kind: proposition
status: proved
topics: [coplanar-4, 3d-box, capacity]
aliases: [coplanar 4x4xm capacity column, 4x4x6 capacity 12, 4x4x5 bounds]
relations:
- type: depends_on
  target: K1681
  note: 上界補題 K(a,b,c)≤3·min（軸平行スライス≤3石）を使用する
- type: depends_on
  target: K1682
  note: K(4,4,4)=10 の witness・容量を下界と既知値として使用する
- type: related
  target: K0529
  note: (3,3,m) 列との対比。min=3 は m=5 から 3·min を達成、min=4 は m=6 から達成
artifacts:
- path: research/experiments/coplanar-3d-box-capacity-20261205/README.md
  role: proof-note
  note: (4,4,5) T=12 排除と (4,4,6) witness の記録
- path: research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCubeR.js
  role: verifier
  note: (a,a,c) 直方体版スライスBased完全探索。較正 (3,3,3),(3,3,4) なし・(3,3,5) FOUND 済み
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-4x4x5-T12.json
  role: data
  note: (4,4,5) T=12 完全排除（16候補が (1,1,1,1) テストで全滅）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x6-T12-p322032.json
  role: data
  note: (4,4,6) 十二石 witness の発見実行（verify OK）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json
  role: data
  note: (4,4,6) witness 2個の Python 独立検証 PASS
- path: research/log/2026-12-05-coplanar-3d-box-capacity.md
  role: log
  note: (4,4,5) T=11 拡張の設計メモを含む記録
scope: >-
  共面4点禁止ゲームの3D箱 B(4,4,m) の最大安全石数 K(4,4,m)。
  主張: m≥6 で K=12（全称）。m=5 は 10≤K≤11（両側とも確定済み、確定値は未解決）。
  m=4 は K1682。
---

## 命題

1. **K(4,4,m) = 12 for all m ≥ 6**（= 3·min を達成）。
2. **K(4,4,5) ∈ {10, 11}**: T=12 は存在しない（完全排除）、下界10
   （K(4,4,4) の十石 witness の埋め込み）。

## 証明

m≥6: B(4,4,6) の十二石安全配置
(0,0,4),(0,1,0),(0,2,0),(1,2,5),(1,3,2),(1,3,4),(2,0,1),(2,1,5),(2,3,2),(3,0,0),(3,1,1),(3,2,4)
（Python独立検証 PASS、第二 witness も capZ11 で発見・検証済み）。
B(4,4,m) (m≥6) は B(4,4,6) を部分箱として含むので埋め込みで K≥12。
上界補題（K1681）で K≤3·4=12。よって K=12。

(4,4,5) の上界: capCubeR.js（(a,a,c) 版スライスBased完全探索、
(3,3,3)/(3,3,4)/(3,3,5) で較正済み）で T=12 を完全排除。
下界: K(4,4,4)=10（K1682）の witness 埋め込み。

## 限界と未解決

- K(4,4,5) の確定値は未解決（10 か 11）。T=11 の解決には capCubeR の
  T=11 拡張（x-スライス (3,3,3,2)、y-スライス (3,3,3,2) の ty 4通り、
  badMask/fpList/check1111 の 2-subset 対応への一般化）が最有力。
  capZ11 の z-パターン全列挙（正規化35パターン）は重すぎる見込み。
- (4,4,5) T=12 排除は capCubeR 単一実装（較正3件は通過）。
- min=4 の他の箱（(4,5,5), (4,5,6), (5,5,5) 等）は本項目の範囲外
  （下界10、上界はそれぞれ12/12/15）。

