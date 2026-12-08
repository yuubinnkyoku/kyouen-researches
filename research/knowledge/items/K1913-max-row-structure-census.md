---
id: K1913
title: 最大行（4×4 k7・5×5 k9・6×6 k11）の構造センサス: 非自明安定化群は5×5の1軌道のみC2型・全最大配置が三点共線を持つ・4×4と6×6は全配置が4辺に接触
kind: computation
status: computed
topics:
- maximal-safe
- finite-complete-enumeration
- independent-verification
aliases:
- maximum row structure census n4 n5 n6
relations:
- type: depends_on
  target: K0030
  note: 出版済みn3..n6行分布の最大行データ（4×4 k7=64配置・5×5 k9=100配置・6×6 k11=464配置）を入力とする
- type: depends_on
  target: K0029
  note: K_4=7・K_5=9・K_6=11が最大行の行番号を与える
- type: extends
  target: K1911
  note: 構造センサスの家族を最大行に拡張（K1911は7×7 k=8行）
- type: contrast_with
  target: K0032
  note: 8×8の最小行（k=8）は全408配置が三点共線を持つ（B371）。最大行でも同じ特徴がn=4,5,6で成立する
artifacts:
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/census_max_rows.js
  role: solver
  note: 3最大行の安定化群・中心・三点共線・辺接触・角石センサス（全格子線の独立列挙つき）
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/verify_census_max_rows.py
  role: verifier
  note: Python第二実装による独立再計算（V1-V6）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/census_max_rows.json
  role: data
  note: センサス結果（行ごとの全特徴量ヒストグラム）
scope: K0030出版済み最大行（n=4,5,6）に対する有限センサス。7×7の最大行k=14は未列挙であり含まない。他の盤・行へ外挿しない
evidence: two_independent_implementations_js_and_python_agree_plus_safety_maximality_reverification
---

# 最大行（4×4 k7・5×5 k9・6×6 k11）の構造センサス

最大安全集合は必ず極大である（石を1つ追加しても安全なままなら最大性に反する）。
したがってk=K_n行は「最大安全配置」の行そのものである。K0030が出版した
3つの最大行（4×4 k7=8軌道64配置・5×5 k9=13軌道100配置・6×6 k11=58軌道464配置）に
対して、D4安定化群・三点共線・辺接触・角石のセンサスを実施した。
線の列挙はcatalog.jsと独立に実装し、JS実装とPython実装の2系が全値で一致した
（verify_census_max_rows.py V1-V6 ALL CHECKS PASSED）。

## 主張（有限計算）

1. **安定化群センサス**: 非自明な安定化群を持つ最大行軌道は5×5 k9の**1軌道のみ**で、
   その安定化群はちょうど `{id, 180°回転}`（C2型）である。4×4 k7（8軌道）と
   6×6 k11（58軌道）の全軌道は安定化群が自明である。鏡映型・C4型の安定化群は
   3行のどこにも現れない。5×5のC2軌道は盤中央を含む（9石奇数・中央が不動点）。
2. **三点共線センサス**: 3行とも**全ての最大配置が少なくとも1つの三点共線を持つ**
   （三点共線ゼロの最大配置は存在しない）。軌道ごとの三つ組数の最小値は
   4×4で1、5×5で2、6×6で1。これは7×7 k=8行（最小行）に34個の三点共線ゼロ軌道が
   存在するのと対照的である（K1911）。
3. **辺接触**: 4×4と6×6では**全配置が4辺すべてに石を持つ**。5×5では84配置が4辺、
   16配置が3辺（4辺でない最大配置は5×5にのみ存在）。
4. **中心点**: 5×5の13軌道のうち6軌道が盤中央を含む。偶数盤に中心点は存在しない。
5. **再検証**: 3行の全軌道代表（8+13+58）が独立カタログ検査で安全かつ極大。
   軌道数・総配置数はK0030公表値と一致（64・100・464）。

## 非主張

- 有限盤（n=4,5,6の最大行）のセンサスであり、一般盤面への外挿（「最大安全配置は
  常に三点共線を持つ」等）はしない。
- 7×7の最大行k=14は本項目時点で未列挙である。列挙後に本センサスへ追加する。
- 三点共線は≥3点の全格子線で数えた（禁止則のリッチ曲線（≥4点）とは別の量）。
