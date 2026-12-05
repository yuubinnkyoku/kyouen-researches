---
id: K1683
title: 4×4×m 列の共面4点容量の完全決定（min(12, m+6) for m≥3、m=5 は 11）
kind: proposition
status: proved
topics: [coplanar-4, 3d-box, capacity]
aliases: [coplanar 4x4xm capacity column, 4x4x5 capacity 11, 4x4x6 capacity 12]
relations:
- type: depends_on
  target: K1681
  note: 上界補題 K(a,b,c)≤3·min（軸平行スライス≤3石）と (3,4,4)=9（=列の m=3、座標置換で (4,4,3)）を使用する
- type: depends_on
  target: K1682
  note: K(4,4,4)=10（列の m=4）と witness 埋め込みの下界に使用する
- type: depends_on
  target: K0530
  note: (2,4,4)=6（=列の m=2、座標置換）を使用する
- type: related
  target: K0529
  note: (3,3,m) 列との対比。(3,3,m) は 8,8 の平台を持ち m=5 から 3·min 達成、(4,4,m) は m=3..6 で傾き1の直線的に 3·min に到達
artifacts:
- path: research/experiments/coplanar-3d-box-capacity-20261205/README.md
  role: proof-note
  note: (4,4,m) 列の閉形式、T=12 排除、T=11 witness、較正表
- path: research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCubeR.js
  role: verifier
  note: (a,a,c) 版スライスBased完全探索（T=3a）。(4,4,5) T=12 排除に使用。較正 (3,3,3),(3,3,4) なし・(3,3,5) FOUND 済み
- path: research/experiments/coplanar-3d-box-capacity-20261205/scripts/capR11.js
  role: verifier
  note: T=3a−1 への一般化（x-スライス1枚のみ2石、y-不足行 ty 列挙、2点部分集合への badMask/fpList 一般化）。(4,4,5) T=11 witness 発見と (4,4,4) T=11 排除の独立照合に使用
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeR-4x4x5-T12.json
  role: data
  note: (4,4,5) T=12 完全排除（16候補が (1,1,1,1) テストで全滅）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x4x5-T12-crosscheck.json
  role: data
  note: (4,4,5) T=12 排除の第二実装による照合（capCubeG、found:false）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-4x4x5-T11.json
  role: data
  note: (4,4,5) T=11 witness の発見実行（verify OK）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-4x4x4-T11-crosscheck.json
  role: data
  note: (4,4,4) T=11 の found:false（capZ11 排除と独立実装で一致）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x6-T12-p322032.json
  role: data
  note: (4,4,6) 十二石 witness の発見実行（verify OK）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json
  role: data
  note: (4,4,5)・(4,4,6) witness の Python 独立検証 PASS
- path: research/log/2026-12-05-coplanar-3d-box-capacity.md
  role: log
  note: capR11 設計の議論と列の確定の記録
scope: >-
  共面4点禁止ゲームの3D箱 B(4,4,m) の最大安全石数 K(4,4,m) の全 m での値。
  m=1: 3（自明）、m=2: 6（K0530）、m≥3: min(12, m+6)。全 m で確定。
---

## 命題

**K(4,4,m) = min(12, m+6) for all m ≥ 3**、K(4,4,1)=3、K(4,4,2)=6。
すなわち列は 3, 6, 9, 10, 11, 12, 12, 12, …（m=3..6 で傾き1、m≥6 で 3·min=12 を達成）。

## 証明

- m=1: 単層内の任意の4点は共面 → K=3。
- m=2: (2,4,4) は K0530 の 2×k×m（k,m≥3）で K=6。
- m=3: (4,4,3) ≡ (3,4,4)、K1681 で K=9。
- m=4: K1682 で K=10。
- m=5: **11**。上界: capCubeR.js で T=12 を完全排除（較正 (3,3,3)/(3,3,4)/(3,3,5) 済み）。
  下界: capR11.js（T=3a−1 一般化）で発見した十一石 witness
  (0,0,1),(0,1,2),(0,2,0),(1,0,3),(1,2,4),(1,3,4),(2,1,3),(2,3,0),(3,1,0),(3,2,4),(3,3,3)
  （Python独立検証 PASS）。
- m≥6: B(4,4,6) の十二石 witness
  (0,0,4),(0,1,0),(0,2,0),(1,2,5),(1,3,2),(1,3,4),(2,0,1),(2,1,5),(2,3,2),(3,0,0),(3,1,1),(3,2,4)
  （Python独立検証 PASS、第二 witness も capZ11 で発見・検証済み）の埋め込みで K≥12。
  上界補題（K1681）で K≤12。よって K=12。

## capR11.js の健全性の要点

T=3a−1 では x-スライスはちょうど1枚が2石（他は3石）。x-反射で2石スライスの位置を
{a−2, a−1} に正規化。y-スライスもちょうど1行が2石（ty を全 b 通り列挙）。
スライス0は常に3石で D2 代表元に制限（x-反射→D2 の順で全解を覆う）。
2点部分集合を含む場合分け: (2,2) は方向非交差、(2,1,1) は badMask/fpList の
可変サイズ化、(1,1,1,1) は最終スライス直接テスト、共線3つ組はスライス内排除・
x-柱≤2・3スライス跨りは badMask の linMask 部分。

較正: (2,2,2) T=5 FOUND、(3,3,3) T=8 FOUND、(3,3,4) T=8 FOUND、(3,3,5) T=8 FOUND、
(4,4,4) T=11 found:false（capZ11 の4配置排除と独立一致）。

## 限界

- (4,4,5) T=12 排除は capCubeR と capCubeG（(a,b,c) 一般化版）の2実装で一致確認済み
  （16候補の (1,1,1,1) 全滅も両者で再現）。T=11 は witness で下界のみ必要。
- min=4 の他の箱（min(b,c)≥5 で12）は K1684。列の閉形式の (a,a,m) 一般化
  （a=3 は 8,8 の平台で単純でない）は未整理。

