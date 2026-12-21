---
id: K1682
title: 4×4×4 の共面4点容量は 10（T=12・T=11 完全排除、T=10 witness 4個）
kind: proposition
status: computed
topics: [coplanar-4, 3d-box, capacity]
aliases: [coplanar 4x4x4 capacity 10, cube capacity series]
relations:
- type: related
  target: K0529
  note: (3,3,3)=8 との対比。立方体系列 5,8,10 は 3a−1 でも 3a−2 でもない
- type: related
  target: K0527
  note: (2,2,2)=5。立方体系列の起点
- type: related
  target: K1681
  note: 上界補題 K≤3·min=12。T=12・T=11 の完全排除で12と11を潰し10を確定
artifacts:
- path: research/experiments/coplanar-3d-box-capacity-20261205/README.md
  role: proof-note
  note: 手法（スライスBased場合分け・z-major DFS・z-パターン指定）と較正表
- path: research/experiments/coplanar-3d-box-capacity-20261205/scripts/capCube.js
  role: verifier
  note: スライスBased完全探索（T=3A、D4代表元、6万ランダム試行のfilter⟺幾何直接検証で0不一致）
- path: research/experiments/coplanar-3d-box-capacity-20261205/scripts/capZ.js
  role: verifier
  note: 対称性破壊なしの独立アルゴリズム（z-major cell DFS）
- path: research/experiments/coplanar-3d-box-capacity-20261205/scripts/capZ11.js
  role: verifier
  note: z-スライス充填パターン指定の完全DFS（T=11 排除で使用）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capCube-4x4x4-T12.json
  role: data
  note: T=12 排除（実装1、0.4s完走）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ-4x4x4-T12.json
  role: data
  note: T=12 排除（実装2、独立アルゴリズム、4.9s完走）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p3332.json
  role: data
  note: T=11 排除・z-配置その1
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p3323.json
  role: data
  note: T=11 排除・z-配置その2
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p2333.json
  role: data
  note: T=11 排除・反射照合1
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T11-p3233.json
  role: data
  note: T=11 排除・反射照合2
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capR11-4x4x4-T11-crosscheck.json
  role: data
  note: T=11 排除の第二実装による照合（スライスBased一般化 capR11、found:false）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.3.3.1.json
  role: data
  note: T=10 witness その1
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.3.1.3.json
  role: data
  note: T=10 witness その2
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.3.2.2.json
  role: data
  note: T=10 witness その3
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-4x4x4-T10-p3.2.3.2.json
  role: data
  note: T=10 witness その4
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json
  role: data
  note: 全witnessのPython独立検証（(4,4,4) の4 witness すべて PASS）
- path: research/log/2026-12-05-coplanar-3d-box-capacity.md
  role: log
  note: 二重排除・T=11 パターン網羅の議論の記録
scope: >-
  共面4点禁止ゲームの3D箱 B(4,4,4)={0..3}^3 の最大安全石数 K(4,4,4)。
  単一盤面の有限完全計算（全数否定）と witness による確定。全称系には外挿しない。
---

## 命題

K(4,4,4) = 10。すなわち B(4,4,4) に11石以上の安全配置は存在せず、
10石の安全配置が存在する。

## 根拠

- **T=12 排除**: 2実装で独立に完全排除。capCube.js（スライスBased、
  場合分け (4)/(3,1)/(2,2)/(2,1,1)/(1,1,1,1)/共線3つ組、スライス0はD4代表元）
  と capZ.js（対称性破壊なし・事前計算なしの z-major cell DFS）。
  両者とも完走し found:false。
- **T=11 排除**: z-スライスは各≤3石（軸平行スライスは平面）で4枚の和が11
  ⟹ 充填は多重集合 {3,3,3,2} の4配置のいずれか。capZ11.js で4配置すべてを
  完全排除（反射ペア (3,3,3,2)/(2,3,3,3) と (3,3,2,3)/(3,2,3,3) で相互照合）。
  さらに capR11.js（T=3a−1 へのスライスBased一般化、独立アルゴリズム）でも
  found:false で一致（2実装での排除）。
- **T=10 witness**: 4個（z-パターン (3,3,3,1), (3,3,1,3), (3,3,2,2), (3,2,3,2)）。
  代表: (0,0,0),(1,0,0),(3,3,0),(3,1,1),(0,2,1),(3,3,1),(2,0,2),(0,1,2),(1,3,2),(2,1,3)。
  すべて JS 内蔵幾何検証 OK かつ Python 独立検証 PASS。

## 限界

- T=11 排除は capZ11（z-パターン cell DFS）と capR11（スライスBased一般化）の
  2実装で一致確認済み。パターン制約なしの全探索（capW）は115秒で完走せず、
  証拠には使っていない。
- 単一盤面の有限計算であり、立方体系列 K(a,a,a) への外挿はしない。
  既知: K(2,2,2)=5、K(3,3,3)=8、K(4,4,4)=10（3a−1 でも 3a−2 でもない）。
- Grundy 値・強解決は本項目の範囲外。

