---
id: K8043
title: 高閾値安全層の包除打切りと重複担い手の重み付きクリーク計数
kind: proposition
status: proved
topics: [geometry, statistics, verification, variants]
aliases: []
relations:
- type: depends_on
  target: K0001
  note: 一般化円の禁止集合。
- type: related
  target: K3674
  note: 安全六点集合の計数と比較。
artifacts:
- path: research/experiments/threshold-safe-layer-ie-20261230/README.md
  role: proof
  note: 包除打切り・境界等号・ペア集約・三角形計数。
- path: research/experiments/threshold-safe-layer-ie-20261230/scripts/verify.py
  role: verifier
  note: 独立幾何抽出、直接全探索および補集合DP。
- path: research/experiments/threshold-safe-layer-ie-20261230/output/audit.json
  role: data
  note: 11×11高閾値安全層と小規模監査。
- path: research/experiments/threshold-safe-layer-ie-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 相異なる担い手の二集合交差が高々2の有限系、q≥4、記載の層条件。
evidence: 二次Bonferroni等号条件の証明。11小盤全探索、整数18点と抽象28点系の独立DP検査。
---

k<(t+1)(q−t)ならq点閾値の悪事象は同時にt+1個発生せず、包除を次数tで切れる。q>2t,k=t(q−t+1)では最高次数項を相互に素な二点交差ラベル付きtクリークの重み付き計数へ還元する。二重項は点・点ペア incidenceの集計から得られる。標準q4,k6の既知値を再現し、高閾値q7,q8,q9の境界層を有限計算した。勝敗判定そのものや一般層の多項式時間計算法ではない。

[証明・監査](../../experiments/threshold-safe-layer-ie-20261230/README.md)
