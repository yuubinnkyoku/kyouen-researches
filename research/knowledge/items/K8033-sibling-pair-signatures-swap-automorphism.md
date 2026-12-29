---
id: K8033
title: 子残余の二辺次数署名による同型棄却と二点色類の自己同型群のGF(2)厳密計算
kind: proposition
status: proved
topics: [residual-games, verification, search-methods, certificates]
aliases: []
relations:
- type: depends_on
  target: K0023
  note: 11×11の禁止四点数と盤面規約。
- type: related
  target: K0414
  note: 難局面群の構造検査。
- type: extends
  target: K8031
  note: 候補対合を厳密に検出・棄却する条件。
artifacts:
- path: research/experiments/sibling-pair-signatures-swap-automorphism-20261229/README.md
  role: proof
  note: 全称証明と適用範囲。
- path: research/experiments/sibling-pair-signatures-swap-automorphism-20261229/scripts/verify.py
  role: verifier
  note: 独立厳密照合。
- path: research/experiments/sibling-pair-signatures-swap-automorphism-20261229/output/audit.json
  role: data
  note: 実測状態数、時間は参考値。
- path: research/experiments/sibling-pair-signatures-swap-automorphism-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "有限極小残余禁止clutter、rank≤q。二点色類の完全自己同型群は各類サイズ≤2の場合。"
evidence: "子二辺の正確な計算、同型必要条件、edge profileの翻訳安定群のGF(2)方程式、実局面・乱数監査。"
---

子残余の二辺グラフの頂点数・辺数・整列次数列を同型必要条件として全子構築の前に計算可能。全署名類が高々二点なら自己同型群をGF(2)線形方程式で完全計算できる。11×11の4難局面ではD4を超える兄弟残余同型が存在せず、{60,27}の自己同型群は垂直反射のみ（階数54/55）、他3局面は自明。反射もK8031の証明書に失敗する。5×5後期2例では追加同型縮約を実際に証明。

[証明・再現監査](../../experiments/sibling-pair-signatures-swap-automorphism-20261229/README.md)
