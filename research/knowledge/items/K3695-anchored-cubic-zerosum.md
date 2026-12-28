---
id: K3695
title: "三次曲線反転によるアンカー付き零和三点禁止族の真円四点実現"
kind: proposition
status: proved
topics: [geometry, variants, verification]
aliases: []
relations:
- type: related
  target: K2189
  note: "放物線の零和4点ゲームと異なり、アンカー占有時の零和3点ゲームを実現する。"
- type: related
  target: K3690
  note: "反転の禁止族保存を利用し、中心点を新たなアンカーとして追加する。"
artifacts:
- path: research/experiments/anchored-cubic-zerosum-20261229/README.md
  role: proof
  note: 三次曲線・整数Vandermonde商・反転中心の全称証明
- path: research/experiments/anchored-cubic-zerosum-20261229/scripts/verify.py
  role: verifier
  note: 元盤と像盤の厳密整数共線・共円照合
- path: research/experiments/anchored-cubic-zerosum-20261229/output/audit.json
  role: data
  note: 81盤の全三点・四点検査結果
scope: "有限整数パラメータ集合、任意整数標的、部分整数点盤。初期アンカー占有版と自由アンカー版は異なる。"
evidence: "Vandermonde商の整数性、一般化円反転、明示中心選択による全称証明と独立整数行列式監査。"
---

任意の有限整数集合 T と整数 a について、アンカー o と T に対応する整数点からなる盤面で、四点禁止族が厳密に o および相異なる三整数 t,u,v（t+u+v=-a）に対応する四点となる構成が存在する。禁止配置はすべて真円で共線四点はない。

元三次曲線 Q_t=(t,M(t³+at²)) (M≥2整数) 上の共線三点は t+u+v=-a と同値だが、共円共線四点はない。四点一般化円行列式が M V₄(-1+M²H), H∈Z となるためである。全二点直線を避けた整数中心で反転し、中心に対応する原点を新たなアンカーとして加えて共通整数倍を取る。

アンカー初期占有版は三点零和ゲームに同型。自由アンカーの最大安全サイズは max(|T|,1+α₃) であり、三点禁制が存在するなら |T|。極大安全集合も三点禁制の極大集合とアンカーなし全Tに分解する。

[証明と再現監査](../../experiments/anchored-cubic-zerosum-20261229/README.md)
