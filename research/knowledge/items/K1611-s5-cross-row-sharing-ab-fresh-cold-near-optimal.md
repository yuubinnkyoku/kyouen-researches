---
id: K1611
title: "s5行間キャッシュ共有のA/B測定: 同一4石基盤の10行バッチで share_tt は 1.0003倍、share-layer 6/7 は約0.956〜0.958倍 — fresh-cold規律は最大オーバーラップバッチでもほぼ最適"
kind: computation
status: computed
topics: [search-methods, verification]
aliases:
- cross-row sharing measured on s5 lane
- fresh-cold near-optimal for s5 batches
- share-layer 6 collapses r417 to 1 node
relations: []
artifacts:
- path: research/experiments/n11-s5-cross-row-sharing-ab-20261203/README.md
  role: data
  note: 動機・バッチ選定（246/406ペアがちょうど4石共有）・5構成の全結果と限界
- path: research/experiments/n11-s5-cross-row-sharing-ab-20261203/outputs/analysis.json
  role: data
  note: 機械再生成された全数値（k18較正・A対published 10/10・verdict合意・構成ごと2走決定性ゲート付き）
- path: research/experiments/n11-s5-cross-row-sharing-ab-20261203/scripts/analyze.py
  role: source
  note: 生rawのみからanalysis.jsonを再生成（手転写数値ゼロ）
- path: research/experiments/n11-s5-cross-row-sharing-ab-20261203/MANIFEST-sha256.txt
  role: manifest
  note: 18ファイルのsha256
- path: research/log/2026-12-03-n11-s5-cross-row-sharing-ab-fresh-cold-measurement.md
  role: log
  note: セッション記録（環境pin・並走状況・解釈）
scope: "標準11×11のclass-16131測定レーンの既出版s5行10行（r386/r387/r388/r392/r397/r400/r406/r408/r411/r417・全ペアが同一4石基盤を共有・4 WIN/6 LOSS・全て15M決着・published fresh-cold合計56,548,773 nodes）とその先頭5行バッチにおける、公開ソルバ搭載の2つの未使用共有機構（--exact-replay-share-tt・--exact-share-layer=N）の測定。30M/60M昇格行は対象外。"
evidence: "(1) **較正**: k18アンカー（入力sha 40a6aa78・result 2・nodes 2,794,769）が2走byte一致、raw sha256 04975a19ee7e... はレーンのpublished k18 gate raw shaと同一。基準構成A（fresh-cold・レーン標準フラグ）は**10行すべてpublished値とresult・nodes完全一致（10/10）**。(2) **share_tt（行間でPnTTを共有）**: 合計56,565,136 nodes = fresh対1.0003倍。行ごとの効果は双方向で小さい（r397 0.945倍・r417 0.941倍 vs r400 1.036倍・r406 1.025倍）で、解済みverdict再利用がDFS順序変化と相殺。verdict合意10/10。(3) **share-layer=6（6石完成verdictを行間共有・conflict即throw・順序フック付き）**: 合計54,170,385 = 0.9579倍（−4.21%）。**r417が1ノードで完了** — sort順最初の子がr411の実行中に解済みの共通6石子（base+{c417,c411}・LOSS）でAND節点が即時LOSS（published fresh cost 1,269,279 nodes）。層mapは10行後も360エントリ。verdict合意10/10。(4) **share-layer=7（5行バッチ）**: 25,459,912 = 0.9563倍（−4.37%）・map最大717。**share-layer=8**: 25,926,048 = 0.9738倍（−2.62%）・map最大11,806。verdict合意5/5ずつ。(5) **決定性**: 全構成2走ずつnode一致（wall_sのみ差）。conflict throw 0件・全rc=0。(6) **限界**: 1バッチ・1つの4石基盤族・15M決着行のみ。B/C/D/Eのノード数は構成固有であり、レーンのpublished行値とは比較不能。全測定(row, config)結果は既出版verdictと合意しており、新規verdictはゼロ。"
---

# s5行間共有のA/B測定とfresh-cold規律の評価

class-16131測定レーンは行ごとにfresh-coldなソルバプロセスで測定する（share_tt=0）。公開ソルバには
未使用のまま出荷された2つの行間共有機構（`--exact-replay-share-tt`・`--exact-share-layer=N`）があり、
その節約量は設計上の未測定問題だった。本項は**最大オーバーラップ構造**（全ペアが同一4石基盤を共有する
10行バッチ）でそれを測り、**どの機構も一桁%しか稼がない**ことを確定した。

- share_tt: 1.0003倍（純効果ほぼゼロ。verdict再利用がDFS順序変化と相殺）
- share-layer 6: 0.9579倍 / share-layer 7: 0.9563倍 / share-layer 8: 0.9738倍
- fresh-cold（現行規律）は最良共有構成の約5%以内にあり、**共有キャッシュバッチ基盤の構築は
  決定性コストに見合わない**。
- 定性的な例外は実在する: 決定的な6石子が前の行で解済みだと行全体が1ノードに崩壊する
  （r417の実測）。ただし層ヒットは稀（行あたり0〜7）で、バッチ合計では~4%に留まる。

理由: 同一4石基盤の2つのs5ルートが共有する局面は6石以降に限られ、両探索がともに到達し解決する
共通局面は少ない。各ヒットは部分木全体を節約するが、ヒットが複利しない。

本項はいかなるverdictも生成・消費していない（全行は既出版のclass-16131レーン行の再測定）。
標準11×11空盤・19ルート・二石ルート・全closure classは本測定のどの時点でもUNKNOWNのまま。
