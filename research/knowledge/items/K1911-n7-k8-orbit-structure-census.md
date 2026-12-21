---
id: K1911
title: 7×7の8石極大安全3,722軌道の非自明安定化群は6個すべてC2(180°回転)で、三点共線ゼロ軌道は34個
kind: computation
status: computed
topics:
- maximal-safe
- finite-complete-enumeration
- independent-verification
aliases:
- n7 k8 orbit structure census
relations:
- type: depends_on
  target: K1907
  note: 出版済み3,722軌道代表の全リストを入力とする有限センサス
- type: extends
  target: K1226
  note: K1226の既知180°不変証人は6個のC2軌道の1つ、三点共線ゼロ証人は34軌道の1つ
- type: contrast_with
  target: K0032
  note: 8×8では全408配置が三点共線を持つ(B371)が、7×7では34軌道が三点共線ゼロ
artifacts:
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/census_n7k8_structure.js
  role: solver
  note: 安定化群・中心・三点共線センサス（≥3点の全格子線108本・三つ組824個の独立列挙つき）
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/verify_census_n7k8.py
  role: verifier
  note: Python第二実装による独立再計算（V1-V5）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/census_n7k8_structure.json
  role: data
  note: センサス結果（対称軌道6個の詳細・34軌道の全代表リスト含む）
scope: K1907の出版済み3,722軌道代表に対する有限センサス。他の盤・他の行へ外挿しない
evidence: two_independent_implementations_js_and_python_agree_plus_orbit_size_sum_crosscheck
---

# 7×7の8石極大安全3,722軌道の構造センサス

K1907が出版した7×7・8石極大安全配置の3,722軌道代表（総配置29,752）に対して、
D4安定化群・中心点占有・三点共線三つ組の3つの有限センサスを実施した。
線の列挙（≥3点の全格子線108本・三つ組824個）はcatalog.jsに依存せず独立に実装し、
JS実装とPython実装の2系が全値で一致した。

## 主張（有限計算）

1. **安定化群センサス**: 非自明な安定化群を持つ軌道は6個で、その安定化群は
   すべてちょうど `{id, 180°回転}` である。**鏡映型の安定化群を持つ軌道は0個**、
   90°回転を含む安定化群を持つ軌道も0個である。したがってK1907の軌道サイズ分布
   `{8:3,716, 4:6}`のサイズ4軌道はすべて点対称（中心対称）配置であり、
   軌道サイズの総和検算 3,716×8 + 6×4 = 29,752 は出版総配置数と一致する。
2. **対称6軌道の詳細**: 6個とも中心点（盤中央）を含まない。三点共線三つ組の個数は
   5個がちょうど2、1個がちょうど0である。 centrally symmetric かつ三点共線ゼロの軌道は
   この1個だけである。
3. **中心点占有**: 3,722軌道のうち**1,116軌道**が盤中央の点を含む。
4. **三点共線センサス**（≥3点の全格子線108本上の三つ組824個で計測）:
   軌道ごとの三つ組数のヒストグラムは
   `{0:34, 1:428, 2:1368, 3:1374, 4:438, 5:74, 6:6}` である。
   **34軌道が三点共線ゼロ**（うち8軌道が中心点を含む）であり、
   K1226の出版済み三点共線ゼロ証人 `[10,12,15,20,25,27,42,45]` は
   これらのうちの1軌道とD4合同である。
   8×8の8石極大安全では全408配置が三点共線を持つ（K0032/B371）ため、
   7×7の行はこの特徴量で質的に異なる。

## 検証

- JS実装（census_n7k8_structure.js）とPython実装（verify_census_n7k8.py）が
  線数108・三つ組824・安定化群センサス・中心1,116・三点共線ヒストグラム・
  34軌道のゼロ共線性の全てで一致（verify_census_n7k8.py V1-V5 ALL CHECKS PASSED）。
- 軌道サイズ総和29,752の検算はK1907公表の総配置数との独立クロスチェックになる。
- K1226のゼロ共線証人が34軌道に含まれることはD4全像との一致で確認（V5）。

## 実装上の注意（教訓）

本センサスの初回実装はJSの32ビットシフト `1<<p` を点集合のビットマスクに使った。
NP=49 > 32 であるため `1<<p` は mod 32 で折り返し（例: p=45 → ビット13）、
高インデックスの点_membership が黙って壊れ、三点共線ゼロ軌道が誤って0個と
計算された。K1226の出版証人との矛盾で発見され、Setベースのmembershipに修正した。
49点盤でビットマスクを使う実装は `p % 32` 折り返しに注意すること。

## 非主張

- 有限盤（7×7・k=8行）のセンサスであり、他の盤面・他の行への外挿をしない。
- 「鏡映不変な8石極大安全配置は7×7に存在しない」は有限センサスの事実であり、
  構造定理として一般化しない。
- 三点共線は≥3点の全格子線で数えた。禁止則に関わるリッチ曲線（≥4点）のみの
  計測とは別の量である。
