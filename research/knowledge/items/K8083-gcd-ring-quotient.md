---
id: K8083
title: 任意最大公約数の共鳴二層正多角形の色付き成分商
kind: proposition
status: proved
topics: [geometry, grundy, residual-games, verification, search-methods]
aliases: []
relations:
- type: extends
  target: K8065
  note: 互いに素な二層を任意gcdへ。
artifacts:
- path: research/experiments/gcd-ring-quotient-20261230/README.md
  role: proof
  note: CRT、剰余対成分の置換とmex商。
- path: research/experiments/gcd-ring-quotient-20261230/verify.js
  role: verifier
  note: 全安全集合raw SGのキー内不変性。
- path: research/experiments/gcd-ring-quotient-20261230/audit.json
  role: data
  note: 有限16盤。
- path: research/experiments/gcd-ring-quotient-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 異半径同心二層正多角形・四点共線または共円を禁止・通常プレイ。共鳴位相整数入力、単語RAM計算量。
evidence: CRT共有方向g本、色保存成分置換による商遷移の全称証明、16有限盤全安全局面raw SG監査。
---

次数n,mの最大公約数gに対し共鳴位相で共有方向はg本。剰余対の2g点成分は色付き同型、高々二個の自己対例外を区別する。一層の選択数≤3より匿名成分の占有パターン多重集合でO(g³)キー、二層O(g⁶)、各O(g)手。単語RAMでO(g⁷)時間・O(g⁶)空間の正確mex（CRT・ビット演算費用別）。10×14の例で75913→10299商キー、一般正方格子や時間実測の主張なし。

[証明・監査](../../experiments/gcd-ring-quotient-20261230/README.md)
