---
id: K8097
title: 固定方向・一般半径の同心多層盤における三層以上の禁止四点の分類
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: related
  target: K3696
  note: 方向を一般位置に動かす二部グラフ実現と異なり任意固定方向で半径のみ変える。
- type: related
  target: K8065
  note: 二層平行弦分類を多層盤の全禁止族へ組み込む。
artifacts:
- path: research/experiments/generic-radial-strata-20261230/README.md
  role: proof
  note: 各半径単項式の係数による全称分類。
- path: research/experiments/generic-radial-strata-20261230/verify.py
  role: verifier
  note: 全置換展開による恒等零検査。
- path: research/experiments/generic-radial-strata-20261230/audit.txt
  role: data
  note: 1836方向配列照合。
scope: 有限固定方向、相異なる正の半径の一般位置、四点共線または共円禁止。
evidence: 行列式の係数証明、二つの層数型の有限記号展開監査。
---

三層以上にまたがる四点が全半径に対して必ず禁手となるのは、四点の方向がすべて同じ原点直線上にある場合に限る。有限個の四次超曲面を除けばこれで多層混合禁手を完全分類できる。特定指定半径が一般位置であるとは主張しない。
