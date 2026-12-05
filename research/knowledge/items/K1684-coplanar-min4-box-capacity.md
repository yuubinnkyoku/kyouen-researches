---
id: K1684
title: min=4 の3D箱の共面4点容量の完全分類（(4,4,4)=10、(4,4,5)=11、他は12）
kind: proposition
status: proved
topics: [coplanar-4, 3d-box, capacity]
aliases: [coplanar 3d box min-4 capacity classification, 4x5x5 capacity 12]
relations:
- type: depends_on
  target: K1681
  note: 上界補題 K(a,b,c)≤3·min と (3,4,4)=9（=列の (4,4,3)、座標置換）を使用する
- type: depends_on
  target: K1682
  note: (4,4,4)=10 を使用する
- type: depends_on
  target: K1683
  note: (4,4,m) 列 3,6,9,10,11,12,12,… を使用する
- type: depends_on
  target: K0530
  note: (2,4,4)=6（=列の (4,4,2)、座標置換）を使用する
- type: related
  target: K0529
  note: min=3 分類との対比。min=3 は (3,3,m≥5) と (3,b≥4,c≥4) で9=3·min、
    min=4 は (4,4,m≥6) と (4,b≥5,c≥5) で12=3·min
- type: related
  target: K1685
  note: 立方体系列の続き。本項目の補足にあった (5,5,5)∈{12,…,15} は
    K1685 で 13 に確定した
artifacts:
- path: research/experiments/coplanar-3d-box-capacity-20261205/README.md
  role: proof-note
  note: min=4 分類、(4,5,5) witness、capCubeG の手法と較正表
- path: research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCubeG.js
  role: verifier
  note: (a,b,c) 一般化スライスBased完全探索（x-スライス精確=3、y/z はキャップのみ、
    (1,1,1,1) を C(a,4) 組み合わせに一般化）。9盤面の較正で既知値と完全一致
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x5x5-T12.json
  role: data
  note: (4,5,5) 十二石 witness の発見実行（verify OK）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x5x6-T12.json
  role: data
  note: (4,5,6) 十二石 witness の発見実行（verify OK）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x4x4-T12-crosscheck.json
  role: data
  note: (4,4,4) T=12 found:false（capCube/capZ に続く第3実装での排除確認）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCubeG-4x4x5-T12-crosscheck.json
  role: data
  note: (4,4,5) T=12 found:false（capCubeR と独立実装で一致。16候補の (1,1,1,1) 全滅も再現）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json
  role: data
  note: (4,5,5)・(4,5,6) witness の Python 独立検証 PASS（全14 witness PASS）
- path: research/log/2026-12-05-coplanar-3d-box-capacity.md
  role: log
  note: min=4 分類の確定と (5,5,5) の未解決状況の記録
scope: >-
  共面4点禁止ゲームの3D箱 B(a,b,c) の最大安全石数 K(a,b,c)。
  min(a,b,c)=4 の全箱を対象とする。(4,4,m) 列は K1683、(4,4,4) は K1682 による。
---

## 命題

min(a,b,c)=4 の箱の容量は以下で完全に決定する:

- (4,4,1) = 3（単層は全4点共面）
- (4,4,2) = 6（K0530 の (2,4,4)）
- (4,4,3) = 9（K1681 の (3,4,4)、座標置換）
- (4,4,4) = 10（K1682）
- (4,4,5) = 11（K1683）
- (4,4,m≥6) = 12（K1683）
- **min(b,c) ≥ 5 の (4,b,c) = 12**（= 3·min を達成）

## 証明

最後のケース: B(4,5,5) の十二石安全配置
(0,0,4),(0,1,0),(0,1,2),(1,1,1),(1,3,0),(1,4,3),(2,0,4),(2,2,1),(2,4,1),(3,0,0),(3,2,3),(3,4,4)
（capCubeG.js で発見、Python独立検証 PASS）。min(b,c)≥5 の (4,b,c) は B(4,5,5) を
部分箱として含むので埋め込みで K≥12。上界補題（K1681）で K≤12。よって K=12。
B(4,5,6) についても独立の十二石 witness を capCubeG で発見・検証済み。

## 補足

- min=3 と min=4 の分類の構造の対比: どちらも「2つの小さい側が等しい薄い箱」
  (a,a,m) の立ち上がりがあり、2つの非最小側が min+1 以上になると 3·min を達成する
  （min=3: (3,3,m≥5) または (3,b≥4,c≥4)、min=4: (4,4,m≥6) または (4,b≥5,c≥5)）。
- (5,5,5) は本項目の範囲外（min=5）。本項目執筆時点では K∈{12,…,15} で
  T=15・T=13 の完全探索は capCube/capCubeG/capZ11 のいずれも290秒で完走せず、
  (4,5,5) witness の16対称変種への x-スライス3石追加拡張も全失敗していた
  （34,368試行、ヒューリスティックな否定結果）。
  後続の高速レーン実行で **K(5,5,5)=13 に確定**した（K1685、
  実験 coplanar-5x5x5-capacity-20261205）。