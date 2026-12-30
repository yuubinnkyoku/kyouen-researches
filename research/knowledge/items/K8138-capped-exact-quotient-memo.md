---
id: K8138
title: 4KiB同容量のway比較と完全分割タグ・混合基数memo
kind: computation
status: computed
topics: [residual-games, search-methods, grundy, verification]
aliases: []
relations:
- type: related
  target: K8132
  note: 4KiB直接完全タグ・逆伝播の同容量対照。
- type: related
  target: K8136
  note: 混合基数完全アドレスを容量制約下で使い分ける。
- type: related
  target: K8137
  note: flat配置を一致させる強い比較対象。
artifacts:
- path: research/experiments/capped-structural-memo-20261230/README.md
  role: proof
  note: 完全tagの分割、一意性、容量分岐と実測限界。
- path: research/experiments/capped-structural-memo-20261230/cache.cpp
  role: verifier
  note: 同容量way比較と一致検証、全キー復号。
- path: research/experiments/capped-structural-memo-20261230/hybrid.cpp
  role: verifier
  note: 4KiB条件付き方式、全原始mex、パック境界。
- path: research/experiments/capped-structural-memo-20261230/verify.sh
  role: verifier
  note: 入力ピン、同容量比較。
- path: research/experiments/capped-structural-memo-20261230/verify-hybrid.sh
  role: verifier
  note: 独立seedとハイブリッド再現、O2/UBSan。
- path: research/experiments/capped-structural-memo-20261230/verify-large-tag.sh
  role: verifier
  note: 広いキーのn19/20人工例の監査。
- path: research/experiments/capped-structural-memo-20261230/test36.txt
  role: data
  note: way比較の新標本。
- path: research/experiments/capped-structural-memo-20261230/test36.json
  role: data
  note: 生成証跡。
- path: research/experiments/capped-structural-memo-20261230/hybrid36.txt
  role: data
  note: memory-first方式の新標本。
- path: research/experiments/capped-structural-memo-20261230/hybrid36.json
  role: data
  note: 生成証跡。
- path: research/experiments/capped-structural-memo-20261230/summary.txt
  role: data
  note: 実測のpaired中央値。
- path: research/experiments/capped-structural-memo-20261230/hybrid-plan.txt
  role: data
  note: 事前固定の容量条件。
- path: research/experiments/capped-structural-memo-20261230/integration.txt
  role: data
  note: 親の実測と独立監査。
- path: research/experiments/capped-structural-memo-20261230/MANIFEST.sha256
  role: manifest
  note: 全記録のSHA-256。
scope: n≤20、通常プレイBoolean、固定順、4KiB論理memo payload上限（RSSではない）。全盤、持続キャッシュ、普遍的高速化、未知11×11は未検証。
evidence: 7020小clutter116416状態、207幾何残余33820状態99136遷移、n19/20人工rank3例402状態761遷移。全n≤20キー復号・境界・衝突照合。親O2/UBSan再実行。
---

2-way/4-way同じ1024×32bit、完全タグかつmove-to-front。n≥16の旧3標本では計算miss4205→3757→3697、lookup probes7278→8193→10297。新seed47では2-wayが0.945–0.977倍/0.912–0.975倍、4-wayも減速、miss削減は実時間優越ではない。

キーxを奇数乗算mod 2^bで全単射yに変換、bucketに上位bit、slotに下位bit+Booleanを記録。両者からxを一意に復元できるため、タグ衝突による偽hitなし。0空、((remainder+1)<<1)|win。整数幅を検査し、n≤20では2048×uint16_tや4096×uint8_tが可能な範囲を分離。

固定したmemory-first policyはクリーク基数積M≤4096でbyte直接、≤16384で2bit直接、それ以上b≤18では4096 byte完全分割tag、それ以外2048 uint16 tag。全て4KiB memo payload以下。新seed4720261231の36盤では各route31/1/4/0件、同容量flat subset direct比根1.049–1.092倍、根+全初手1.166–1.203倍。一方容量無制限flat clique比1.000–1.011倍/0.930–0.946倍、全体優越ではなく容量制約下の比較である。16bit枝は幾何標本で未選択、人工小合法集合例・全キーで検証。

[実装と監査](../../experiments/capped-structural-memo-20261230/README.md)
