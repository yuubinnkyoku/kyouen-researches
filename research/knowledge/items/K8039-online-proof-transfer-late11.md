---
id: K8039
title: 凍結11×11後期18局面のオンライン証明移送は探索状態を減らすが共有memo短絡探索より遅い
kind: computation
status: observed
topics: [residual-games, verification, search-methods, certificates]
aliases: []
relations:
- type: depends_on
  target: K8038
  note: 固定P/N証明移送の端から端の比較。
- type: related
  target: K0496
  note: 既存残余探索とは別の共有memo基準で比較。
- type: related
  target: K0375
  note: TTと証明移送費用の重複。
artifacts:
- path: research/experiments/online-proof-transfer-late11-20261230/README.md
  role: log
  note: オンライン政策・計測・適用限界。
- path: research/experiments/online-proof-transfer-late11-20261230/scripts/benchmark.py
  role: verifier
  note: 共通memo、独立SG照合、31回計測。
- path: research/experiments/online-proof-transfer-late11-20261230/output/audit.json
  role: data
  note: 凍結後期9局面。
- path: research/experiments/online-proof-transfer-late11-20261230/output/extended-audit.json
  role: data
  note: 追加後期9局面。
- path: research/experiments/online-proof-transfer-late11-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: "実11×11後期の18凍結局面、共有memo通常短絡P/N。証明転用は正しいが速度は経験結果。"
evidence: "事前oracleなしの4方式、全分類・親勝敗を事後独立SGで照合、31反復の計測。"
---

K8038をオンライン適用した後期9局面で全子判定のfresh72→46、直接展開337→282、親短絡は191→158。追加9局面でも989→897、461→424。しかし証明抽出・整列・検査を含む中央値は3.70倍/2.73倍、追加3.16倍/2.97倍遅い。無条件導入は不利。共有cache・短絡を考慮した限界費用に基づく選択適用を検討すべきで、固定大盤や高度DFPNの速度は未検証。

[実測・再現](../../experiments/online-proof-transfer-late11-20261230/README.md)
