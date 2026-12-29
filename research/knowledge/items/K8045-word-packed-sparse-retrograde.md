---
id: K8045
title: 疎64ビットword後退固定点による共円残余判定と現行C++カーネル比較
kind: proposition
status: proved
topics: [residual-games, search-methods, verification, statistics]
aliases: []
relations:
- type: extends
  target: K8042
  note: 固定点のword配置と零word除外による時間・補助メモリ改善。
- type: related
  target: K0496
  note: 現行C++残余kernelとの同一入力実測。
artifacts:
- path: research/experiments/sparse-word-retrograde-20261230/README.md
  role: proof
  note: word配置と疎更新の厳密性、計算量、有限実測。
- path: research/experiments/sparse-word-retrograde-20261230/scripts/make_cases.py
  role: verifier
  note: 凍結終盤の独立幾何生成。
- path: research/experiments/sparse-word-retrograde-20261230/scripts/bench.cpp
  role: verifier
  note: 実kernel・配列memo・両packed版・独立SG監査。
- path: research/experiments/sparse-word-retrograde-20261230/output/cases.txt
  role: data
  note: 同一残余入力18例。
- path: research/experiments/sparse-word-retrograde-20261230/output/audit.json
  role: data
  note: 101回交互実測と厳密監査。
- path: research/experiments/sparse-word-retrograde-20261230/output/audit-repeat.json
  role: data
  note: 再計測。
- path: research/experiments/sparse-word-retrograde-20261230/output/ubsan-audit.json
  role: data
  note: UBSan下の独立照合。
- path: research/experiments/sparse-word-retrograde-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 有限安全集合の一点追加通常プレイ。実測は18の凍結終盤、n4–15。全盤DFPN速度の保証なし。
evidence: word分解、後退固定点の帰納、零word不変性。独立SG全状態、180乱数例と実終盤18例で一致、UBSanも完了。
---

K8042の後退固定点の部分集合ビット列を64bit wordで構成し、低位6点の固定512B表と高位word参照で各座標マスクを不要にできる。安全wordが零なら全反復で値零なので更新を省略できる。全word数W, 非零安全word数L, 残余点数n, 高さhに対して反復O(nL(h+1)) word演算、O(W) word記憶（準備別）。密版と常に一致する。

実終盤18局面で既存C++残余kernel、incident辺付き配列memo、独立SGと全照合し、101回交互計測2回で既存残余kernel比根約13–25倍、全子約34–48倍。より強い配列memo比較では根約1.3–3.6倍、全子約2.6–4.4倍。有限の小終盤比較であり全盤DFPNに対する主張ではない。

[証明・実測](../../experiments/sparse-word-retrograde-20261230/README.md)
