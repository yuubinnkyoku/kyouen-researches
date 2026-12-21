---
id: K2566
title: "whale 両ケース (idx153/idx421) スライス表の第三ランタイム (TypeScript) 検証完済: 公刊 xr65_verify.py closure_indep の忠実移植で両ケースとも151/151スライスが公刊 engine/verifier 表と per-slice 完全一致 (leaves/closed/cyclic/nodes・nodes 一致は探索木形状一致)。idx153 総和 leaves=119,753,758/closed=1,319,600/cyclic=0、idx421 総和 leaves=566,827,279/closed=6,691,460/cyclic=0 (公刊表行和と一致)。単窓超過スライス (idx421 d=128..131,136) は第二偏差分割+スパイン会計で検証 (解析的枝刈り点予測: d=130/131 はスパイン A_150 が x-band 重心チェックで枝刈り・d=128/129/136 はスパイン生存)"
kind: computation
status: computed
topics:
  - verification
  - independent-implementation
  - curve-size-census
aliases:
  - third-runtime (TS/V8) re-verification of the K2562 whale slice tables (idx 153 / idx 421), faithful port of the published Python verifier closure_indep
  - idx153 (k=3, extras=[]): 151/151 slices exact per-slice match on leaves/closed/cyclic/nodes; sums leaves 119,753,758 / closed 1,319,600 / cyclic 0 / nodes 386,266,765
  - idx421 (k=2, extras=[]): 151/151 slices exact match; sums leaves 566,827,279 / closed 6,691,460 / cyclic 0 / nodes 1,888,606,253 (published table row sums, every row reproduced)
  - spine accounting: whole-slice = pieces(e=d+1..p-1) + (p-d) spine nodes where p is the analytic spine prune point (threshold + centroid bands); predicted before search and confirmed exactly for d=128..131,136
relations:
  - type: extends
    target: K2562
    note: K2562 の X2 whale 検証 (0635z: engine/verifier per-slice 一致) に第三ランタイム vantage を追加。アルゴリズムは公刊検証器と共有 (独立導出ではない) ため engine-verifier の独立導出対を置き換えるものではなく、実装・ランタイム固有バグへの追加感度
  - type: related
    target: K2565
    note: 公刊データに対する機械検証系 (run66on65 軌道検証と同型)。スライス表が第三実装で per-slice 再現可能なことの証拠
artifacts:
  - path: research/experiments/circle-65-whale-slices-ts3-0435z-20261217/scripts/xr65_ts3.ts
    role: verifier
    note: 公刊 xr65_verify.py (blob 33ffe82b) closure_indep の TS 忠実移植。sandbox 2秒計算窓向けに公刊 per-slice nodes でバッチ設計
  - path: research/experiments/circle-65-whale-slices-ts3-0435z-20261217/scripts/xr65_spine.ts
    role: analysis
    note: 第二偏差分割のスパイン枝刈り点を探索前に解析予測するチェック (threshold + 重心帯)
  - path: research/experiments/circle-65-whale-slices-ts3-0435z-20261217/output/ts3-batches.json
    role: data
    note: バッチ別 per-slice 一致数・総和・分割5スライスの全ピース数値・スパイン会計
  - path: research/experiments/circle-65-whale-slices-ts3-0435z-20261217/README.md
    role: documentation
scope: K2562 whale 2ケース (idx153/idx421) のスライス表の第三ランタイム再検証。閉包主張の変更なし。11x11 空盤 UNKNOWN 不変
evidence: per_slice_exact_match_on_leaves_closed_cyclic_nodes_for_all_151_idx153_slices_and_all_151_idx421_slices_against_published_engine_and_verifier_tables
---

# whale スライス表の第三ランタイム (TS) 検証

## 命題の位置づけ

K2562 (maxCircle(65) <= 65) の whale 2ケースは 0635z に engine/verifier の2 vantage で per-slice 検証済み。本項は公刊検証器アルゴリズムの TypeScript 忠実移植 (第三ランタイム) による再検証で、両ケースとも全151スライスが4値 (leaves/closed/cyclic/nodes) で完全一致した。

## 主結果

1. idx153: 151/151 完全一致。総和 leaves=119,753,758 / closed=1,319,600 / cyclic=0 / nodes=386,266,765。
2. idx421: 151/151 完全一致。総和 leaves=566,827,279 / closed=6,691,460 / cyclic=0 / nodes=1,888,606,253。146スライスは単窓直接実行、d=128..131・136 の5スライスは第二偏差分割で検証。
3. スパイン会計: 分割検証の総和比較は whole-slice 探索の全除外スパインの枝刈り点 p を含めて行う必要がある (whole = pieces e=d+1..p-1 + (p-d) ノード)。p は threshold 下界と重心帯チェックから探索前に解析予測でき、d=128/129/136 (生存) と d=130/131 (A_150 x-band 枝刈り) を実測で全確認。
4. 数体系: flo12 のみ BigInt で exact。他は Number で extras=[] に限り exact (全中間値 < 2^53 の範囲解析)。

## 開示

本検証は独立した数学的導出ではなく公刊アルゴリズムの別ランタイム移植。engine-verifier 間の独立導出対を置き換えない。per-slice nodes 一致は探索木形状ごとの再現を意味する。

## 残作業

- extras ありケースの検証には cyclic_int の BigInt 化が必要 (pinned 倍率で座標が大きくなり Number の exact 範囲を超えうる)
