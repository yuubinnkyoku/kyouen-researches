---
id: K8105
title: 安全対グラフ退化度順の最初頂点ownerによる厳密表容量と実終盤速度校正
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification, statistics]
aliases: []
relations:
- type: related
  target: K8096
  note: 辺ブロック幅と異なる退化度パラメータ。
- type: related
  target: K8056
  note: 同じ凍結実27盤とpacked比較。
artifacts:
- path: research/experiments/forward-owner-byte-slab-20261230/README.md
  role: proof
  note: 所属スラブの一意性と容量上界。
- path: research/experiments/forward-owner-byte-slab-20261230/verify.py
  role: verifier
  note: 全安全状態SGの独立照合。
- path: research/experiments/forward-owner-byte-slab-20261230/audit.json
  role: data
  note: 実27盤の容量・SG。
- path: research/experiments/forward-owner-byte-slab-20261230/BENCHMARK.md
  role: data
  note: 強配列・packedとの有限速度比較。
- path: research/experiments/forward-owner-byte-slab-20261230/scripts/owner.cpp
  role: verifier
  note: P/N byte memoと全合法状態照合。
- path: research/experiments/forward-owner-byte-slab-20261230/scripts/verify.sh
  role: verifier
  note: 比較ソースpin、O2及びUBSan。
- path: research/experiments/forward-owner-byte-slab-20261230/output/rerun.txt
  role: data
  note: 親の再計測。
- path: research/experiments/forward-owner-byte-slab-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 単点禁手除去済み有限通常プレイ。安全対グラフ退化度d、全高階辺検査。C++有限比較n≤20。
evidence: 最初頂点ownerの単射証明、全6367安全集合SG及びP/Nの独立照合、実27盤の2回比較とUBSan。
---

最小次数除去順で非空安全集合の最初の点vをownerとし、後方互換近傍F(v)部分maskで状態を一意に配置する。1+Σ2^|F(v)|≤1+n2^d表枠。子がより早いownerへ移る手も保持し全高階辺を検査する。実27盤でdense2021008枠→22031枠、全6367安全SG一致。ただし同一合法手判定のstrong arrayよりownerは9条件中8条件で遅い（2回同様）。容量改善を速度改善と混同せず既定ソルバー未変更。

[証明・監査](../../experiments/forward-owner-byte-slab-20261230/README.md)
