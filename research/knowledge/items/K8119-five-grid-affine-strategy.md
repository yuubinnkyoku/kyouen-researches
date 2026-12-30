---
id: K8119
title: 5×5格子の整数アフィン変換による先手勝ちから後手勝ちへの反転と戦略DAG
kind: computation
status: computed
topics: [geometry, variants, grundy, search-methods, verification]
aliases: []
relations:
- type: extends
  target: K8115
  note: 4×4とは逆方向の5×5勝敗反転を全状態照合。
artifacts:
- path: research/experiments/affine-five-game-20261230/README.md
  role: proof
  note: 全状態SG比較と戦略DAGの独立検査原理。
- path: research/experiments/affine-five-game-20261230/audit.js
  role: verifier
  note: 係数・変換座標の独立共円判定、二方式SG照合。
- path: research/experiments/affine-five-game-20261230/audit.json
  role: data
  note: 二盤の全合法状態・初手・SG。
- path: research/experiments/affine-five-game-20261230/strategy.js
  role: verifier
  note: 半回転の保存性、独立戦略証明書検査。
- path: research/experiments/affine-five-game-20261230/strategy.json
  role: data
  note: 戦略DAGの状態数、辺数、初層応手。
- path: research/experiments/affine-five-game-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 5×5原盤と行が(-2,-1),(-1,1)の整数アフィン変換盤。単点追加・共円共線四点禁止・通常プレイ。
evidence: 各12650四点組をGram係数と変換座標の行列式で照合。各2^25マスクの合法性とSGを独立二方式照合。全1056590合法状態。戦略証明書も独立検査。
---

原盤は826禁止四点組、151394合法状態、SG1。勝ち初手は x+5y のIDで2,6,8,10,12,14,16,18,22。行(-2,-1),(-1,1)の変換（det=-3、Gram (5,1,2)）は233禁止四点組、905196合法状態、SG0。K8115の4×4 P→Nとは逆のN→P明示例。SGは部分集合伝播・逆順mexと独立接続辺再帰mexの全配列比較で確認。

変換盤で半回転 i→24−i が全禁止辺を保存する。合法P局面では全子を、N局面ではPへの一子を記録し、局面を半回転正準化してもこの証明は成立する。各辺rank+1、Pの全合法子被覆、Nの合法P応手、全記録到達性を探索memoと独立に検査した。正準化なし／ありで新規探索局面346431→218888、戦略DAG局面98502→64813、辺189836→123379。実盤面が回転側なら応手も逆回転する。証明書サイズ最小性・速度向上・全634パターン分類・11×11勝敗は主張しない。

[再現実験](../../experiments/affine-five-game-20261230/README.md)
