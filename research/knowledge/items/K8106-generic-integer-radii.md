---
id: K8106
title: 固定有理方向の一般半径パターンを実現する決定的な多項式上界整数半径
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: extends
  target: K8097
  note: 例外代数集合を避ける半径の具体的有界構成。
artifacts:
- path: research/experiments/generic-integer-radii-20261230/README.md
  role: proof
  note: 各非零多項式の係数witnessを保つ逐次選択。
- path: research/experiments/generic-integer-radii-20261230/verify.py
  role: verifier
  note: 係数specializationと直接整数行列式。
- path: research/experiments/generic-integer-radii-20261230/audit.txt
  role: data
  note: 三～五層15867四点。
- path: research/experiments/generic-integer-radii-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: L非空層・総N個の固定相異なる層内有理単位方向。一般半径行列式禁手族、追加向き付け条件で円のみ。
evidence: 非零係数の次数上界による有限整数候補選定、直接整数行列式15867件照合（共線含む版）。
---

各半径を順次決める際に残変数の係数の非零性を保つ。四次行列式多項式ごとに高々四整数候補を避ければ足り、最大L+4 binom(N,4)の正相異整数半径で全一般位置行列式零パターンを同時実現できる。円のみの場合は全三点向き付け非零も保つため+2 binom(N,3)で十分。後者の有限実験は未実施。固定方向の分母に依存する整数座標化費用とゲーム探索速度は別。

[証明・監査](../../experiments/generic-integer-radii-20261230/README.md)
