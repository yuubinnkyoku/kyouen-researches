---
id: K8012
title: 円形三次曲線の楕円曲線群和による共円辞書とZ×Z2捩れ型整数盤の実現
kind: proposition
status: proved
topics: [geometry, variants, formalization, verification]
aliases: []
relations:
- type: related
  target: K3665
  note: 双曲線の実数零和型には実現できない捩れ型の禁止超グラフを整数共円で構成する
- type: related
  target: K2189
  note: 放物線の四項零和条件を捩れを持つ楕円曲線群和へ拡張する別構成
artifacts:
- path: research/experiments/circular-cubic-torsion-20261229/README.md
  role: proof
  note: 弦の群法による共円同値の全称証明と捩れ分離例
- path: research/experiments/circular-cubic-torsion-20261229/scripts/verify.py
  role: verifier
  note: 有理楕円曲線群法と直接整数共円・共線行列式の独立照合
- path: research/experiments/circular-cubic-torsion-20261229/output/audit.json
  role: data
  note: 有限再現検査
- path: research/experiments/circular-cubic-torsion-20261229/MANIFEST.sha256
  role: manifest
  note: 実験内容ハッシュ
scope: "非特異E:y²=x³+Ax−b²、b>0、実点のOを除いた有限部分盤。特定の有理E上でZ×Z2の任意有限非零ラベル集合。"
evidence: "楕円曲線の弦群法・多項式係数比較による共円の必要十分証明、Nagell-Lutz定理による無限位数、有限有理行列式監査。"
---

E:y²=x³+Ax−b² が非特異、b>0 とする。有限実点を平面の (b/x,y/x) に写す。相異なる四点が共円となる必要十分条件は元の楕円曲線群和がOであること。四点共線はなく、五点共円もない。

具体的 E:y²=x³+84x−400 で無限位数点P=(8,28)、位数2のT=(4,0) を取ると、任意有限の相異なる非零ラベル (n,ε)∈Z×Z2 を整数座標へ写し、禁止四点を「nの和0、εの和0 mod2」に厳密一致させられる。特に二組の三つの互いに素な点対を用いた12点盤では、各組内の点対合併が全て禁止、組間の合併が全て安全となる。これは実数ラベルの四項零和だけでは実現不能であり、捩れ無しの加法型幾何モデルから真に異なる。

[証明・再現監査](../../experiments/circular-cubic-torsion-20261229/README.md)
