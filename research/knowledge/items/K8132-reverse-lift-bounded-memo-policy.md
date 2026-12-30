---
id: K8132
title: 敗勢の逆伝播と4KiB完全タグmemoの条件付き実盤Boolean探索改善
kind: computation
status: computed
topics: [residual-games, search-methods, statistics, verification]
aliases: []
relations:
- type: related
  target: K0630
  note: 敗勢子から直前局面の勝勢を得る既知の証明規則を探索中に保存する。
- type: related
  target: K8122
  note: 増分live maskと固定着手順を保った比較。
- type: related
  target: K8125
  note: 同じ静的順序と元IDの外部要求順を保つ条件付きメモ方式。
artifacts:
- path: research/experiments/reverse-lift-bounded-memo-20261230/README.md
  role: proof
  note: 逆伝播の厳密性、無制限memoの展開集合包含、固定容量memoと実測の限界。
- path: research/experiments/reverse-lift-bounded-memo-20261230/compare.cpp
  role: verifier
  note: 全合法局面の独立SG、Boolean探索、固定順の比較。
- path: research/experiments/reverse-lift-bounded-memo-20261230/permuted.cpp
  role: source
  note: 同じ静的順序でのアブレーション。
- path: research/experiments/reverse-lift-bounded-memo-20261230/transfer.cpp
  role: verifier
  note: 第三標本への固定閾値policyと照合。
- path: research/experiments/reverse-lift-bounded-memo-20261230/verify.sh
  role: verifier
  note: 入力Git blob照合、O2、UBSan。
- path: research/experiments/reverse-lift-bounded-memo-20261230/verify-permuted.sh
  role: verifier
  note: 固定順アブレーション再現。
- path: research/experiments/reverse-lift-bounded-memo-20261230/verify-transfer.sh
  role: verifier
  note: 独立seedの再生成、prefix非重複、第三標本監査。
- path: research/experiments/reverse-lift-bounded-memo-20261230/fresh36.txt
  role: data
  note: 新seedで生成した第三標本。
- path: research/experiments/reverse-lift-bounded-memo-20261230/fresh36.json
  role: data
  note: 第三標本の生成証跡。
- path: research/experiments/reverse-lift-bounded-memo-20261230/transfer-plan.txt
  role: data
  note: 第三標本生成前に固定した条件付きpolicy。
- path: research/experiments/reverse-lift-bounded-memo-20261230/summary.txt
  role: data
  note: 三processの対比較median範囲。
- path: research/experiments/reverse-lift-bounded-memo-20261230/integration.txt
  role: data
  note: 親再実行の検証結果・時間再現範囲。
- path: research/experiments/reverse-lift-bounded-memo-20261230/MANIFEST.sha256
  role: manifest
  note: 原監査・親監査・全成果物のSHA-256。
scope: 通常プレイBoolean、n≤20、固定順、各盤で新規memo、凍結27と独立7×7の36+36盤。固定4KiBはmemoペイロードのみ。持続キャッシュ、任意順、20点超、11×11全盤、一般漸近高速化は未証明。
evidence: 全7020小clutter116416合法状態205276遷移、凍結・既存holdout12802状態39199遷移、新holdout4471状態12258遷移、原始mex一致。O2三processと非回復UBSanを親も独立再実行。
---

合法なP局面Sを発見したらS−{i}は直接の勝ち手iを持つためNと確定できる。無制限厳密memo・同一子順序なら真の最初のP子までのprefixで決まる従来の展開集合を超えない。凍結27のroot misses2413→1596、root+全子4313→2700、既存holdout36で2736→1825、4515→2878。負け子からの証明自体は既知である。

別に1024個の32bitスロット（4KiB、完全占有タグ＋P/N、衝突時再計算）を試す。逆伝播は空slotのみ。n≥16だけこれを使い、他はK8125そのままの固定policyを新seed生成前に記録した。第三標本36盤（7盤が閾値以上）で全setup・探索・破棄込みK8125比root1.856–1.918倍、root+全子1.724–1.752倍。親独立再実行で1.882–1.935倍、1.700–1.788倍。全状態と外部要求の答え一致。

同じ固定容量memoで逆伝播なしでも1.814–1.889倍、1.594–1.686倍、逆伝播の追加効果は約0.5–3.6%、3.1–6.6%（親は約2.0–3.0%、1.0–3.5%）。主要因はキャッシュ方式（サイズ・配置・初期化等の複合）、無条件の小残余では減速。既存の速度比を乗算できず、実盤全体・本番導入の結論は保留。

[精密比較と再現](../../experiments/reverse-lift-bounded-memo-20261230/README.md)
