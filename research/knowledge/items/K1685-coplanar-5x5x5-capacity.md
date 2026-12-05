---
id: K1685
title: K(5,5,5)=13（5×5×5 箱の共面4点容量、立方体系列 5,8,10,13）
kind: proposition
status: proved
topics: [coplanar-4, 3d-box, capacity]
aliases: [coplanar 5x5x5 capacity 13, 5x5x5 box coplanar-4 capacity]
relations:
- type: depends_on
  target: K1681
  note: 軸平行スライス≤3 の上界補題を、T=14 の x-スライス石数の多重集合が
    {3,3,3,3,2} に限ることの根拠として使用する
- type: related
  target: K1682
  note: 立方体系列 K(2,2,2)=5、K(3,3,3)=8、K(4,4,4)=10 に続き 13。3a−1 でも
    3a−2（a=4 の 10）でも一貫しない系列の4番目
- type: related
  target: K1684
  note: min=4 分類の補足にあった (5,5,5)∈{12,…,15} を 13 に確定。
    min=5 の最初の確定値
artifacts:
- path: research/experiments/coplanar-5x5x5-capacity-20261205/README.md
  role: proof-note
  note: K(5,5,5)=13 の証明ノート。T=13 witness 6個、T=14 の3パターン完全排除、
    capW2.js の手法、較正表、エピステミックな限界
- path: research/experiments/coplanar-5x5x5-capacity-20261205/scripts/capW2.js
  role: verifier
  note: x-スライスパターン制約の完全列挙エンジン（search/excl/enum/xval）。
    D2 代表元制限は重み付き計数==NOREP 全列挙計数の恒等式チェックで検証
- path: research/experiments/coplanar-5x5x5-capacity-20261205/scripts/verify555.py
  role: verifier
  note: witness 6個の Python 独立検証（整数精度・JS とコード非共有）と
    全空セル +1/+2 拡張の完全列挙テスト
- path: research/experiments/coplanar-5x5x5-capacity-20261205/scripts/run_calibs.py
  role: verifier
  note: 校正スイート一括実行（search 7点・excl 5点・恒等式・EXT・xval）
- path: research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t14-enum-p3.3.3.3.2.json
  role: data
  note: T=14 パターン (3,3,3,3,2) の完全列挙（witness 0、完走）
- path: research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t14-enum-p3.3.3.2.3.json
  role: data
  note: T=14 パターン (3,3,3,2,3) の完全列挙（witness 0、完走）
- path: research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t14-enum-p3.3.2.3.3.json
  role: data
  note: T=14 パターン (3,3,2,3,3) の完全列挙（witness 0、完走）
- path: research/experiments/coplanar-5x5x5-capacity-20261205/outputs/calibrations.json
  role: data
  note: 全校正結果（search/excl/恒等式/EXT/xval、すべて既知値と一致）
- path: research/experiments/coplanar-5x5x5-capacity-20261205/outputs/verify555.out.json
  role: data
  note: witness 6個の独立検証 PASS と +1/+2 拡張不能の記録
- path: research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t13-search-s1.json
  role: data
  note: capW2.js による T=13 witness 探索の実行記録（verify OK）
- path: research/experiments/coplanar-5x5x5-capacity-20261205/outputs/t13-search-s2.json
  role: data
  note: capW2.js による T=13 witness 探索の実行記録 2（verify OK）
- path: research/log/2026-12-05-coplanar-3d-box-capacity.md
  role: log
  note: 追記3として本確定の経緯を記録
scope: >-
  共面4点禁止ゲームの3D箱 B(5,5,5) の最大安全石数 K(5,5,5)。
  単一盤面の有限確定値。min=5 の他の箱は対象外。
---

## 命題

K(5,5,5) = 13。すなわち 5×5×5 格子点集合には 3点共線なし・4点共面なしの
13点配置が存在し、14点配置は存在しない。

立方体系列は K(2,2,2)=5、K(3,3,3)=8、K(4,4,4)=10、K(5,5,5)=13。

## 証明

**下界 K ≥ 13**: T=13 の安全配置 6個（x-スライスプロファイル (3,3,3,3,1)×3、
(3,3,3,2,2)×3）。座標は実験 README に掲載。すべて Python 独立検証
（整数精度の外積+内積で全 C(13,3)+C(13,4) 組を直接検証、JS 探索器とコードを
共有しない）で PASS。各 witness の全空セル +1/+2 拡張も完全列挙で不能。

**上界 K ≤ 13**: 上界補題（K1681）より T=14 の安全配置の x-スライス石数
（各≤3、和14）の多重集合は {3,3,3,3,2} に限られる。順序は x-反転で
3代表元 (3,3,3,3,2)、(3,3,3,2,3)、(3,3,2,3,3) に簡約され、capW2.js の
enum モードで3パターンとも完全列挙（ノード 1,809,336 / 1,873,086 / 5,472,292、
すべて完走）して witness 0。T=15 配置は任意の1石除去で T=14 配置を含むので
存在しない（単調性）。よって K ≤ 13。

両側より K = 13。

## 限界

- T=14 排除は単一実装 capW2.js による完全列挙。陽性7点・陰性5点の較正、
  D2 代表元制限の重み付き計数==NOREP 計数の恒等式チェック（3盤面全パターン）、
  filter⟺幾何の xval 293,304 試行（不一致 0）で健全性を強く支持するが、
  第二実装による相互検証は今後課題（長期レーン）。
- 本項目は単一盤面の有限計算による確定であり、min=5 の一般分類は未着手
  （(5,5,6) 等は 12 ≤ K ≤ 15 のまま）。