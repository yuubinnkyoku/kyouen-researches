---
id: K1681
title: min=3 の3D箱の共面4点容量の完全分類（min(b,c)≥4 で K=9=3·min）
kind: proposition
status: proved
topics: [coplanar-4, 3d-box, capacity]
aliases: [coplanar 3d box min-3 capacity classification, 3x4x4 capacity]
relations:
- type: depends_on
  target: K0529
  note: (3,3,m) 列の容量 3,6,8,8,9,… と「4石以上の安全配置に3点共線なし」補題を引用する
- type: related
  target: K0527
  note: min=2 は 3·min=6 に対し K=5 で達成しない。min=3 は (3,3,3),(3,3,4) のみ8で達成しない
- type: related
  target: K0530
  note: 2×k×m の容量・Grundy分類。min=1,2 の行は既知
artifacts:
- path: research/experiments/coplanar-3d-box-capacity-20261205/README.md
  role: proof-note
  note: 上界補題の証明、min=3 分類、witness、較正表
- path: research/experiments/coplanar-3d-box-capacity-20261205/scripts/verify_witnesses.py
  role: verifier
  note: JS探索器とコードを共有しないPython独立幾何検証（整数精度の外積+内積）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/verify_witnesses.out.json
  role: data
  note: 全witnessの独立検証結果（10件すべて PASS）
- path: research/experiments/coplanar-3d-box-capacity-20261205/outputs/capZ11-3x4x4-T9-p2313.json
  role: data
  note: (3,4,4) 九石 witness の発見実行（2件目、verify OK）
- path: research/log/2026-12-05-coplanar-3d-box-capacity.md
  role: log
  note: 新規性確認・実施内容・限界の記録
scope: >-
  共面4点禁止ゲームの3D箱 B(a,b,c)={0..a-1}×{0..b-1}×{0..c-1} の最大安全石数
  K(a,b,c)。min(a,b,c)=3 の全箱を対象とする。(3,3,m) 列は K0529 の既知値
  （3,6,8,8,9,9,…）のまま変更なし。
---

## 命題

共面4点禁止ゲーム（禁止=4石が同一アフィン平面、4点共線・共線3点+1点を含む。
T≥4 の安全 ⟺ 3点共線なし ∧ 4点共面なし）の3D箱の容量について:

1. **上界補題（全称）**: 任意の a,b,c に対し K(a,b,c) ≤ 3·min(a,b,c)。
2. **K(3,4,4) = 9**。よって min=3 の箱はすべて決定する:
   - (3,3,m): 3, 6, 8, 8, 9, 9, …（K0529）
   - min(b,c) ≥ 4 の (3,b,c): **9**（= 3·min を達成）

## 証明

上界補題: 軸平行スライス（例えば {x=i}）はアフィン平面であり、4石が載れば禁止。
よって安全配置では各スライス高々3石。スライスは min 軸方向に min(a,b,c) 枚なので
石数 ≤ 3·min(a,b,c)。

下界: B(3,4,4) の九石安全配置
(0,0,0),(0,0,1),(0,1,2),(1,1,0),(1,2,3),(1,3,1),(2,0,3),(2,1,3),(2,3,1)
（Python独立検証 PASS）。min(b,c)≥4 の (3,b,c) は B(3,4,4) を部分箱として含むので、
witness の単調埋め込みで K ≥ 9。上界と合わせて K=9。

## 根拠と限界

- 上界補題と埋め込み議論は全称証明。witness の安全性は有限の明示検証
  （C(9,3) 共線 + C(9,4) 共面の整数精度直接計算、JS探索器と独立な実装）。
- (3,3,m) 列の値は K0529 に依存（本項目では再証明しない）。
- min=3 の各箱の Grundy 値・強解決は本項目の範囲外。
- K(3,4,4) witness の x=3 スライス2石への保形拡張は不可能（0/120、
  extend9.py。この1ルートの否定結果にすぎない）。

